# FastAPI Task API

REST API with JWT authentication, role-based access control, task CRUD, API versioning, validation, PostgreSQL support, Swagger documentation, and Docker.

## Features

- User registration and login
- Argon2 password hashing
- JWT bearer authentication
- User/admin RBAC
- Task CRUD with ownership authorization
- Pydantic request validation
- `/api/v1` API versioning
- Swagger/OpenAPI docs
- PostgreSQL + SQLAlchemy
- Docker Compose

## Local quick start

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env`.

For the fastest local test, set:

```env
DATABASE_URL=sqlite:///./task_api.db
```

Run:

```bash
uvicorn app.main:app --reload
```

Open Swagger at `http://127.0.0.1:8000/docs`.

## Docker + PostgreSQL

```bash
docker compose up --build
```

## API endpoints

| Method | Endpoint                   | Access        |
| ------ | -------------------------- | ------------- |
| GET    | `/health`                  | Public        |
| POST   | `/api/v1/auth/register`    | Public        |
| POST   | `/api/v1/auth/login`       | Public        |
| GET    | `/api/v1/users/me`         | Authenticated |
| POST   | `/api/v1/tasks`            | Authenticated |
| GET    | `/api/v1/tasks`            | Authenticated |
| GET    | `/api/v1/tasks/{id}`       | Owner         |
| PUT    | `/api/v1/tasks/{id}`       | Owner         |
| DELETE | `/api/v1/tasks/{id}`       | Owner         |
| GET    | `/api/v1/admin/users`      | Admin         |
| GET    | `/api/v1/admin/tasks`      | Admin         |
| DELETE | `/api/v1/admin/tasks/{id}` | Admin         |

## Swagger login note

The login endpoint uses OAuth2 password form fields. Enter either the username or email in Swagger's `username` field.

## Create an admin

```bash
python scripts/create_admin.py
```

Public registration always creates a normal `user`. This prevents client-controlled privilege escalation.

## Scalability note

The API is organized by routers, schemas, models, dependencies, and services so new modules can be introduced without growing a monolithic `main.py`. For higher traffic, deploy multiple stateless API instances behind a load balancer, use managed PostgreSQL with connection pooling, add Redis for suitable read-heavy/cacheable data, move slow jobs to a background worker, and centralize structured logs and metrics. JWT access tokens keep API instances stateless. Database migrations should be managed with Alembic before production deployment.

## Security notes

- Passwords are hashed with Argon2 and never stored as plaintext.
- JWT expiry is enforced during decoding.
- Public registration cannot choose an admin role.
- Task ownership is checked server-side.
- Admin endpoints require an explicit admin dependency.
- Secrets are loaded from environment variables.
- CORS origins are explicitly configured.

## Personal Note

- Models → Database representation
- Schemas → API input/output
- Services → Business logic
- Security → Hashing + JWT
- Dependencies → Authentication
- Router → Route organization
- Main → Application assembly
