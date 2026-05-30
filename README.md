# my-tools

## Setup

```bash
uv sync
uv pip install -e .
cp .env.example .env   # then edit as needed
```

## Commands

```bash
make dev         # Start dev server
make lint        # Check code
make lint-fix    # Auto-fix issues
make format      # Format code
make migrate     # Create migration: make migrate "description"
make upgrade     # Apply migrations
make check       # Verify models match DB
make env-example # Generate .env.example from .env
make admin       # Create admin user: make admin email@example.com password
                 # or: python -m scripts.create_admin --help
```

## Stack

Python 3.13+, FastAPI, SQLAlchemy 2.x (async), Alembic, SQLite (dev)
