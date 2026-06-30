import os
import time
import smtplib
import requests
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from email.utils import formataddr

try:
    import openai
except ImportError:
    openai = None

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

if load_dotenv:
    load_dotenv()

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
SMTP_USER = os.environ.get("SMTP_USER") or os.environ.get("GMAIL_USER") or os.environ.get("EMAIL_USER")
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD") or os.environ.get("GMAIL_APP_PASSWORD") or os.environ.get("EMAIL_PASSWORD")
RECIPIENT_EMAIL = os.environ.get("RECIPIENT_EMAIL") or SMTP_USER
SENDER_NAME = os.environ.get("SENDER_NAME", "Tech News Digest")
NEWS_WINDOW_HOURS = int(os.environ.get("NEWS_WINDOW_HOURS", "48"))
MAX_ARTICLES = int(os.environ.get("MAX_ARTICLES", "8"))

FEED_URLS = [
    "https://techcrunch.com/feed/",
    "https://www.theverge.com/rss/index.xml",
    "https://www.engadget.com/rss.xml",
]

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
IST = timezone(timedelta(hours=5, minutes=30))


def validate_environment():
    missing = []
    if not SMTP_USER:
        missing.append("SMTP_USER or GMAIL_USER or EMAIL_USER")
    if not SMTP_PASSWORD:
        missing.append("SMTP_PASSWORD or GMAIL_APP_PASSWORD or EMAIL_PASSWORD")
    if not RECIPIENT_EMAIL:
        missing.append("RECIPIENT_EMAIL")

    if missing:
        raise SystemExit(
            "Missing required environment variables: {}".format(
                ", ".join(missing)
            )
        )

    if OPENAI_API_KEY and openai:
        openai.api_key = OPENAI_API_KEY
    elif OPENAI_API_KEY and not openai:
        print("Warning: openai package is not installed; using fallback headlines instead of AI summary.")
    else:
        print("Warning: OPENAI_API_KEY is not set; using fallback headlines instead of AI summary.")


def parse_rss(xml_text):
    items = []
    root = ET.fromstring(xml_text)
    channel = root.find("channel") if root.tag == "rss" else root
    if channel is None:
        channel = root

    for item in channel.findall("item"):
        title = item.findtext("title", default="Untitled")
        link = item.findtext("link", default="").strip()
        description = item.findtext("description", default="").strip()
        pub_date = item.findtext("pubDate") or item.findtext("published") or item.findtext("updated")
        published_at = None

        if pub_date:
            try:
                published_at = datetime.strptime(pub_date, "%a, %d %b %Y %H:%M:%S %z")
            except Exception:
                try:
                    published_at = datetime.fromisoformat(pub_date.rstrip("Z")).replace(tzinfo=timezone.utc)
                except Exception:
                    published_at = None

        items.append({
            "title": title.strip(),
            "link": link,
            "description": description,
            "published_at": published_at,
        })

    return items


def fetch_latest_tech_news():
    cutoff = datetime.now(timezone.utc) - timedelta(hours=NEWS_WINDOW_HOURS)
    articles = []
    seen_links = set()

    for url in FEED_URLS:
        try:
            response = requests.get(
                url,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=15,
            )
            response.raise_for_status()
            for item in parse_rss(response.text):
                if not item["link"] or item["link"] in seen_links:
                    continue
                if item["published_at"] and item["published_at"].tzinfo is None:
                    item["published_at"] = item["published_at"].replace(tzinfo=timezone.utc)
                if item["published_at"] and item["published_at"] >= cutoff:
                    seen_links.add(item["link"])
                    articles.append(item)
        except Exception as exc:
            print(f"Warning: could not fetch feed {url}: {exc}")

    articles.sort(key=lambda item: item["published_at"] or datetime.min, reverse=True)
    return articles[:MAX_ARTICLES]


def summarize_news(news_items):
    if not news_items:
        return "No technology news were found in the last 48 hours."

    prompt_lines = [
        "You are a veteran technology newsletter editor. Summarize the following latest technology news into a clean email-ready digest.",
        "Provide a short introductory paragraph, three bullet-point highlights, and a short closing note.",
        "Use professional tone suitable for a daily news email."
    ]

    article_text = "\n\n".join(
        f"{idx + 1}. {item['title']}\n{item['description']}\nLink: {item['link']}"
        for idx, item in enumerate(news_items)
    )

    messages = [
        {"role": "system", "content": "You are a helpful newsletter assistant."},
        {"role": "user", "content": "\n\n".join(prompt_lines) + "\n\n" + article_text},
    ]

    try:
        if OPENAI_API_KEY and openai and hasattr(openai, "OpenAI"):
            client = openai.OpenAI(api_key=OPENAI_API_KEY)
            completion = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=360,
                temperature=0.55,
            )
            return completion.choices[0].message.content.strip()

        if OPENAI_API_KEY and openai and hasattr(openai, "ChatCompletion"):
            completion = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=360,
                temperature=0.55,
            )
            return completion.choices[0].message.content.strip()
    except Exception as exc:
        print(f"Warning: OpenAI summarization failed: {exc}")

    fallback = "Latest technology news headlines:\n"
    fallback += "\n".join(f"- {item['title']}" for item in news_items)
    return fallback


