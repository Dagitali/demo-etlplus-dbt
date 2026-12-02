# Public-Readiness Candidate — 2026-12-02

## Completed Validation

- Full local quality and real fixture smoke passed: 35 pytest tests, strict
  core typing, full Ruff E/B/F/I/UP/W selection, format and Popo checks.
- NumPy documentation checks now include framework wrappers and scripts.
- A new temporary clone installed a fresh environment with Git credential helpers
  disabled. The pinned public Popo reference was verified anonymously.
- The clone passed its offline gate and an ordinary commit through installed hooks,
  with no activated environment. Dependency caches were allowed.
- Shared SQL/fixture contracts were compared with both sibling candidates.
- Gitleaks 8.30.1 scanned all reachable Git history and a clean archive of the
  committed tracked files: zero findings in each scan. Its release archive matched
  the published checksum. Reports were redacted and remained local; nothing was
  uploaded. This is secret-pattern evidence, not proof of absence of all private
  information or a comprehensive vulnerability assessment.

## Review and Release Routing

Review the feature PR into develop first. The draft release/public-readiness-0.1.0 PR snapshots this candidate for main.
It depends on approval of the feature PR before integration. No PR was merged, package published or visibility changed.

## Hosted Blockers

GitHub rejected protection for both main and develop with HTTP 403, requiring
an eligible plan or public visibility. Proposed settings are in
`config/branch-protection.json`; they were not applied. The proposal requires PRs,
strict CI and resolved conversations, with no force pushes/deletion. There is only
one administrator, so the proposal does not require an independent approving
review. Designate another reviewer before increasing that threshold.

Private vulnerability reporting returned HTTP 404 for each private repository.
GitHub documents it as a public-repository feature. Enable and verify it at
publication. A monitored private reporting address/URL remains to be supplied;
SECURITY.md names the known administrator without presenting a profile as an inbox.

The repositories remain private. Local success does not establish hosted success;
see the PR checks for both local-pipeline and bootstrap before integration.
