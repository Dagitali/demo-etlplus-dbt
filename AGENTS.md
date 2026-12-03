# Agent Instructions

Preserve unrelated changes and inspect Git status before editing. Use feature
branches and reviewed pull requests targeting develop; stacked PRs may target
an earlier feature branch. Never merge, publish packages, change visibility or
change repository rules without explicit authorization.

Treat pyproject.toml as canonical. Keep the source layout, offline fixtures and
source-checkout execution contract. Follow CONTRIBUTING.md for Python/docstrings.
Run relevant checks and report exact results and limitations. Keep tests free of
live service requirements. Do not weaken policies to conceal failures. Keep shared
SQL, fixtures and data contracts comparable across the three demos.

Use Title Case for Markdown headings at every level, preserving product names
and code identifiers. Follow the convention documented in CONTRIBUTING.md.

Mirror Popo's root-variable/include/project-target Make layout. Keep reusable
rules under `.make` and put `.PHONY` immediately above each phony target.
Keep checks read-only and setup explicit; validate provenance on copied updates.
