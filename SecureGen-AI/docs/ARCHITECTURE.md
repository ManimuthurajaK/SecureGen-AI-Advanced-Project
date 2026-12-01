# Architecture

React (Vite) calls FastAPI over JSON/HTTP. FastAPI validates request schemas, runs deterministic
security checks, invokes the selected model provider, and persists event/evaluation/execution
metadata in SQLite through SQLAlchemy.

## Request flow
1. React submits a user prompt.
2. API schema limits and validates the request.
3. PromptShield scans for configured injection patterns.
4. PrivacyGuard masks detected email/phone data before model invocation.
5. Mock provider returns a deterministic demonstration response by default.
6. Execution metadata is stored without raw prompt content.
7. React displays the result and dashboard summary refreshes.

## Boundaries
- `security.py`: deterministic security and privacy rules.
- `services.py`: evaluation and mock model helper logic.
- `models.py` / `database.py`: persistence.
- `main.py`: API composition and route definitions.
- `frontend/src`: presentation and API client.

## Current starter limitations
The RAG module uses keyword-overlap retrieval and TXT/MD uploads, not embeddings or ChromaDB.
Hallucination evaluation uses normalized exact matching. Presidio, RAGAS, LangSmith and
Hugging Face are not wired into runtime flows yet. These are explicit extension points.
