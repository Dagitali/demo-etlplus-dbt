"""Verify the Git package and installed SQL without network or writes."""

import argparse
import hashlib
import json
import re
from pathlib import Path, PurePosixPath

import yaml

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = 'https://github.com/Dagitali/demo-dbt-travel.git'


def verify(root: Path, *, metadata_only: bool = False) -> None:
    """Validate dependency metadata and optionally installed package bytes.

    Parameters
    ----------
    root : Path
        Consumer checkout containing the reviewed source hashes and dbt lock.
    metadata_only : bool, optional
        Validate acquisition inputs before explicit dependency installation.

    Raises
    ------
    ValueError
        If the repository, revision, lock, file paths or installed bytes drift.
    OSError
        If required metadata or installed source cannot be read.
    """
    pin = json.loads((root / 'config/dbt-package.json').read_text())
    if pin['repository'] != REPOSITORY or not re.fullmatch(
        r'[0-9a-f]{40}', pin['revision']
    ):
        raise ValueError('Shared dbt source requires an approved immutable Git pin')
    package = {'git': REPOSITORY, 'revision': pin['revision']}
    declaration = yaml.safe_load((root / 'dbt/packages.yml').read_text())
    lock_path = root / 'dbt/package-lock.yml'
    lock = yaml.safe_load(lock_path.read_text())
    if declaration != {'packages': [package]}:
        raise ValueError('dbt declaration differs from the reviewed Git pin')
    if lock['packages'] != [{**package, 'name': 'travel_analytics'}]:
        raise ValueError('dbt lock differs from the reviewed Git pin')
    if hashlib.sha256(lock_path.read_bytes()).hexdigest() != pin['lock_sha256']:
        raise ValueError('dbt lock bytes differ from the reviewed lock')
    files = pin['files']
    if not {'LICENSE', 'dbt_project.yml', 'models/schema.yml'} <= files.keys():
        raise ValueError('Missing required shared dbt source hashes')
    for name, digest in files.items():
        path = PurePosixPath(name)
        if (
            path.is_absolute()
            or '..' in path.parts
            or str(path) != name
            or '\\' in name
            or (
                name not in ('LICENSE', 'dbt_project.yml')
                and path.parts[0] not in ('models', 'tests')
            )
            or not re.fullmatch(r'[0-9a-f]{64}', digest)
        ):
            raise ValueError('Unsafe shared dbt source hash entry')
    if metadata_only:
        return
    destination = root / 'dbt/dbt_packages/travel_analytics'
    if (
        destination.parent.is_symlink()
        or destination.is_symlink()
        or not destination.is_dir()
    ):
        raise ValueError('Missing or linked shared package; run make dbt-deps')
    actual = {}
    for name in (
        'LICENSE',
        'dbt_project.yml',
        'models',
        'tests',
        'macros',
        'analyses',
        'seeds',
        'snapshots',
        'packages.yml',
        'dependencies.yml',
        '.dbtignore',
    ):
        path = destination / name
        paths = [path, *path.rglob('*')] if path.is_dir() else [path]
        for candidate in paths:
            if candidate.is_symlink():
                raise ValueError('Shared dbt source must not contain symlinks')
            if candidate.is_file():
                relative = candidate.relative_to(destination).as_posix()
                actual[relative] = hashlib.sha256(candidate.read_bytes()).hexdigest()
    if actual != files:
        raise ValueError('Installed shared dbt source differs; run make dbt-deps')
    project = yaml.safe_load((destination / 'dbt_project.yml').read_text())
    if project['name'] != 'travel_analytics' or project['version'] != pin['version']:
        raise ValueError('Shared dbt project identity differs from its release pin')


def main() -> None:
    """Check reviewed metadata and installed source without modifying files.

    Raises
    ------
    ValueError, OSError
        If verification detects drift or cannot read a required file.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--metadata-only', action='store_true')
    args = parser.parse_args()
    verify(ROOT, metadata_only=args.metadata_only)
    print('PASS: shared dbt Git pin, lock and reviewed source hashes match')


if __name__ == '__main__':
    main()
