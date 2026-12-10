# Architecture

## System flow

```mermaid
flowchart LR
  U[User] --> FE[React + Vite]
  FE -->|POST /analyze request| API[FastAPI]
  API --> AI{Provider key configured?}
  AI -->|Yes| LLM[OpenAI-compatible JSON API]
  AI -->|No or provider error| RULES[Deterministic fallback]
  LLM --> V[Evidence validator]
  RULES --> V
  V -->|Validated analysis| FE
  FE -->|POST /generate| API
  API --> BRIEF[Brief and question generators]
  BRIEF --> FE
  FE --> LOCAL[Browser localStorage]
```

## Responsibilities

- `backend/app/api/routes.py`: Pydantic validated HTTP inputs and response generation.
- `backend/app/services/ai_service.py`: optional provider call and explicit fallback.
- `backend/app/validators/requirement_validator.py`: strict quote matching and vague-term detection.
- `backend/app/services/brief_generator.py`, `question_generator.py`: deterministic editable outputs.
- `frontend/src/App.tsx`: landing, input, analysis, editable brief and question views; local persistence and exports.

The API is stateless. Request history and edits are kept in the browser only. No authentication is present; production deployments should apply platform-level rate limiting and narrowly scoped CORS.
