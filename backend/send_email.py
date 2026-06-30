import os
import smtplib
from dotenv import load_dotenv
from email.mime.text import MIMEText

# Load environment variables from .env
load_dotenv()

# Read credentials from .env
EMAIL = os.getenv("SMTP_USERNAME")
PASSWORD = os.getenv("SMTP_PASSWORD")

# Recipient email
RECEIVER_EMAIL = "tiwariaparna1457@gmail.com"   # <-- Change this

# Email details
SUBJECT = "Test Email from Python"

BODY = """
Hello,

This is a test email sent using Gmail SMTP and Python.

Regards,
Disha
"""

# Create the email message
message = MIMEText(BODY)
message["Subject"] = SUBJECT
message["From"] = EMAIL
message["To"] = RECEIVER_EMAIL

try:
    # Connect to Gmail SMTP server
    server = smtplib.SMTP("smtp.gmail.com", 587)

    # Secure the connection
    server.starttls()

    # Login to Gmail
    server.login(EMAIL, PASSWORD)

    # Send the email
    server.send_message(message)

    # Disconnect
    server.quit()

    print("✅ Email sent successfully!")

except Exception as e:
    print("❌ Failed to send email.")
    print("Error:", e)