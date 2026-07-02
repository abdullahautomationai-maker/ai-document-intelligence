# 🧠 AI Document Intelligence Platform

A full-stack application that uses a locally-hosted LLM to automatically extract summaries, key points, keywords, important dates, and people mentioned from uploaded PDF documents — plus a Q&A interface to ask questions about any document.

## Features

- 📄 PDF upload and text extraction
- 🤖 AI-generated summaries, key points, keywords, dates, and people — powered by a free, local LLM (Ollama + Qwen2.5)
- 💬 Ask natural-language questions about any processed document
- 📧 Automatic email notifications when processing completes
- ⚡ Asynchronous background processing via Celery + Redis
- 🎨 React dashboard with live status updates and search
- 🐳 Fully containerized with Docker Compose
- ✅ Unit tested with pytest

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI, SQLAlchemy, PostgreSQL |
| Task Queue | Celery + Redis |
| AI | Ollama (Qwen2.5), running locally — no API keys, no cost |
| PDF Processing | PyMuPDF |
| Frontend | React (Vite), React Router, Axios |
| Testing | Pytest |
| Deployment | Docker, Docker Compose |

## Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   React     │ ───► │   FastAPI    │ ───► │  PostgreSQL │
│  Frontend   │      │   Backend    │      │  (metadata) │
└─────────────┘      └──────┬───────┘      └─────────────┘
                             │
                             ▼
                      ┌─────────────┐      ┌─────────────┐
                      │    Redis    │ ◄──► │   Celery    │
                      │  (broker)   │      │   Worker    │
                      └─────────────┘      └──────┬──────┘
                                                   │
                                                   ▼
                                            ┌─────────────┐
                                            │   Ollama    │
                                            │ (local LLM) │
                                            └─────────────┘
```

## Getting Started

### Prerequisites

- Docker & Docker Compose
- [Ollama](https://ollama.com) installed locally, with a model pulled:
```
  ollama pull qwen2.5:3b
```

### Setup

1. Clone the repo:
```
   git clone https://github.com/YOUR_USERNAME/ai-document-intelligence.git
   cd ai-document-intelligence
```

2. Create a `.env` file in the project root:
```
   EMAIL_SENDER=your_gmail@gmail.com
   EMAIL_PASSWORD=your_gmail_app_password
   EMAIL_RECEIVER=your_gmail@gmail.com
```

3. Start everything:
```
   docker-compose up --build
```

4. Initialize the database (first run only):
```
   docker exec -it backend-api python create_tables.py
```

5. Open the app:
   - Frontend: http://localhost:5173
   - API docs: http://localhost:8000/docs

## Running Tests

```
cd backend
pytest tests/ -v
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/documents/upload` | Upload a PDF for processing |
| GET | `/documents/` | List all documents (supports `?search=`) |
| GET | `/documents/{id}` | Get a specific document |
| DELETE | `/documents/{id}` | Delete a document |
| POST | `/documents/{id}/ask` | Ask a question about a document |

## License

MIT