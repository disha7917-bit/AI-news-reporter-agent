# 📰 AI News Reporter Agent

An AI-powered News Reporter Dashboard built with **Next.js**, **TypeScript**, **Tailwind CSS**, and **Python**.

This project automatically fetches the latest technology news, summarizes articles using AI, and sends beautifully formatted email newsletters.

---

## ✨ Features

- 📰 Latest Technology News
- 🤖 AI-powered News Summarization
- 📧 Automatic Email Reports
- 💻 Responsive Dashboard
- 🌙 Modern UI using Tailwind CSS
- ⚡ Built with Next.js
- 🔒 Environment Variable Support

---

## 🛠 Tech Stack

### Frontend

- Next.js
- TypeScript
- Tailwind CSS

### Backend

- Python
- OpenAI API
- Gmail SMTP

---

## 📁 Project Structure

```
AI-news-reporter-agent
│
├── backend
│   ├── tech_news_mailer.py
│   ├── send_email.py
│   └── requirements.txt
│
├── frontend
│
├── email_template.html
│
└── .gitignore
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/disha7917-bit/AI-news-reporter-agent.git
```

### Backend

```bash
cd backend
pip install -r requirements.txt
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## 🔑 Environment Variables

Create a `.env` file inside the `backend` folder.

Example:

```
OPENAI_API_KEY=your_key
NEWS_API_KEY=your_key
EMAIL=your_email
EMAIL_PASSWORD=your_password
```

> Never upload your `.env` file to GitHub.

---

## 👩‍💻 Author

**Disha Agarwal**

GitHub:
https://github.com/disha7917-bit
