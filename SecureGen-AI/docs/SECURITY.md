# Security notes

- Keep `.env` local and out of version control.
- Backend secrets must never be placed in `VITE_*` variables.
- Use synthetic test data only.
- Prompt injection rules are examples, not complete detection.
- Treat retrieved document text as untrusted; it may contain hostile instructions.
- Do not log prompts, model output, credentials, or PII.
- Add authentication, authorization, CSRF strategy, HTTPS, rate limiting, upload malware
  scanning, retention controls and production database migrations before deployment.
- Do not expose this learning server publicly without a security review.
