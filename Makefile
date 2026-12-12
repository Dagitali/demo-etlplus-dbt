# Makefile
# demo-etlplus-dbt
#
# Copyright © 2026 Dagitali LLC. All rights reserved.
#
# Stable contributor and CI entry points, following Popo's Make architecture.
#
# Responsibilities
# - Select project variables and compose reusable .make modules.
# - Keep demo workflows, partition dates and orchestration explicit.
#
# Maintainer Notes
# - Ordinary checks never install tools or rewrite source.
# - Environment setup and optional hook installation remain explicit.
# - Preserve the literal guardrails recipe for Popo's local/CI parity check.
# - No target publishes, deploys, changes visibility or deletes build output.
#
# Common Flows
# $ make help
# $ make install
# $ make check
# $ make check-pre-push
# $ make demo

# SECTION: VARIABLES

### Make ###

DEFAULT_TARGET ?= check
CHECK_MAKE_FLAGS ?= --no-print-directory
CHECK_TARGETS ?= lock-check supply-chain dbt-package-check lint typecheck self-check docs-check parity test
FORMAT_TARGETS ?= format-python
FORMAT_CHECK_TARGETS ?= format-python-check
LINT_TARGETS ?= lint-python
FIX_TARGETS ?= fix-python
HELP_TARGET_WIDTH ?= 22

### Project ###

PROJECT_TOOLS_MODULE ?= popo
SELF_CHECK_COMMAND ?= $(PROJECT_TOOLS_COMMAND) check-all --profile guardrails
PRE_COMMIT_CHECK_TARGETS ?= lock-check supply-chain dbt-package-check lint self-check docs-check
REPLAY_MANIFEST ?=
DEMO_DATE ?= 2026-11-29
BACKFILL_START ?= 2026-11-28
BACKFILL_END ?= 2026-11-29

### Python ###

UV ?= uv
PYTHON_VERSION ?= 3.13
MINIMUM_PYTHON_VERSION ?= 3.13
MAXIMUM_PYTHON_VERSION ?= 3.14
# Prefer the existing environment; otherwise uv can provision Python explicitly
# during setup. Merely parsing this variable does not run uv or create files.
PY ?= $(if $(wildcard $(VENV_PYTHON)),"$(VENV_PYTHON)",$(UV) run --no-project --python $(PYTHON_VERSION) python)
MYPY ?= $(PYTHON) -m mypy
TEST_ARGS ?=
UNIT_TEST_PATH ?= tests/unit
INTEGRATION_TEST_PATH ?= tests/integration
PYTHON_FORMAT_PATHS ?= .
TRAVEL_DEMO ?= $(PYTHON) -m travel_demo.pipeline

DBT_INSTALL_COMMAND ?= $(PYTHON) scripts/check_dbt_package.py --metadata-only && "$(PYTHON_TOOL_BIN)/dbt" deps --project-dir dbt && $(PYTHON) scripts/check_dbt_package.py

### Installation ###

DEV_INSTALL_COMMAND ?= "$(VENV_PYTHON)" scripts/check_supply_chain.py && UV_PROJECT_ENVIRONMENT="$(VENV_ROOT)" $(UV) sync --locked && $(DBT_INSTALL_COMMAND)
DEV_CHECK_COMMAND ?= $(UV) pip check --python "$(VENV_PYTHON)"
HOOK_INSTALL_COMMAND ?= $(PYTHON) -m travel_demo.hooks

include .make/common.mk .make/python.mk .make/policy.mk

# Native subprocesses such as dagster-dbt must use the selected environment too.
PYTHON_TOOL_BIN ?= $(if $(strip $(VIRTUAL_ENV)),$(dir $(ACTIVE_ENV_PYTHON)),$(abspath $(VENV_BIN)))
export PATH := $(PYTHON_TOOL_BIN):$(PATH)

# !SECTION

# SECTION: PHONY TARGETS

##@ Utilities

.PHONY: install
install: dev ## Install the locked development environment without installing hooks

##@ Quality

.PHONY: lock-check
lock-check: ## Reject stale project locks offline without modifying them
	$(UV) lock --check --offline

.PHONY: check-pre-push
check-pre-push: check ## Run smoke only after the offline quality gate succeeds
	+$(MAKE) $(CHECK_MAKE_FLAGS) smoke

.PHONY: typecheck
typecheck: ## Check strict core types using pyproject.toml
	$(MYPY)

## Run the shared local and CI policy profile
.PHONY: guardrails
guardrails:
	popo check-all --profile guardrails

.PHONY: parity
parity: ## Verify shared SQL and synthetic fixture contracts
	$(PYTHON) -m travel_demo.parity

.PHONY: supply-chain
supply-chain: ## Validate locked dependency origins and artifact hashes offline
	$(PYTHON) scripts/check_supply_chain.py

.PHONY: dbt-deps
dbt-deps: ## Install the verified shared dbt package explicitly
	$(DBT_INSTALL_COMMAND)

.PHONY: dbt-package-check
dbt-package-check: ## Verify installed dbt package bytes without mutation
	$(PYTHON) scripts/check_dbt_package.py

##@ Documentation

.PHONY: docs-check
docs-check: docs-markdown ## Validate Markdown links, anchors and Title Case headings
	$(PYTHON) -m travel_demo.markdown

##@ Testing

.PHONY: test
test: ## Run the default offline unit and integration suite
	$(PYTEST) $(TEST_ARGS)

.PHONY: test-unit
test-unit: ## Run isolated contract, CLI, Markdown and Make tests
	$(PYTEST) $(TEST_ARGS) "$(UNIT_TEST_PATH)"

.PHONY: test-integration
test-integration: ## Run local database, dbt and ingestion integration tests
	$(PYTEST) $(TEST_ARGS) "$(INTEGRATION_TEST_PATH)"

##@ Travel Analytics

.PHONY: demo
demo: ## Build one explicitly synthetic fixture partition
	$(TRAVEL_DEMO) run --date "$(DEMO_DATE)" --fixture

.PHONY: live
live: ## Fetch and build the previous complete UTC day from NWS; requires network
	$(TRAVEL_DEMO) run

.PHONY: backfill
backfill: ## Build the configured inclusive range of synthetic fixture dates
	$(TRAVEL_DEMO) backfill --date "$(BACKFILL_START)" --end "$(BACKFILL_END)" --fixture

.PHONY: smoke
smoke: ## Execute the project's actual fixture pipeline
	$(PYTHON) scripts/smoke_pipeline.py
.PHONY: stage
stage: ## Capture one synthetic partition without warehouse writes
	$(TRAVEL_DEMO) stage --date "$(DEMO_DATE)" --fixture

.PHONY: replay
replay: ## Replay a verified manifest (REPLAY_MANIFEST=/absolute/path)
	@test -n "$(strip $(REPLAY_MANIFEST))" || (echo "REPLAY_MANIFEST is required" >&2; exit 2)
	$(TRAVEL_DEMO) replay --manifest "$(REPLAY_MANIFEST)"
# !SECTION
