# 🚀 FastAPI Production Template

> Production-ready FastAPI boilerplate with PostgreSQL, Docker, JWT auth and clean architecture

---

## ✨ What's Included

| Category | Technology |
|---|---|
| **Framework** | FastAPI 0.110 + Uvicorn |
| **Database** | PostgreSQL 15 |
| **ORM** | SQLAlchemy 2.0 (async) |
| **Migrations** | Alembic |
| **Auth** | JWT (access + refresh tokens) |
| **Password hashing** | bcrypt via passlib |
| **Validation** | Pydantic v2 |
| **Config** | pydantic-settings + `.env` |
| **Logging** | Structured logging, configurable level |
| **Containerization** | Docker + Docker Compose |

---

## 🏗️ Architecture

```
fastapi-template/
│
├── app/
│   ├── api/
│   │   └── v1/
│   │       └── endpoints/      # auth.py, users.py, health.py
│   ├── core/
│   │   ├── config.py           # pydantic-settings config
│   │   ├── security.py         # JWT, password hashing
│   │   ├── logging.py          # structured logging setup
│   │   └── dependencies.py     # FastAPI DI: get_db, get_current_user
│   ├── db/
│   │   ├── base.py             # engine, session, Base
│   │   └── init_db.py          # DB init & seed
│   ├── models/
│   │   └── user.py             # User ORM model
│   ├── schemas/
│   │   ├── user.py             # UserCreate, UserResponse
│   │   └── token.py            # Token, TokenData
│   └── services/
│       └── user_service.py     # user CRUD logic
│
├── alembic/
│   ├── versions/               # migration files
│   └── env.py
│
├── docker/
│   └── Dockerfile
│
├── docker-compose.yml
├── alembic.ini
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone & configure

```bash
git clone https://github.com/yourname/fastapi-template.git
cd fastapi-template
cp .env.example .env
# Edit .env — set SECRET_KEY and DB credentials
```

### 2. Start with Docker

```bash
docker-compose up -d
```

### 3. Run migrations

```bash
docker-compose exec api alembic upgrade head
```

### 4. Explore the API

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- Health: `http://localhost:8000/health`

---

## ⚙️ Environment Variables

See [`.env.example`](.env.example) for full reference.

```env
SECRET_KEY                  — JWT signing secret (generate with: openssl rand -hex 32)
DATABASE_URL                — PostgreSQL DSN
ACCESS_TOKEN_EXPIRE_MINUTES — JWT expiry (default: 1440 = 24h)
REFRESH_TOKEN_EXPIRE_DAYS   — Refresh token expiry (default: 30)
DEBUG                       — Enable debug logging
```

---

## 📡 API Endpoints

### Auth

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/v1/auth/register` | Register new user |
| `POST` | `/api/v1/auth/login` | Login, receive JWT |
| `POST` | `/api/v1/auth/refresh` | Refresh access token |
| `POST` | `/api/v1/auth/logout` | Invalidate token |

### Users

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/users/me` | Get current user |
| `PATCH` | `/api/v1/users/me` | Update current user |
| `GET` | `/api/v1/users` | List users (admin) |

### System

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |
| `GET` | `/api/v1/health/db` | DB connectivity check |

---

## 🔑 Auth Flow

```
POST /auth/register  →  201 Created
POST /auth/login     →  { access_token, refresh_token }
GET  /users/me       →  Authorization: Bearer <access_token>
POST /auth/refresh   →  { access_token }  (using refresh_token)
```

---

## 🧱 How to Extend

This template is intentionally minimal. To add a new feature:

1. Create a model in `app/models/`
2. Create Pydantic schemas in `app/schemas/`
3. Add service logic in `app/services/`
4. Add endpoints in `app/api/v1/endpoints/`
5. Register the router in `app/main.py`
6. Generate a migration: `alembic revision --autogenerate -m "description"`

---

## 🔒 Security Notes

- Passwords hashed with bcrypt (cost factor 12)
- JWT signed with HS256
- Tokens validated on every protected request
- Refresh tokens stored in DB (revocable)
- CORS configured — restrict `allow_origins` in production

---

## 🧪 Running Tests

```bash
docker-compose exec api pytest tests/ -v
```

---

## 📄 License

MIT — use freely, attribution appreciated.
