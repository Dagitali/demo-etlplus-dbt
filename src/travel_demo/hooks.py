"""
Install local hooks with the repository tool environment on PATH.
"""

import shlex
import subprocess
import sys
from pathlib import Path


def main() -> None:
    """
    Install pre-commit and pre-push hooks that work without shell activation.

    Raises
    ------
    subprocess.CalledProcessError
        If Git or pre-commit installation fails.
    OSError
        If generated hook files cannot be read or updated.
    RuntimeError
        If pre-commit produces an unsupported hook format.
    """
    root = Path(__file__).resolve().parents[2]
    subprocess.run(
        [sys.executable, '-m', 'pre_commit', 'install'], cwd=root, check=True
    )
    directory = subprocess.check_output(
        ['git', 'rev-parse', '--git-path', 'hooks'], cwd=root, text=True
    ).strip()
    hooks = Path(directory)
    if not hooks.is_absolute():
        hooks = root / hooks
    for name in ('pre-commit', 'pre-push'):
        path = hooks / name
        content = path.read_text()
        if not content.startswith('#!/usr/bin/env bash\n'):
            raise RuntimeError('Unexpected generated hook format')
        export = 'export PATH=' + shlex.quote(str(root / '.venv/bin')) + ':"$PATH"\n'
        path.write_text(content.replace('\n', '\n' + export, 1))
    print('Installed hooks with locked tool PATH; shell activation is optional')


if __name__ == '__main__':
    main()
