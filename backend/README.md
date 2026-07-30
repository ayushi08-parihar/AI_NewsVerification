# VeriNews API

FastAPI backend for evidence-first news verification. It accepts pasted articles or public
article URLs, processes them asynchronously, stores reports in SQLite, and exposes the API
contract expected by the Next.js frontend.

## Verification modes

- `VERIFICATION_PROVIDER=auto` uses OpenAI when `OPENAI_API_KEY` is present. It uses the
  Responses API with the `web_search` tool and Pydantic structured output.
- Without a key, the local provider extracts candidate factual claims but deliberately returns
  `Insufficient evidence`. It never fabricates citations or pretends to fact-check offline.
- `VERIFICATION_PROVIDER=openai` makes provider errors fail the job instead of falling back.

The OpenAI integration follows the official [web search](https://developers.openai.com/api/docs/guides/tools-web-search)
and [structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs) guides.

## Local setup

```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

API documentation is available at `http://localhost:8000/docs`; health is at
`http://localhost:8000/api/v1/health`.

Run tests and static checks:

```powershell
pytest
ruff check app tests
```

## API endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/api/v1/articles/analyze-text` | Queue pasted article analysis |
| POST | `/api/v1/articles/analyze-url` | Safely fetch and queue a public URL |
| GET | `/api/v1/analyses/{id}` | Poll job state or retrieve completed report |
| POST | `/api/v1/claims/verify` | Verify one standalone claim |
| GET | `/api/v1/reports/recent` | Recent completed reports |
| GET | `/api/v1/dashboard/statistics` | Aggregate dashboard metrics |
| POST | `/api/v1/auth/register` | Create an account and JWT |
| POST | `/api/v1/auth/login` | Authenticate and receive a JWT |
| GET | `/api/v1/auth/me` | Retrieve the authenticated user |

FastAPI background tasks and SQLite are suitable for a single-instance MVP. For production,
move jobs to a durable queue (for example, Redis plus a worker) and use PostgreSQL.
