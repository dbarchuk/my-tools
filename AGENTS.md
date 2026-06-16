# Project: my-tools

## Stack
- Python 3.13+, FastAPI, SQLAlchemy 2.x (async), Alembic, SQLite (dev)
- Ruff for linting and formatting

## Project structure
```
backend/
  apps/users/       -- User model, future auth/routes
  config.py         -- Pydantic Settings (env prefix: MY_PREFIX_)
  database/
    base.py         -- DeclarativeBase, CreatedAtUpdatedAtMixin, SoftDeletableMixin
    manager.py      -- DatabaseManager (async engine, session factory)
    __init__.py     -- Global `db` instance
  logger.py         -- Colored console logger
  middlewares/
    logging.py      -- Request/response logging middleware (red for 5xx)
  dependencies/     -- FastAPI deps (get_db, lifespan)
  main.py           -- FastAPI app factory
```

## Commands

### Run server
```bash
make dev
```

### Lint / format
```bash
make lint
make lint-fix
make format
```

### Migrations
```bash
# Create an auto-numbered migration (e.g. 0002_my_change.py)
make migrate "description of change"

# Apply:
make upgrade

# Check if models match DB:
make check
```

### Other
```bash
make env-example   # generate .env.example from .env
```

## Models & conventions
- All models inherit `Base` from `backend.database.base`
- Use `CreatedAtUpdatedAtMixin` and `SoftDeletableMixin` for timestamp / soft-delete columns
- Primary keys are ULID (`String(26)`, generated via `ulid-py`)
- All timestamp columns use `DateTime(timezone=True)` with UTC
- User model: email is unique, password stores Argon2id hash
- FK columns use `{relation}_id` naming (e.g. `created_by_id`) with the relationship named without suffix (e.g. `created_by`)

## Environment
- `.env` sets `DEBUG=True`
- Database defaults to `backend/database.sqlite` via aiosqlite
- Set `MY_PREFIX_DATABASE_URL` for PostgreSQL (requires asyncpg)

## Naming
- Migration files: `{0001..N}_{snake_case_description}.py`
- Classes: PascalCase, functions/variables: snake_case
- API routes: prefixed with version (e.g. `/v1/users`)
