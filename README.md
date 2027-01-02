# LA ROULETTE

A full-stack football jersey store, named after Zidane's signature turn.

**Status: in progress.** Checkpoint 1 done — FastAPI backend skeleton with a health endpoint, running and verified. Building checkpoint by checkpoint.

## What this will be

- Real jerseys from every first-division club in Europe's top five leagues — Premier League (20), La Liga (20), Serie A (20), Bundesliga (18), Ligue 1 (18). 96 clubs, home / away / third kits.
- League and club filters, search, and pagination as core features, not afterthoughts.
- Black, modern interface with rotational motion — the "turn" is the design language: product cards that turn to reveal the back of the jersey, a roulette-wheel loading motif.
- Every clickable component works. No dead buttons.
- Smoothness is a hard requirement: the app must never lag or hang while using it.

## Stack

- **Backend:** FastAPI (Python), PostgreSQL / SQLite, Razorpay in test mode
- **Frontend:** React
- Auth and authorization, CRUD REST APIs, search, pagination, product management, payments with idempotency

Payments stay in test mode — there is no inventory or supplier behind the store. The catalog is real; the checkout is a learning build.

## Why

One app that forces every core full-stack skill to be learned properly. If I can explain every part of this app, I can explain most CRUD backends in an interview. Load handling will be measured with load tests and reported with real numbers, not claimed.

## Run the backend (current state)

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/health` — it should return `{"status": "ok"}`. API docs at `http://127.0.0.1:8000/docs`.

## Roadmap

1. ✅ Checkpoint 1 — repo + FastAPI skeleton + health endpoint
2. Database schema and models
3. Product catalog APIs with search, filters, pagination
4. Auth and authorization
5. Cart, checkout, Razorpay test payments with idempotency
6. React storefront with motion
7. Load test and report measured numbers
