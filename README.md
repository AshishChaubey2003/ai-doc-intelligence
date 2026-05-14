# 🤖 AI-DOC-INTELLIGENCE

<div align="center">

![AI Doc Intel](https://img.shields.io/badge/AI-Document%20Intelligence-6366f1?style=for-the-badge&logo=openai&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

**Upload any document. Ask any question. Get AI-powered answers in milliseconds.**

[Live Demo](#) • [Report Bug](#) • [Request Feature](#)

</div>

---

## 📸 Screenshots

| Login Page | Dashboard | AI Chat |
|---|---|---|
| Dark theme login | Document management | Real-time AI answers |

---

## ✨ Features

- 📄 **Document Upload** — PDF, DOCX, TXT, Images
- 🤖 **AI-Powered Q&A** — Ask anything about your documents
- ⚡ **Fast Responses** — Powered by Groq LLaMA 3.3 70B (~500ms)
- 🔐 **JWT Authentication** — Secure login & register
- 📊 **Real-time Monitoring** — Grafana + Prometheus dashboard
- 🔄 **Workflow Automation** — n8n pipelines
- 🐳 **Docker** — One command setup
- 💰 **$0/month** — 100% FREE tier

---

## 🛠️ Tech Stack

### Frontend
| Tech | Purpose |
|---|---|
| ⚛️ React.js | UI Framework |
| 🎨 Tailwind CSS | Styling |
| 🔗 Axios | API Calls |
| 🧭 React Router | Navigation |

### Backend
| Tech | Purpose |
|---|---|
| 🐍 FastAPI | REST API |
| 🐘 PostgreSQL | Database |
| ⚡ Redis | Cache |
| 🔐 JWT | Authentication |

### AI & ML
| Tech | Purpose |
|---|---|
| 🤖 Groq LLaMA 3.3 70B | AI Engine (FREE) |
| 🌲 Pinecone | Vector Database |
| 📝 PyPDF2 | PDF Processing |

### DevOps
| Tech | Purpose |
|---|---|
| 🐳 Docker | Containerization |
| 📊 Grafana | Monitoring Dashboard |
| 🔥 Prometheus | Metrics Collection |
| 🔄 n8n | Workflow Automation |

---

## 🏗️ Architecture

```
User → React Frontend → FastAPI Backend → Groq AI → Answer
                              ↓
                        PostgreSQL (DB)
                              ↓
                        Redis (Cache)
                              ↓
                        n8n (Workflows)
                              ↓
                   Grafana + Prometheus (Monitoring)
```

---

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+
- Python 3.11+

### Step 1 — Clone & Setup

```bash
git clone https://github.com/yourusername/enterprise-ai-doc-intelligence.git
cd enterprise-ai-doc-intelligence
```

### Step 2 — Environment Setup

```bash
cp .env.example .env
```

Edit `.env` and add your FREE API keys:

```env
GROQ_API_KEY=your_groq_key_here
PINECONE_API_KEY=your_pinecone_key_here
```

### Step 3 — Start Backend (Docker)

```bash
cd docker
docker-compose up -d
```

### Step 4 — Start Frontend

```bash
cd frontend
npm install
npm start
```

### Step 5 — Open Browser

```
Frontend:   http://localhost:3001
API Docs:   http://localhost:8000/docs
n8n:        http://localhost:5678
Grafana:    http://localhost:3000
Prometheus: http://localhost:9090
```

---

## 🔑 FREE API Keys

### Groq API (FREE — No Credit Card)
```
https://console.groq.com/
→ Sign up → API Keys → Create API Key
```

### Pinecone (FREE — 100K vectors)
```
https://app.pinecone.io/
→ Sign up → Create Index
  Name: doc-intelligence
  Dimensions: 768
  Metric: cosine
```

---

## 📚 API Endpoints

### Authentication
```http
POST /api/auth/register   # Register
POST /api/auth/login      # Login → JWT Token
GET  /api/auth/me         # Get current user
```

### Documents
```http
POST   /api/documents/upload    # Upload document
GET    /api/documents/          # List documents
GET    /api/documents/{id}      # Get document
DELETE /api/documents/{id}      # Delete document
```

### Query
```http
POST /api/query/          # Ask AI question
GET  /api/query/history   # Query history
```

---

## 💰 Cost Breakdown

| Service | Cost |
|---|---|
| Groq AI (LLaMA 3.3 70B) | FREE ✅ |
| Pinecone (100K vectors) | FREE ✅ |
| PostgreSQL (Docker) | FREE ✅ |
| Redis (Docker) | FREE ✅ |
| n8n (Self-hosted) | FREE ✅ |
| Grafana (Docker) | FREE ✅ |
| **Total** | **$0/month** 🎉 |

---

## 📈 Performance

- ⚡ Response Time: ~500ms
- 📄 Document Processing: < 5 seconds
- 🔄 Concurrent Users: 100+
- 💾 Max File Size: 50MB

---

## 🗂️ Project Structure

```
enterprise-ai-doc-intelligence/
├── frontend/                   # React Frontend
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Login.js
│   │   │   ├── Register.js
│   │   │   ├── Dashboard.js
│   │   │   ├── Upload.js
│   │   │   └── Chat.js
│   │   ├── services/
│   │   │   └── api.js
│   │   └── App.js
├── fastapi-backend/            # FastAPI Backend
│   ├── app/
│   │   ├── routes/
│   │   │   ├── auth.py
│   │   │   ├── documents.py
│   │   │   └── query.py
│   │   ├── services/
│   │   │   ├── document_processor.py
│   │   │   └── rag_pipeline.py
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── config.py
├── docker/
│   ├── docker-compose.yml
│   └── prometheus.yml
├── n8n-workflows/
│   ├── document-processing.json
│   ├── query-pipeline.json
│   └── monitoring-alerts.json
├── .env.example
├── .gitignore
└── README.md
```

---

## 🤝 Contributing

1. Fork karo
2. Feature branch banao (`git checkout -b feature/AmazingFeature`)
3. Commit karo (`git commit -m 'Add AmazingFeature'`)
4. Push karo (`git push origin feature/AmazingFeature`)
5. Pull Request kholo

---

## 👨‍💻 Author

**Ashish Kumar Chaubey**

Full Stack Developer with Gen AI | B.Tech CSE 2025

📍 Noida | Open to Relocation | Immediate Joiner

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/yourprofile)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yourusername)

---

## 📝 License

MIT License — see [LICENSE](LICENSE) file

---

<div align="center">

**Built with ❤️ as part of #BuildInPublic journey**

⭐ Star this repo if you found it helpful!

</div>
