"""Install or verify the immutable shared dbt source bundle."""

import argparse
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def package_files(root: Path) -> dict[str, bytes]:
    """Read the reviewed bundle and reject unsafe members.

    Parameters
    ----------
    root : Path
        Consumer checkout containing the package pin and archive.

    Returns
    -------
    dict[str, bytes]
        Safe relative file names mapped to verified source bytes.

    Raises
    ------
    ValueError
        If the pin, digest or archive member violates the package contract.
    OSError
        If package metadata or source bytes cannot be read.
    """
    pin = json.loads((root / 'config/dbt-package.json').read_text())
    if pin[
        'repository'
    ] != 'https://github.com/Dagitali/demo-travel-dbt' or not re.fullmatch(
        r'[0-9a-f]{40}', pin['revision']
    ):
        raise ValueError('Shared dbt source must have a reviewed immutable pin')
    content = (root / 'dbt/travel-analytics.tar.gz').read_bytes()
    if hashlib.sha256(content).hexdigest() != pin['sha256']:
        raise ValueError('Shared dbt source digest mismatch')
    files = {}
    with tarfile.open(fileobj=io.BytesIO(content), mode='r:gz') as archive:
        if archive.pax_headers.get('comment') != pin['revision']:
            raise ValueError('Archive Git revision differs from its source pin')
        for member in archive.getmembers():
            path = Path(member.name)
            if (
                not path.parts
                or path.is_absolute()
                or '..' in path.parts
                or path.parts[0] != 'travel_analytics'
            ):
                raise ValueError('Unsafe shared dbt archive path')
            if member.isdir():
                continue
            if not member.isfile() or member.size > 1024 * 1024:
                raise ValueError(
                    'Shared dbt archive must contain bounded regular files'
                )
            name = str(Path(*path.parts[1:]))
            if name not in ('dbt_project.yml', 'LICENSE') and not name.startswith(
                ('models/', 'tests/')
            ):
                raise ValueError('Unexpected shared package source path')
            if name in files:
                raise ValueError('Duplicate shared dbt archive member')
            stream = archive.extractfile(member)
            if stream is None:
                raise ValueError('Unreadable shared dbt archive member')
            files[name] = stream.read()
    if 'dbt_project.yml' not in files or 'LICENSE' not in files:
        raise ValueError('Missing shared dbt project')
    return files


def main() -> None:
    """Install explicitly, or verify installed source without modification.

    Raises
    ------
    ValueError
        If source provenance or installed bytes differ.
    OSError, subprocess.CalledProcessError
        If installation or explicit dbt dependency resolution fails.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    files = package_files(ROOT)
    destination = ROOT / 'dbt/vendor/travel_analytics'
    if not args.check:
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.is_symlink():
            raise ValueError('Refusing a symlink package destination')
        with tempfile.TemporaryDirectory(dir=destination.parent) as temporary:
            staged = Path(temporary) / 'travel_analytics'
            for name, content in files.items():
                target = staged / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)
            if destination.exists():
                shutil.rmtree(destination)
            staged.rename(destination)
        subprocess.run(
            [
                str(Path(sys.executable).with_name('dbt')),
                'deps',
                '--project-dir',
                str(ROOT / 'dbt'),
            ],
            check=True,
        )
    actual = {
        str(p.relative_to(destination)): p.read_bytes()
        for p in destination.rglob('*')
        if p.is_file()
    }
    if actual != files:
        raise ValueError('Installed shared dbt package differs; run make dbt-deps')
    print('PASS: shared dbt package matches its pinned source bundle')


if __name__ == '__main__':
    main()
