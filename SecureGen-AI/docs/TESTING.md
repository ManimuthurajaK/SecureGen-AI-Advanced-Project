# Testing

Run from `backend/` after installing requirements:
```powershell
pytest -q
```
The tests use local deterministic functions and mock mode; they do not make paid model calls.
Add separate integration tests for real OpenAI, LangSmith, Presidio, ChromaDB and RAGAS
connections, and skip them unless explicit credentials/configuration are supplied.
