"""
Validate a fresh source clone and ordinary Git hooks without credentials.
"""

import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    """
    Install a clean checkout, run the offline gate and commit via real hooks.

    Raises
    ------
    RuntimeError
        If tooling, the public Popo revision or lock immutability checks fail.
    subprocess.CalledProcessError
        If cloning, setup, quality checks or a hook-protected commit fails.
    """
    uv = shutil.which('uv')
    if uv is None:
        raise RuntimeError('Install uv before bootstrap verification')
    env = {
        key: value
        for key, value in os.environ.items()
        if key
        not in (
            'VIRTUAL_ENV',
            'UV_PROJECT_ENVIRONMENT',
            'GH_TOKEN',
            'GITHUB_TOKEN',
            'GIT_ASKPASS',
            'SSH_ASKPASS',
        )
    }
    env.update(
        {
            'PATH': str(Path(uv).parent) + os.pathsep + '/usr/bin:/bin',
            'GIT_CONFIG_GLOBAL': os.devnull,
            'GIT_CONFIG_NOSYSTEM': '1',
            'GIT_TERMINAL_PROMPT': '0',
            'GIT_CONFIG_COUNT': '1',
            'GIT_CONFIG_KEY_0': 'credential.helper',
            'GIT_CONFIG_VALUE_0': '',
        }
    )
    pin = subprocess.check_output(
        [
            'git',
            'ls-remote',
            'https://github.com/Dagitali/popo.git',
            'refs/tags/v0.24.1^{}',
        ],
        env=env,
        cwd=tempfile.gettempdir(),
        text=True,
    )
    if '7dd7c4490ae9b1b6011f0cd997843a6a80eeace2' not in pin:
        raise RuntimeError('Anonymous Popo revision verification failed')
    with tempfile.TemporaryDirectory(prefix='travel-bootstrap-') as directory:
        checkout = Path(directory) / 'demo'
        subprocess.run(
            ['git', 'clone', '--no-local', str(ROOT), str(checkout)],
            env=env,
            check=True,
        )
        baseline = {
            name: (checkout / name).read_bytes()
            for name in ('uv.lock', 'pyproject.toml')
        }
        for environment in (checkout / '.venv', Path(directory) / 'alternate-env'):
            options = [f'VENV_DIR={environment}']
            selected_env = {
                **env,
                'VIRTUAL_ENV': str(environment),
                'PATH': str(environment / 'bin') + os.pathsep + env['PATH'],
            }
            for command in (
                ['make', 'install', *options],
                ['make', 'hooks', *options],
                ['make', 'check', *options],
                [
                    str(environment / 'bin/python'),
                    '-m',
                    'pre_commit',
                    'run',
                    '--all-files',
                ],
            ):
                command_env = (
                    env
                    if command[:2] in (['make', 'install'], ['make', 'hooks'])
                    else selected_env
                )
                subprocess.run(command, cwd=checkout, env=command_env, check=True)
            if any(
                (checkout / name).read_bytes() != value
                for name, value in baseline.items()
            ):
                raise RuntimeError('Validation changed project metadata or lockfile')
            with (checkout / 'CHANGELOG.md').open('a') as stream:
                stream.write(
                    '\nBootstrap hook verification: ' + environment.name + '.\n'
                )
            subprocess.run(
                ['git', 'add', 'CHANGELOG.md'], cwd=checkout, env=env, check=True
            )
            subprocess.run(
                [
                    'git',
                    '-c',
                    'user.name=Bootstrap Test',
                    '-c',
                    'user.email=bootstrap@example.invalid',
                    'commit',
                    '-m',
                    'test: verify installed hooks in ' + environment.name,
                ],
                cwd=checkout,
                env=env,
                check=True,
            )
    print('PASS: anonymous Popo, locked validation and both hook environments')


if __name__ == '__main__':
    main()
