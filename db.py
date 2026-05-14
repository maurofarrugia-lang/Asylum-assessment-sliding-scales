# Asylum Assessment App for Measuring Indiscriminate Violence

A production-oriented MVP for asylum and international protection casework. The application helps protection officers assess indiscriminate violence at country, region, district, and custom geographic levels while preserving source traceability, auditability, and role-based workflows.

## What this repository includes

- Next.js + TypeScript + Tailwind frontend
- FastAPI + SQLAlchemy backend
- PostgreSQL-ready persistence model
- Violence calculation engine with configurable thresholds
- Sliding Scale Assessment Generator
- Source verification and citation model
- Assessment audit trail and export-ready data structures
- Sample seeded dataset for Afghanistan, Sudan, and Syria examples
- Dockerized local development setup
- Unit tests for the core analytical logic

## Product scope in this MVP

The MVP supports:

- country, region, district, and custom-area assessments
- configurable indicator periods: 1, 3, 6, 12 months and custom dates
- incidents per 100,000 inhabitants
- fatalities per 100,000 inhabitants
- civilian harm indicators
- increasing / stable / decreasing trend labels
- sliding-scale legal reasoning draft generation
- source traceability with URLs, publication dates, and access dates
- role model scaffolding for Protection Officer, Senior Officer, and Administrator

## Architecture

```text
frontend/   Next.js UI
backend/    FastAPI API, services, models, tests
docs/       API and deployment documentation
```

## Quick start

1. Copy environment template:

```bash
cp .env.example .env
```

2. Run the full stack:

```bash
docker compose up --build
```

3. Open:

- Frontend: http://localhost:3000
- Backend docs: http://localhost:8000/docs

## Default seeded accounts

After the first backend start, a default administrator is created from `.env` values:

- Email: `admin@example.org`
- Password: `ChangeMe123!`

Change both before any real deployment.

## Manual backend run

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp ../.env.example ../.env
uvicorn app.main:app --reload
```

## Manual frontend run

```bash
cd frontend
npm install
npm run dev
```

## Data model summary

The backend stores:

- countries
- regions
- districts
- violence incidents
- population snapshots
- source references
- risk thresholds
- assessments
- applicant circumstances
- generated narratives
- users and roles

## Important compliance note

This application is an analytical support tool. It does **not** replace the legal assessment of a protection officer.

## Source handling rules implemented in the app

- never fabricate sources
- always show source metadata for displayed indicator inputs
- flag missing data and low-confidence assessments
- separate factual data from generated analytical text

## Key API endpoints

- `POST /api/auth/login`
- `GET /api/geographies/tree`
- `GET /api/incidents/summary`
- `GET /api/thresholds`
- `PUT /api/thresholds/{id}`
- `POST /api/assessments/generate`
- `GET /api/assessments`
- `GET /api/sources/verification`

See `docs/API.md` and `docs/DEPLOYMENT.md` for details.
