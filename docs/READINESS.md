# Public-Readiness Workflow

## Current Validation Contract

Use `make install` for explicit environment setup. It validates uv.lock against
project metadata with `uv sync --locked`; stale locks fail instead of being
silently updated. Change dependencies with an explicit `uv lock` and review its
diff. Ordinary Make checks and installed hooks do not sync environments.

`make check-pre-push` completes `check` successfully before starting the real
fixture smoke pipeline, including when invoked with parallel Make. Failed checks
prevent smoke execution. CI runs the same quality components with an explicit
policy step; bootstrap separately tests all-file hooks and ordinary commits.

The Markdown checker parses CommonMark heading tokens, so link destinations,
reference definitions and code blocks are not mistaken for heading words. Visible
lowercase heading text still fails. Bounded key-value YAML metadata is excluded
while preserving source line numbers.

## Review and Publication

Create a verb-oriented feature branch and a PR targeting develop. Broad readiness
changes remain feature work. Integrate approved develop changes into main through
a separately reviewed release process. No document authorizes automatic merging,
visibility changes, repository-rule changes, tags or package publishing.

See [publication policy](PUBLICATION.md) for the maintainer checklist and
[dated verification](VERIFICATION.md) for execution evidence. Historical branch
names and test counts describe their dated snapshots, not current routing.

## Hosted Settings to Confirm

The 2026-12-02 audit recorded HTTP 403 for private branch protection and HTTP 404
for private vulnerability reporting. These historical results are not a live
settings guarantee. Before publication, confirm plan support, required checks,
review rules, reporting availability and a monitored private reporting contact.
No such settings are changed by this validation-only feature pass.

## Upstream Review Dependency

The candidate pins Popo commit `e01ff006d82da5a408bafa58da4e0c69b19df7ad`,
which fixes visible-label heading anchors in [Popo PR #16](https://github.com/Dagitali/popo/pull/16).
It is an unreleased review commit, not a new published Popo version. The demos'
Title Case parser fix lives in their own shared module. Approve the upstream fix
before integrating this dependent candidate, or repin to a subsequently approved
immutable release. Do not replace a commit pin with a mutable branch reference.
