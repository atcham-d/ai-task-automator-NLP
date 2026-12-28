# FlowAI

FlowAI builds automations from a plain-English description or a visual node editor, then runs them on a schedule, on a Trello webhook, or on demand. Each run is logged.

## What works today

- **Rule-based NLP parser.** Turns a sentence such as "When a Trello card moves to Done, send a Slack message" into a workflow. It is deterministic, makes no LLM calls, and needs no external API. Its language coverage is narrower than LLM-based builders; `docs/NLP_SYNTAX.md` lists what it understands.
- **Visual editor.** Built on React Flow. Saved workflows load back onto the canvas.
- **Triggers:** cron schedule, Trello webhook (HMAC-SHA1 signature check), and manual run.
- **Actions:** HTTP requests, Slack and Discord webhooks.
- **Logs:** each run records its steps, duration and status.
- **Auth:** Supabase email and Google sign-in. Integration secrets are encrypted at rest with Fernet.

Not yet implemented: email/SMTP and Trello actions (they fail with "not yet implemented"), and workflow conditions are stored but not evaluated. See `TODO.md`.

## Stack

- Frontend: React, TypeScript, Vite, Tailwind CSS, React Flow.
- Backend: FastAPI, Pydantic, APScheduler, httpx.
- Data and auth: Supabase (Postgres, row-level security). The schema is in `supabase/schema.sql`.

## Running locally

### Prerequisites
- Python 3.11 or newer
- Node.js 20.19 or newer, or 22.12 or newer (required by Vite 7)
- A Supabase project

### Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then fill in real values
uvicorn app.main:app --reload --port 8000
```

To run the backend tests, also install pytest: `pip install pytest`.

### Frontend
```bash
cd frontend
npm ci
# create frontend/.env with the VITE_ variables below
npm run dev            # http://localhost:5173
```

### Backend environment variables

| Variable | Required | Purpose |
|---|---|---|
| `SUPABASE_URL` | yes | Your Supabase project URL |
| `SUPABASE_KEY` | yes | Supabase key used by the backend |
| `SUPABASE_JWT_SECRET` | yes | Verifies Supabase user tokens |
| `SECRET_KEY` | yes | Signs application tokens |
| `ENCRYPTION_KEY` | yes | Fernet key for integration secrets. Generate one (see `.env.example`); changing it makes stored secrets unreadable |
| `TRELLO_WEBHOOK_SECRET` | yes | Verifies Trello webhook signatures |
| `TRELLO_WEBHOOK_CALLBACK_URL` | no | Public URL Trello calls. Must match the webhook registration |
| `ALLOWED_ORIGINS` | no | Comma-separated CORS origins |
| `ALLOWED_ORIGIN_REGEX` | no | Extra CORS origin pattern (defaults to `*.vercel.app`) |
| `ENABLE_AUTH_BYPASS` | no | Development only. Skips auth checks. Never enable in production |

The backend refuses to start if a required variable is missing. Nothing is read from source code.

### Frontend environment variables

| Variable | Purpose |
|---|---|
| `VITE_SUPABASE_URL` | Supabase project URL |
| `VITE_SUPABASE_ANON_KEY` | Supabase anonymous (public) key |
| `VITE_API_URL` | Backend URL, e.g. `http://127.0.0.1:8000` |
| `VITE_DEV_BYPASS` | Development only. `true` enables a fake login |

## Tests and checks

```bash
cd backend && python -m pytest -q       # backend tests (pytest.ini limits collection to backend/tests)
cd ../frontend && npm run lint && npm run build
```

CI (`.github/workflows/ci.yml`) runs the same commands on every pull request.

## Deployment

- **Backend (Render):** install with `pip install -r requirements.txt`, start with
  `gunicorn app.main:app --workers 1 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT`.
  Keep one worker: the scheduler runs in-process, so each extra worker would run every scheduled workflow again.
- **Frontend (Vercel):** root directory `frontend`, framework preset Vite, build `npm run build`, output `dist`. `frontend/vercel.json` rewrites routes to the single-page app.

## Documentation

- [NLP syntax](docs/NLP_SYNTAX.md)
- API docs are served at `/docs` on a running backend.

## Security

Secrets are never read from source code, and `.env` files are git-ignored. If you find a committed secret, rotate it first. See `TODO.md` for the rotation list.

## Licence

No licence file has been added yet. Until one is, the code is not licensed for reuse.
