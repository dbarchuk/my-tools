.PHONY: dev lint lint-fix format migrate upgrade check env-example admin

dev:
	uv run uvicorn backend.main:app --reload

lint:
	uv run ruff check --fix .


format:
	uv run ruff format .

migrate:
	./make-migration "$(filter-out $@,$(MAKECMDGOALS))"

upgrade:
	uv run alembic upgrade head

check:
	uv run alembic check

env-example:
	uv run python scripts/make_env_example.py

admin:
	uv run python -m scripts.create_admin $(filter-out $@,$(MAKECMDGOALS))

%:
	@:
