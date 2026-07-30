<div align="center">

# 📰 VeriNews AI
### AI-Powered News Verification Platform

<p align="center">
An intelligent platform that analyzes news articles, detects misinformation, verifies claims, and provides AI-powered credibility analysis.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Next.js-16-black?style=for-the-badge&logo=next.js" />
  <img src="https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript" />
  <img src="https://img.shields.io/badge/TailwindCSS-38B2AC?style=for-the-badge&logo=tailwind-css" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" />
</p>

</div>

---

# 📖 Overview

**VeriNews AI** is an AI-powered fact-checking and news verification platform designed to combat misinformation.

The application enables users to:

- 🔍 Analyze news articles
- 🤖 Detect AI-generated misinformation
- 📊 View credibility scores
- 📈 Monitor verification history
- 📡 Track real-time analysis
- 📑 Generate detailed verification reports

---

# ✨ Features

## 📰 News Analysis

- Paste news articles
- Submit URLs
- AI-powered content verification
- Instant credibility analysis

---

## 📊 Interactive Dashboard

- Analytics overview
- Verification statistics
- News credibility trends
- Performance metrics

---

## 📈 Monitoring

- Live verification status
- Processing updates
- Analysis progress
- System monitoring

---

## 📚 History

- Previous analyses
- Search history
- Saved reports
- Verification timeline

---

## 📑 Detailed Results

Each analysis includes:

- ✅ Authenticity Score
- 🛡 Credibility Rating
- ⚠ Risk Level
- 🧠 AI Confidence
- 📖 Supporting Evidence
- 📌 Final Verdict

---

## 🔐 Authentication

- User Registration
- Secure Login
- Protected Routes
- Session Management

---

# 🛠 Tech Stack

| Category | Technologies |
|-----------|--------------|
| Framework | Next.js 16 |
| Language | TypeScript |
| UI | React 19 |
| Styling | Tailwind CSS |
| State Management | Zustand |
| API Management | React Query |
| HTTP Client | Axios |
| Charts | Recharts |
| Icons | Lucide React |

---

# 📂 Project Structure

```
src/
│
├── app/
│   ├── analyze/
│   ├── dashboard/
│   ├── history/
│   ├── login/
│   ├── monitoring/
│   ├── register/
│   ├── results/
│   ├── layout.tsx
│   └── globals.css
│
├── components/
├── hooks/
├── lib/
├── services/
├── store/
├── types/
└── utils/
```

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/ayushi08-parihar/AI_NewsVerification.git

cd AI_NewsVerification
```

---

## Install Dependencies

```bash
npm install
```

---

## Configure Environment

Copy the example environment file:

```bash
cp .env.local.example .env.local
```

Use the real FastAPI backend:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_USE_MOCK_API=false
```

See [`backend/README.md`](backend/README.md) for backend setup and verification-provider details.

---

## Start Development Server

```bash
npm run dev
```

Open:

```
http://localhost:3000
```

## Run the complete stack with Docker

The stack runs in transparent local mode without external credentials. To enable live,
web-grounded evidence retrieval, set `OPENAI_API_KEY` before starting Compose.

```bash
docker compose up --build
```

- Frontend: `http://localhost:3000`
- API docs: `http://localhost:8000/docs`
- API health: `http://localhost:8000/api/v1/health`

---

# 📦 Available Scripts

```bash
npm run dev         # Start development server

npm run build       # Build production app

npm run start       # Run production build

npm run lint        # Lint project

npm run typecheck   # TypeScript checking
```

---

# 🎯 Workflow

```text
User
   │
   ▼
Submit News Article
   │
   ▼
AI Verification Engine
   │
   ▼
Credibility Analysis
   │
   ▼
Evidence Collection
   │
   ▼
Final Report
```

---

# 📸 Application Modules

- 🏠 Dashboard
- 🔍 News Analyzer
- 📑 Results
- 📊 Monitoring
- 📚 History
- 👤 Authentication

---

# 🌟 Future Enhancements

- Multi-language verification
- Browser extension
- Mobile application
- AI chatbot assistant
- Real-time fake news alerts
- OCR-based news verification
- Social media fact checking
- Blockchain-based verification logs

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature/NewFeature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push the branch

```bash
git push origin feature/NewFeature
```

5. Open a Pull Request

---



<div align="center">

### ⭐ If you found this project useful, please consider giving it a Star!

Made with ❤️ using Next.js & AI

</div>
