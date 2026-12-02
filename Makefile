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
