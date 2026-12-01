# SecureGen AI
A modular GenAI security, testing, evaluation and observability platform.

## Included in this starter
- FastAPI backend + SQLite/SQLAlchemy persistence
- Prompt-injection heuristic scanner and security event history
- PII detection/masking (regex baseline; Presidio optional dependency)
- Input/output JSON validation
- Configurable guardrail checks
- Reference-based hallucination mismatch checks
- Mock LLM provider (works without paid API credentials)
- Basic LLM evaluation and retrieval-based RAG demo
- Execution metrics/logs and dashboard summary
- React + TypeScript + Vite dashboard with module navigation and API integration
- Pytest tests

> Security note: this is a learning/portfolio foundation, not a certified security product.
> Prompt-injection and hallucination detection are probabilistic/heuristic; never treat a score
> as a guarantee. Review security documentation before exposing it to the internet.

## Requirements
- Python 3.11+
- Node.js 20+ and npm
- Git (optional)
- VS Code (recommended)

## Run on Windows PowerShell

### 1. Backend
```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```
Backend: http://127.0.0.1:8000  
Swagger: http://127.0.0.1:8000/docs

### 2. Frontend (new terminal)
```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```
Frontend: http://localhost:5173

The frontend calls `http://127.0.0.1:8000` by default. No OpenAI or LangSmith key is
required for mock mode.

## Configuration
Edit `backend/.env`:
- `LLM_PROVIDER=mock` (default)
- `OPENAI_API_KEY` only if using OpenAI
- `LANGSMITH_TRACING` and `LANGSMITH_API_KEY` only if explicitly enabling tracing

Never commit `.env`. Never place backend secrets in frontend variables.

## Main API endpoints
- `GET /api/dashboard/summary`
- `GET /api/dashboard/activity`
- `POST /api/security/prompt-scan`
- `GET /api/security/events`
- `POST /api/privacy/scan`
- `POST /api/privacy/mask`
- `POST /api/validation/input`
- `POST /api/validation/output`
- `GET /api/config/security-status`
- `POST /api/guardrails/check`
- `POST /api/hallucination/evaluate`
- `POST /api/evaluation/run`
- `POST /api/rag/documents/upload`
- `POST /api/rag/query`
- `POST /api/rag/evaluate`
- `POST /api/testing/run`
- `GET /api/testing/results`
- `GET /api/observability/metrics`
- `GET /api/observability/logs`

## Tests
```powershell
cd backend
pytest -q
```

## Project layout
```text
SecureGen-AI/
  backend/app/       FastAPI services, routers, models, database
  backend/tests/     automated tests
  frontend/src/      React application
  docs/              architecture and security notes
```

## Suggested development sequence
1. Run backend and frontend in mock mode.
2. Read `docs/ARCHITECTURE.md` and trace one request end-to-end.
3. Run tests and add your own attack/privacy test cases.
4. Add OpenAI/LangSmith credentials only in backend `.env`.
5. Extend the RAG pipeline with persistent ChromaDB and RAGAS evaluation before production use.
