.PHONY: install test lint demo live backfill
install:
	uv sync --frozen
lint:
	uv run ruff check .
test:
	uv run pytest
demo:
	uv run travel-demo run --date 2026-11-29 --fixture
live:
	uv run travel-demo run
backfill:
	uv run travel-demo backfill --date 2026-11-28 --end 2026-11-29 --fixture

.PHONY: smoke
smoke:
	uv run python scripts/smoke_pipeline.py

.PHONY: check check-pre-commit check-pre-push format format-check typecheck guardrails
check: lint format-check typecheck guardrails docs-check parity test
check-pre-commit: lint format-check guardrails docs-check
check-pre-push: check smoke
format:
	uv run ruff check --fix .
	uv run ruff format .
format-check:
	uv run ruff format --check .
typecheck:
	uv run mypy
guardrails:
	popo check-all --profile guardrails

.PHONY: parity
parity:
	uv run python -m travel_demo.parity

.PHONY: hooks docs-check test-unit test-integration
hooks:
	uv run python -m travel_demo.hooks
docs-check:
	uv run python -m travel_demo.markdown
test-unit:
	uv run pytest tests/unit
test-integration:
	uv run pytest tests/integration
