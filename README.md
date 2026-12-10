# BriefReady

BriefReady turns incomplete client requests into evidence-grounded project briefs. It separates explicit details from vague language and unanswered questions so a freelancer or small team can agree on scope before work begins.

## Problem and solution

Client requests often omit scope, budget, schedule, content, and responsibilities. BriefReady preserves the original request, verifies every quote against its source, identifies common missing decisions, then prepares an editable brief and client questions. AI findings are treated as candidates, not facts. Without a provider key, the API visibly labels its deterministic rule-based fallback.

## Features

- Landing page and responsive analysis workspace.
- FastAPI `POST /analyze` and `POST /generate` APIs, plus `GET /health`.
- Configurable OpenAI-compatible chat completions provider and model.
- Evidence validation drops Confirmed and Unclear entries whose quote does not occur verbatim in the request; Missing entries cannot carry evidence.
- Transparent rule-based fallback when no key is set or the provider fails.
- Editable project brief, objectives, requirements, unresolved items, deliverables checklist, budget, timeline and responsibilities.
- Editable, prioritised clarification questions; copy actions, local recent history, JSON download, print-to-PDF export.

## Technology and structure

- Frontend: React, TypeScript, Vite, React Router, Lucide React, CSS.
- Backend: Python, FastAPI, Pydantic; standard-library HTTP client for provider calls.
- Persistence: browser localStorage only. Requests are not stored by the API.

```text
backend/app/       API, schemas, provider service, brief/questions, validator
backend/tests/     API and validation tests
frontend/src/      React pages, components, responsive styles
docs/              architecture, API, testing, team and Round 02 notes
```

## Prerequisites and local setup

Python 3.10+ and Node.js 20.19+ (or 22.12+) are needed for current Vite 8.

Backend (PowerShell):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload --app-dir backend
```

Frontend, in a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the Vite URL (normally `http://localhost:5173`). Set `VITE_API_URL` at frontend build time when the API is not at `http://localhost:8000`.

## Environment

See `.env.example`. Backend variables: `OPENAI_API_KEY` (optional; omit for fallback), `OPENAI_MODEL`, `OPENAI_BASE_URL`, and comma-separated `CORS_ORIGINS`. The key stays on the backend. Frontend `VITE_API_URL` is a public API base URL, never a secret.

## API, AI and validation

See [API_DOCUMENTATION.md](API_DOCUMENTATION.md). `/analyze` accepts `{ "request": "..." }`; `/generate` accepts the returned validated analysis. The provider uses an OpenAI-compatible chat completions endpoint with JSON response format and a 25-second timeout. The original request is retained in the response for evidence review. The validator requires exact, case-insensitive evidence substrings for Confirmed and Unclear findings. This is useful grounding but does not establish semantic entailment; human review remains necessary.

## Tests

```powershell
pip install -r backend\requirements.txt
pytest backend\tests -q
cd frontend
npm install
npm run build
```

Automated backend checks cover health, input validation, fallback output, evidence filtering, explicit requirements and brief generation. Manual browser checks are still needed for responsive layout, localStorage, clipboard permissions and print-to-PDF. See [TESTING_REPORT.md](TESTING_REPORT.md).

## Deploy

Render configuration is in `render.yaml`; deploy the repository as a Blueprint or create a Python web service using that file. Set `CORS_ORIGINS` to the deployed Vercel origin, and optionally set `OPENAI_API_KEY` in Render’s secret environment settings. Verify `/health` after deploy.

For Vercel, import the repository and set Root Directory to `frontend`; build command `npm run build`, output `dist`, and set `VITE_API_URL` to the Render service URL before building. `vercel.json` is available for CLI deployment. No deployment has been performed or verified as part of this source change.

## Privacy and security

The API does not persist request bodies or log request text. Browser history is stored in localStorage on the user’s device and can be cleared through browser storage settings. Do not put client secrets into a shared browser. Configure production CORS narrowly and keep provider credentials in backend secret variables. The configured LLM provider receives request text when enabled; confirm the provider’s data handling terms for your use case.

## Contributors

Team BPMCEANS: MD. Sahil (team leader, UI/UX and frontend); Arshan Rahman (AI/ML and backend); Abdullah Nasir (product research and QA). These are the assigned roles supplied in the project brief; individual task completion should be confirmed by the team. See [TEAM_CONTRIBUTIONS.md](TEAM_CONTRIBUTIONS.md).

## Known limitations and next steps

- The deterministic fallback uses lightweight phrase and project-domain heuristics; it can miss complex clauses, disagreement, or unusual project types.
- Exact substring matching prevents invented quotes but does not guarantee the quoted evidence supports the claim.
- Provider integration is OpenAI-compatible; other vendors need a compatible endpoint or adapter.
- No account system, server-side database, authentication, rate limiting or deployed instance is included.
- PDF export uses the browser print dialog; choose “Save as PDF.”
- Add semantic entailment checks, richer conflict detection, editable questions in local storage (currently persisted with workspace edits), and broader end-to-end accessibility/device coverage.
