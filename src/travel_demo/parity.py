"""Verify shared contracts offline, with optional sibling comparison."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def verify(root: Path, reference: Path | None = None) -> list[str]:
    """Detect changed, missing or unsafe shared contract files.

    Parameters
    ----------
    root : Path
        Repository whose files and committed manifest are checked.
    reference : Path or None, optional
        Additional checkout to compare against the same expected contract.

    Returns
    -------
    list of str
        Drift diagnostics; an empty list means all selected bytes match.

    Raises
    ------
    ValueError
        If a manifest version is unsupported.
    OSError
        If the manifest cannot be read.
    """
    root = root.resolve()
    manifest = json.loads((root / 'config/shared-contract.json').read_text())
    if manifest['version'] != 1:
        raise ValueError('Unsupported contract version')
    files: dict[str, str] = manifest['files']
    failures = []
    for checkout in (root,) if reference is None else (root, reference.resolve()):
        for relative, expected in files.items():
            path = (checkout / relative).resolve()
            if not path.is_relative_to(checkout) or not path.is_file():
                failures.append(f'{checkout.name}: missing or unsafe {relative}')
            elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                failures.append(f'{checkout.name}: changed {relative}')
        other = checkout / 'config/shared-contract.json'
        if reference is not None and (
            not other.is_file() or json.loads(other.read_text()) != manifest
        ):
            failures.append(f'{checkout.name}: manifest differs')
    return failures


def main() -> None:
    """Check this checkout and optional references, exiting nonzero on drift.

    Raises
    ------
    SystemExit
        If a contract check fails or arguments are invalid.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, action='append', default=[])
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    failures = verify(root)
    for reference in args.reference:
        failures.extend(verify(root, reference))
    if failures:
        parser.exit(1, '\n'.join(failures) + '\n')
    print('PASS: shared SQL, fixture and Make include contracts match')


if __name__ == '__main__':
    main()