def build_email_message(news_items, summary_text):
    now_ist = datetime.now(timezone.utc).astimezone(IST)
    subject = f"Daily Tech News Digest — {now_ist.strftime('%d %b %Y')} IST"
    sender = formataddr((SENDER_NAME, SMTP_USER))

    html_items = "".join(
        f"<tr><td style='padding:18px;border-bottom:1px solid #e5e7eb;'>"
        f"<h3 style='margin:0 0 10px;font-size:18px;color:#111827;'>{item['title']}</h3>"
        f"<p style='margin:0 0 10px;color:#4b5563;'>{item['description']}</p>"
        f"<a href='{item['link']}' style='color:#1d4ed8;text-decoration:none;font-weight:600;'>Read more</a>"
        f"</td></tr>"
        for item in news_items
    )

    summary_html = summary_text.replace("\n", "<br>")

    html_body = f"""
<!DOCTYPE html>
<html lang='en'>
<head>
  <meta charset='UTF-8'>
  <title>{subject}</title>
</head>
<body style='margin:0;padding:0;font-family:Arial,sans-serif;background:#f4f6f8;color:#111827;'>
  <table width='100%' cellpadding='0' cellspacing='0' role='presentation'>
    <tr><td align='center' style='padding:24px 0;'>
      <table width='600' cellpadding='0' cellspacing='0' style='background:#ffffff;border-radius:12px;overflow:hidden;box-shadow:0 0 20px rgba(15,23,42,0.08);'>
        <tr><td style='padding:32px 40px 16px;'>
          <p style='margin:0;font-size:14px;color:#6b7280;'>Daily technology news delivered at 1:50 PM IST</p>
          <h1 style='margin:12px 0 0;font-size:28px;color:#111827;'>Tech News Digest</h1>
          <p style='margin:16px 0 0;font-size:16px;line-height:1.6;color:#4b5563;'>{summary_html}</p>
        </td></tr>
        <tr><td style='padding:0 40px 32px;'>
          <table width='100%' cellpadding='0' cellspacing='0' role='presentation'>
            {html_items}
          </table>
        </td></tr>
        <tr><td style='padding:24px 40px 32px;background:#f9fafb;color:#6b7280;'>
          <p style='margin:0;font-size:14px;line-height:1.6;'>Sent by your Python-powered tech news sender using Gmail SMTP.</p>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""

    text_items = "\n\n".join(
        f"{idx + 1}. {item['title']}\n{item['description']}\nRead more: {item['link']}"
        for idx, item in enumerate(news_items)
    )

    text_body = f"Daily Tech News Digest\n{now_ist.strftime('%d %b %Y %I:%M %p IST')}\n\n{summary_text}\n\n{ text_items }\n\nSent by your Python-powered tech news sender using Gmail SMTP."

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = RECIPIENT_EMAIL
    msg["Reply-To"] = SMTP_USER
    msg["X-Priority"] = "3"
    msg.set_content(text_body)
    msg.add_alternative(html_body, subtype="html")
    return msg


def send_email(message):
    last_error = None

    try:
        with smtplib.SMTP_SSL(SMTP_HOST, 465, timeout=30) as smtp:
            smtp.login(SMTP_USER, SMTP_PASSWORD)
            smtp.send_message(message)
            return
    except Exception as exc:
        last_error = exc

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as smtp:
            smtp.ehlo()
            smtp.starttls()
            smtp.ehlo()
            smtp.login(SMTP_USER, SMTP_PASSWORD)
            smtp.send_message(message)
            return
    except Exception as exc:
        raise RuntimeError(f"SMTP send failed: {exc}") from last_error


def seconds_until_next_noon_ist():
    now_ist = datetime.now(timezone.utc).astimezone(IST)
    target = now_ist.replace(hour=13, minute=50, second=0, microsecond=0)
    if now_ist >= target:
        target += timedelta(days=1)
    return (target - now_ist).total_seconds()


def run_daily_schedule():
    print("Starting tech news scheduler. Will send daily at 1:50 PM IST.")
    while True:
        wait_seconds = seconds_until_next_noon_ist()
        next_run = datetime.now(timezone.utc).astimezone(IST) + timedelta(seconds=wait_seconds)
        print(f"Next send scheduled at {next_run.strftime('%Y-%m-%d %I:%M %p IST')} ({wait_seconds:.0f}s from now).")
        time.sleep(wait_seconds)

        print("Fetching latest tech news...")
        items = fetch_latest_tech_news()
        summary = summarize_news(items)
        message = build_email_message(items, summary)

        try:
            send_email(message)
            print(f"Email sent successfully to {RECIPIENT_EMAIL} at {datetime.now(IST).strftime('%Y-%m-%d %I:%M %p IST')}.")
        except Exception as exc:
            print(f"Failed to send email: {exc}")

        # Wait one minute before recalculating, to avoid drift in case of immediate next-cycle execution.
        time.sleep(60)


if __name__ == "__main__":
    validate_environment()
    run_daily_schedule()