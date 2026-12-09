# Publication and CI Policy

The required local gate is `uv run make check-pre-push`: lint, format checks,
strict ingestion/parity typing, Popo policies, contract hashes, offline tests and
an actual fixture pipeline run. CI uses these same components. No live API,
production secrets, publishing tokens, release tags or deployment is required.

CI verifies each clone against its committed shared-contract.json. Independently
editable manifests do not prove cross-repository synchronization by themselves.
When reviewing shared changes, compare sibling clones explicitly:

```sh
uv run python -m travel_demo.parity --reference ../demo-airflow-dbt --reference ../demo-dagster-dbt --reference ../demo-etlplus-dbt
```

This verifies every clone's shared SQL, fixture and Make include bytes and manifest. An intentional SQL/fixture
change must update all three implementations and manifests in reviewed PRs. Never
regenerate hashes merely to suppress unexplained drift. The unit tests prove local
drift and separately updated reference manifests fail the cross-clone comparison.

## Maintainer Review Before Public Visibility

- Review the MIT license and public documentation.
- Merge stacked PRs in pass order; retarget dependent PRs to develop after each merge.
- Configure required `local-pipeline` CI checks and review rules on develop/main.
- Enable private vulnerability reporting if available and verify organization contact.
- Review repository content and history for unintended private material.
- Confirm all final hosted smoke/quality runs pass.
- Change visibility only after explicit approval; none of these PRs changes it.

Dependency update configuration covers uv.lock, Actions and pre-commit. Immutable
Popo Git revisions require reviewed updates. Dependabot configuration does not prove
that repository-level security alerts or review rules are enabled. This demo stays
a source-checkout application; package distribution and automated CD are not added.

## Hosted Settings Blocked While Private

On 2026-12-02, GitHub rejected branch-protection requests for these private
repositories with HTTP 403 and an upgrade-or-public-visibility requirement.
No settings were weakened and no visibility changes were made. The intended
policy for main/develop is pull requests, strict required local-pipeline and
bootstrap checks, resolved conversations, no force pushes and no deletion.
There is currently one administrator. A second reviewer must be designated
before enforcing an independent approving-review requirement.

GitHub private vulnerability reporting is available for public repositories.
Enable and verify it at publication; the private endpoint currently returns 404.
No monitored organization reporting email is listed. SECURITY.md records this
unresolved contact requirement explicitly. Publication remains blocked until
maintainers choose a supported protection plan/visibility and reporting route.

## Source and Installation Boundaries

`uv run python scripts/check_bootstrap.py` disables Git credential helpers,
verifies the immutable public Popo reference anonymously, clones the local
committed tree to a new temporary directory, installs a fresh virtual environment,
runs the offline quality gate, installs hooks and makes an ordinary Git commit
with no activated environment. Dependency caches may be reused; this is not a
claim that every dependency was downloaded without caches. The source repo stays
private, so anonymous cloning of the demos themselves is deferred until publication.
