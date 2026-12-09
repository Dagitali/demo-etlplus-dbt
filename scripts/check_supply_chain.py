"""Validate dependency origins and export the locked advisory inventory."""

import argparse
import re
import tomllib
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
POPO = 'https://github.com/Dagitali/popo.git'


def inspect_lock(lock: dict, project_name: str, popo_revision: str) -> list[str]:
    """Check artifact hashes and origins before returning registry pins.

    Parameters
    ----------
    lock : dict
        Parsed uv lock, including all dependency groups and platform variants.
    project_name : str
        Only distribution permitted to use the local editable source.
    popo_revision : str
        Reviewed immutable Popo revision declared in project metadata.

    Returns
    -------
    list[str]
        Unique sorted registry requirements for an advisory-only audit.

    Raises
    ------
    ValueError
        If a source is unapproved, an artifact lacks a SHA-256 hash, or the
        reviewed Popo revision is absent or mutable.
    """
    if not re.fullmatch(r'[0-9a-f]{40}', popo_revision):
        raise ValueError('Popo must use an immutable commit')
    requirements = set()
    found_popo = False
    for package in lock['package']:
        name = package['name']
        source = package['source']
        if source == {'editable': '.'} and name == project_name:
            continue
        if name == 'popo' and source == {
            'git': f'{POPO}?rev={popo_revision}#{popo_revision}'
        }:
            found_popo = True
            continue
        if source != {'registry': 'https://pypi.org/simple'}:
            raise ValueError(f'Unapproved dependency origin: {name}')
        artifacts = [*package.get('wheels', [])]
        if 'sdist' in package:
            artifacts.append(package['sdist'])
        if not artifacts:
            raise ValueError(f'Missing hashed artifacts: {name}')
        for artifact in artifacts:
            url = urlparse(artifact.get('url', ''))
            if (
                url.scheme != 'https'
                or url.netloc != 'files.pythonhosted.org'
                or not re.fullmatch(r'sha256:[0-9a-f]{64}', artifact.get('hash', ''))
            ):
                raise ValueError(f'Unapproved artifact or missing SHA-256: {name}')
        requirements.add(f'{name}=={package["version"]}')
    if not found_popo:
        raise ValueError('Reviewed Popo commit is missing from uv.lock')
    return sorted(requirements)


def main() -> None:
    """Check sources, optionally writing the complete advisory inventory.

    Raises
    ------
    ValueError
        If project pins or locked sources violate policy.
    OSError
        If metadata cannot be read or the explicit output cannot be written.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--requirements', type=Path)
    args = parser.parse_args()
    project = tomllib.loads((ROOT / 'pyproject.toml').read_text())
    prefix = f'popo @ git+{POPO}@'
    revisions = [
        dependency.removeprefix(prefix)
        for dependency in project['dependency-groups']['dev']
        if dependency.startswith(prefix)
    ]
    if len(revisions) != 1:
        raise ValueError('Declare exactly one immutable Popo dependency')
    requirements = inspect_lock(
        tomllib.loads((ROOT / 'uv.lock').read_text()),
        project['project']['name'],
        revisions[0],
    )
    if args.requirements:
        args.requirements.write_text('\n'.join(requirements) + '\n')
    print(f'PASS: approved origins and hashes for {len(requirements)} registry pins')


if __name__ == '__main__':
    main()
