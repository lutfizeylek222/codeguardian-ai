# 🛡️ CodeGuardianAI

An AI-powered Static Code Analysis Platform built with Django, React, Docker, Celery and Ollama.

CodeGuardianAI automatically analyzes Python projects using industry-standard static analysis tools and generates AI-assisted reports, PDF reports, and quality scores.

---

# 🚀 Features

- ✅ User Authentication (JWT)
- ✅ Upload ZIP Projects
- ✅ Analyze GitHub Repositories
- ✅ Pylint Integration
- ✅ Bandit Security Analysis
- ✅ Radon Complexity Analysis
- ✅ AI-Powered Code Review (Ollama + CodeLlama)
- ✅ Multi-language AI Reports
  - English
  - Turkish
  - Russian
- ✅ Automatic PDF Report Generation
- ✅ Code Quality Scoring
- ✅ Security Scoring
- ✅ Complexity Scoring
- ✅ Overall Project Score
- ✅ Dashboard
- ✅ React Frontend
- ✅ Docker Support
- ✅ Celery Background Tasks
- ✅ Redis Integration

---

# 🛠 Technologies

## Backend

- Django 6
- Django REST Framework
- SimpleJWT
- Celery
- Redis

## Frontend

- React
- Vite

## Static Analysis

- Pylint
- Bandit
- Radon

## AI

- Ollama
- CodeLlama

## Report

- ReportLab (PDF)

## DevOps

- Docker
- Docker Compose

---

# 📊 Scoring System

The platform calculates four different scores.

| Score | Description |
|--------|-------------|
| Code Quality | Based on Pylint |
| Security | Based on Bandit |
| Complexity | Based on Radon |
| Overall Score | Average of all scores |

---

# 🌍 Supported Languages

The AI report can be generated in:

- 🇺🇸 English
- 🇹🇷 Turkish
- 🇷🇺 Russian

---

# 📄 Generated Reports

Each analysis generates:

- Static Analysis Report
- AI Report
- PDF Report
- Quality Scores

---

# 🐳 Docker

Build:

```bash
docker compose build
```

Run:

```bash
docker compose up
```

---

# ⚙️ Backend

Run server

```bash
python manage.py runserver
```

---

# ⚙️ Celery

Worker

```bash
celery -A config worker -l info --pool=solo
```

Redis

```bash
docker run -d -p 6379:6379 redis:7
```

---

# 📂 Project Structure

```
CodeGuardianAI
│
├── accounts
├── analyzer
├── config
├── dashboard
├── projects
├── media
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# 👨‍💻 Author

Developed by **Lütfi Zeylek**

Computer Engineering Student

KTO Karatay University

---

# 📜 License

This project is developed for educational and portfolio purposes.
