# FinFlow — Fintech Growth & Experimentation Platform

A fintech application designed to demonstrate backend engineering, data engineering, product analytics, and growth experimentation.

FinFlow is an educational project that simulates the technical foundations of a digital financial platform, with a focus on scalable APIs, data-driven product development, and experimentation.

> **Disclaimer:** FinFlow is a fictional educational project. It does not process real financial transactions or handle real money.

---

## Project Overview

The goal of FinFlow is to build a fintech platform that combines application development with data engineering and product analytics.

The project explores how backend systems, event tracking, data pipelines, and experimentation frameworks can work together to support product growth and data-driven decisions.

The development is organized into incremental stages, starting with the backend foundation and evolving toward financial operations, analytics, and experimentation capabilities.

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Validation & Configuration | Pydantic, Pydantic Settings |
| Password Security | Argon2 |
| Infrastructure | Docker, Docker Compose |
| Testing | Pytest |
| API Documentation | OpenAPI, Swagger UI |

Additional technologies will be introduced as the project evolves.

## Current Features

### Backend API
- REST API built with FastAPI.
- Automatic API documentation through Swagger UI.
- Health check endpoint.
- Modular application structure.

### User Management
- User registration.
- User listing.
- User lookup by ID.
- Email uniqueness validation.
- Password hashing using Argon2.
- Input and response validation using Pydantic.

### Database
- PostgreSQL database running through Docker Compose.
- SQLAlchemy ORM integration.
- Database connection management.
- Schema versioning with Alembic.
- Initial user database model.

## Project Structure

```text
finflow/
├── backend/
│   └── api/
│       ├── app/
│       │   ├── core/
│       │   │   ├── config.py
│       │   │   └── security.py
│       │   ├── db/
│       │   │   ├── dependencies.py
│       │   │   └── session.py
│       │   ├── models/
│       │   │   └── user.py
│       │   ├── routers/
│       │   │   ├── health.py
│       │   │   └── users.py
│       │   ├── schemas/
│       │   │   └── user.py
│       │   └── main.py
│       ├── migrations/
│       ├── tests/
│       ├── alembic.ini
│       └── requirements.txt
├── analytics/
├── experiments/
├── frontend/
├── infrastructure/
├── docs/
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.14
- Docker Desktop
- Git

### 1. Clone the repository

```bash
git clone https://github.com/ericrva/finflow-growth-platform.git

cd finflow-growth-platform
```

### 2. Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

Configure the PostgreSQL credentials in `.env`.

The PostgreSQL password must match the value configured in Docker Compose.

Never commit your `.env` file.

### 3. Start PostgreSQL

```bash
docker compose up -d
```

Check the container:

```bash
docker compose ps
```

### 4. Set up the Python environment

On Windows using Git Bash:

```bash
py -3.14 -m venv .venv

source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r backend/api/requirements.txt
```

### 5. Apply database migrations

From the project root:

```bash
cd backend/api

alembic upgrade head
```

### 6. Start the API

```bash
fastapi dev backend/api/app/main.py
```

The API will be available at:

http://127.0.0.1:8000

### 7. Access API documentation

Swagger UI:

http://127.0.0.1:8000/docs

OpenAPI specification:

http://127.0.0.1:8000/openapi.json

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | API health check |
| POST | `/users` | Register a new user |
| GET | `/users` | List registered users |
| GET | `/users/{user_id}` | Retrieve a user by ID |

### User Registration Example

Request:

```json
{
  "email": "user@finflow.com",
  "full_name": "Example User",
  "password": "SecurePassword123"
}
```

Successful response:

```json
{
  "id": 1,
  "email": "user@finflow.com",
  "full_name": "Example User",
  "is_active": true,
  "created_at": "2026-12-02T20:00:00Z"
}
```

Passwords are hashed using Argon2 and are never returned by the API.Passwords are hashed using Argon2 and are never returned by the API.

## Roadmap

The project is being developed incrementally.

### Phase 1 — Backend Foundation
- [x] FastAPI application setup
- [x] PostgreSQL integration
- [x] SQLAlchemy ORM
- [x] Alembic migrations
- [x] Environment configuration
- [x] User model
- [x] User registration and retrieval
- [x] Password hashing with Argon2

### Phase 2 — Authentication & Financial Core
- [ ] JWT authentication
- [ ] Protected API endpoints
- [ ] User account management
- [ ] Financial accounts
- [ ] Transaction management
- [ ] Transaction history

### Phase 3 — Event Tracking & Data Engineering
- [ ] Application event tracking
- [ ] Event collection architecture
- [ ] Data ingestion pipelines
- [ ] Data transformation
- [ ] Analytical data models

### Phase 4 — Growth & Experimentation
- [ ] Feature flags
- [ ] A/B testing framework
- [ ] Experiment assignment
- [ ] Conversion tracking
- [ ] Retention analysis
- [ ] Experiment performance metrics

### Phase 5 — Analytics & Visualization
- [ ] Growth analytics dashboard
- [ ] Funnel analysis
- [ ] User behavior analysis
- [ ] Experiment results visualization
- [ ] Product performance indicators

## Project Goals

FinFlow aims to demonstrate practical experience in:

- Designing and developing REST APIs.
- Building backend services with Python.
- Relational database modeling and management.
- Secure user authentication and authorization.
- Data ingestion and transformation pipelines.
- Event-driven analytics.
- Experimentation and feature management.
- Product analytics and growth metrics.

## Author

**Eric Almeida**

Data Engineer | Python | SQL | Databricks | Backend Engineering

GitHub: https://github.com/ericrva
