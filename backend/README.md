# LoopRPF Backend

## API Endpoints

Protected endpoints require `Authorization: Bearer <access-token>`. To renew an
access token, send the refresh token as
`Authorization: Bearer <refresh-token>` to `/api/auth/refresh`.

| Method | Endpoint | Protected | Request | Success response | Purpose |
|---|---|---|---|---|---|
| `GET` | `/health` | No | None | `200` `{"status":"ok"}` | Check that the backend is running. |
| `GET` | `/protected` | Yes | Bearer token | `200` `{"user_id": "...", "role": "..."}` | Return the identity and role from the access token. |
| `GET` | `/api/auth/login` | No | JSON body: `{"email":"...", "password":"..."}` | `200` `{"accesstoken":"...", "refreshtoken":"..."}` | Authenticate a user and issue tokens. |
| `GET` | `/api/auth/me` | Yes | Bearer token | `200` `UserResponse` | Return the authenticated user's profile. |
| `GET` | `/api/auth/refresh` | No | Bearer refresh token | `200` `{"accesstoken":"...", "refreshtoken":"..."}` | Validate a refresh token and issue a new access token. |
| `GET` | `/api/users/` | Yes | Bearer token | `200` `UserResponse` | Return the authenticated user's profile. |
| `POST` | `/api/users/` | Yes | JSON body: `UserCreate` (`name`, `email`, `password`, optional `role`) | `200` `UserResponse` | Create a user. |
| `DELETE` | `/api/users/` | Yes | Bearer token | `200` `null` | Deactivate the authenticated user's account. |
| `GET` | `/api/roles/{role_id}` | Yes | `role_id`: UUID path parameter | `200` `RoleResponse` | Get a role by ID. |
| `POST` | `/api/roles/` | Yes | JSON body: `RoleCreate` (`name`, optional `created_by`) | `201` `RoleResponse` | Create a role. |
| `DELETE` | `/api/roles/{role_id}` | Yes | `role_id`: UUID path parameter | `204` No content | Deactivate a role. |
| `GET` | `/docs` | Yes | Bearer token | `200` Swagger UI | Open interactive API documentation. |
| `GET` | `/redoc` | Yes | Bearer token | `200` ReDoc UI | Open the ReDoc API documentation. |
| `GET` | `/openapi.json` | Yes | Bearer token | `200` OpenAPI document | Retrieve the generated API schema. |

`UserResponse` contains `id`, `name`, `email`, `role`, `created_at`, and
`updated_at`. `RoleResponse` contains `id`, `name`, `created_by`, `created_at`,
`updated_at`, and `is_active`. `UserCreate` requires `name`, `email`, and
`password`; `role` is optional. `RoleCreate` requires `name`; `created_by` is
optional.

The middleware also permits CORS `OPTIONS` preflight requests without a token.

## Auth endpoint tests

The auth endpoint tests use the real database and JWT implementation. Configure
a dedicated test database and a test-only signing key before running them:

```bash
export TEST_DATABASE_URL="sqlite:////tmp/looprpf-auth-tests.db"
export TEST_JWT_SECRET_KEY="$(openssl rand -hex 32)"
uv run python -m unittest discover -s tests -p 'test_auth.py'
```

`TEST_DATABASE_URL` may point to a dedicated PostgreSQL test database instead.
The tests create the schema if needed and remove the user and role they create.
The module-scoped login fixture obtains tokens once and shares the response
between the endpoint tests. Do not point the database variable at production.

## Backend Directory Structure

```text
backend/
├── .dockerignore
├── .env.example
├── .gitignore
├── .python-version
├── Dockerfile
├── README.md
├── alembic.ini
├── main.py
├── pyproject.toml
├── uv.lock
├── alembic/
│   ├── README
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       ├── 4ce3b95ddc31_create_user_and_role_tables.py
│       ├── 7d829dcdb48b_update_existing_table.py
│       ├── 91380be8e071_create_users_and_roles.py
│       └── c3c41bd30b90_remove_user_name_length_constraint.py
├── auth/
│   ├── controller.py
│   ├── dto.py
│   └── services.py
├── components/
│   ├── base.py
│   ├── bcrypt.py
│   ├── config.py
│   ├── db.py
│   ├── jwt_tokens.py
│   ├── models.py
│   └── router.py
├── exceptions/
│   ├── exception_handlers.py
│   └── exceptions.py
├── roles/
│   ├── controller.py
│   ├── dto.py
│   ├── role.py
│   └── services.py
├── tests/
│   └── test_main.py
└── users/
    ├── controller.py
    ├── dto.py
    ├── services.py
    └── user.py
```

Generated files, virtual environments, caches, and the local `.env` file are
excluded from this tree.

## Alembic Commands

Run these commands from the `backend/` directory. Set `DATABASE_URL` in
`backend/.env` before running database commands.

```bash
uv sync --dev
```

Install the backend and development dependencies.

```bash
uv run alembic current
```

Show the database's current migration revision.

```bash
uv run alembic history
```

List available migrations and their order.

```bash
uv run alembic heads
```

Show the latest migration head or heads.

```bash
uv run alembic revision --autogenerate -m "describe the schema change"
```

Generate a migration by comparing SQLAlchemy models with the database.
Review the generated migration before applying it.

```bash
uv run alembic revision -m "describe the schema change"
```

Create an empty migration for manually written upgrade and downgrade steps.

```bash
uv run alembic upgrade head
```

Apply all migrations up to the latest revision.

```bash
uv run alembic upgrade +1
```

Apply the next migration.

```bash
uv run alembic downgrade -1
```

Revert the most recently applied migration.

```bash
uv run alembic downgrade <revision>
```

Move the database to the specified revision.

```bash
uv run alembic downgrade base
```

Revert all migrations.

```bash
uv run alembic check
```

Check whether model changes would produce a new autogenerated migration.