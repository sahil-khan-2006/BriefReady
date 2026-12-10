# API documentation

Base URL for local development: `http://localhost:8000`. JSON request and response bodies use UTF-8. Interactive OpenAPI docs are available at `/docs`.

## `GET /health`

Returns `200 {"status":"ok","service":"briefready-api"}`.

## `POST /analyze`

Request: `{ "request": "Build a modern website for my business as soon as possible." }`. The request must contain 12–12,000 characters. Pydantic returns `422` for invalid input.

Response fields: `original_request`, arrays `confirmed`, `unclear`, `missing`, `vague_terms`, `summary`, and `mode`. Confirmed/Unclear entries have `text`, `evidence` (must be verbatim within source), and optional `reason`. Missing entries have `text` and reason, with no evidence. `mode` distinguishes AI plus verification from rule fallback/provider failure.

## `POST /generate`

Request: `{ "analysis": <validated /analyze response> }`. Response: `{ "brief": {title, overview, objectives, confirmed_requirements, unresolved_requirements, features, deliverables, timeline, budget, client_responsibilities, notes}, "questions": [{"text":"...","priority":"High|Medium"}] }`. Empty facts such as budget/timeline stay “To be confirmed.” The frontend edits and persists the result locally.

## Errors and operation

FastAPI validation errors use `422`; unexpected server errors use standard `5xx`. The frontend displays API/network failures. Provider calls have a 25-second timeout and failures select the labelled rule fallback. Request text is not written to application logs. Configure `CORS_ORIGINS` to a comma-separated allowlist.

## Environment

`OPENAI_API_KEY` (optional), `OPENAI_MODEL` (default `gpt-4o-mini`), `OPENAI_BASE_URL` (default OpenAI API v1), `CORS_ORIGINS` (default local Vite origin). Set `VITE_API_URL` at frontend build time.
