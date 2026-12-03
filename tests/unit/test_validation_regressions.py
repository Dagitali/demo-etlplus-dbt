"""Regressions for validation immutability, ordering and Markdown semantics."""

import os
import shlex
import shutil
import subprocess
import sys

import pytest
import yaml

from travel_demo import hooks
from travel_demo.markdown import heading_errors
from travel_demo.pipeline import ROOT


@pytest.mark.parametrize(
    ('text', 'expected'),
    [
        ('## [Quick Start](getting-started.md)\n', []),
        ('## [quick start](GETTING-STARTED.md)\n', [1]),
        ('## [Quick Start][guide]\n\n[guide]: getting-started.md\n', []),
        ('Quick [Start](getting-started.md)\n====\n', []),
        ('## Read**iness** Checks\n', []),
        ('## Data and `dbt`\n', []),
        ('---\n# lowercase heading\n', [2]),
        ('---\ntitle: lower metadata\n---\n# Valid Heading\n', []),
        ('```\n```python\n# a comment inside the fence\n```\n', []),
        ('> ## [Quick Start](lower-target.md)\n', []),
    ],
)
def test_commonmark_heading_text(text, expected):
    assert heading_errors(text) == expected


@pytest.mark.parametrize('fail', [False, True])
def test_parallel_gate_finishes_checks_before_smoke(tmp_path, fail):
    events = tmp_path / 'events'
    lint = tmp_path / 'slow-lint'
    python = tmp_path / 'fake-python'
    lint.write_text(
        f'#!/bin/sh\necho start >> "{events}"\nsleep 0.1\n'
        f'echo end >> "{events}"\nexit {7 if fail else 0}\n'
    )
    python.write_text(f'#!/bin/sh\necho smoke >> "{events}"\n')
    for command in (lint, python):
        command.chmod(0o755)
    result = subprocess.run(
        [
            'make',
            '-j2',
            'check-pre-push',
            'CHECK_TARGETS=lint',
            f'RUFF={lint}',
            f'PYTHON={python}',
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    lines = events.read_text().splitlines()
    if fail:
        assert result.returncode != 0
        assert 'smoke' not in lines
    else:
        assert result.returncode == 0, result.stderr
        assert lines.index('smoke') > max(i for i, x in enumerate(lines) if x == 'end')


def test_stale_lock_is_rejected_without_rewriting(tmp_path):
    uv = shutil.which('uv')
    assert uv is not None
    project = tmp_path / 'pyproject.toml'
    project.write_text(
        '[project]\nname="lock-probe"\nversion="0.1.0"\n'
        'requires-python=">=3.13,<3.14"\ndependencies=[]\n'
    )
    base = [uv, '--directory', str(tmp_path)]
    subprocess.run(
        [*base, 'lock', '--offline', '--python', sys.executable],
        check=True,
        capture_output=True,
        text=True,
    )
    before = (tmp_path / 'uv.lock').read_bytes()
    project.write_text(project.read_text().replace('0.1.0', '0.2.0'))
    result = subprocess.run(
        [
            *base,
            'sync',
            '--locked',
            '--offline',
            '--dry-run',
            '--python',
            sys.executable,
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert 'lockfile' in result.stderr.lower()
    assert (tmp_path / 'uv.lock').read_bytes() == before
    assert not (tmp_path / '.venv').exists()
    gate = subprocess.run(
        [
            'make',
            'lock-check',
            'UV=' + shlex.quote(uv) + ' --directory ' + shlex.quote(str(tmp_path)),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert gate.returncode != 0
    assert (tmp_path / 'uv.lock').read_bytes() == before


def test_project_validation_commands_do_not_sync():
    ci = yaml.safe_load((ROOT / '.github/workflows/ci.yml').read_text())
    for job in ci['jobs'].values():
        for step in job['steps']:
            command = step.get('run', '')
            assert 'sync --frozen' not in command
            if command.startswith('uv run'):
                assert '--no-project' in command or '--no-sync' in command
    config = yaml.safe_load((ROOT / '.pre-commit-config.yaml').read_text())
    for repo in config['repos']:
        if repo['repo'] == 'local':
            for hook in repo['hooks']:
                assert 'uv run' not in hook['entry']
                assert not ('lint' in hook['entry'] and 'format-check' in hook['entry'])


def test_hooks_use_installing_environment(tmp_path, monkeypatch):
    root = tmp_path / 'project'
    directory = root / '.git/hooks'
    directory.mkdir(parents=True)
    for name in ('pre-commit', 'pre-push'):
        (directory / name).write_text(
            '#!/usr/bin/env bash\nprintf "%s\\n" "$VIRTUAL_ENV" "${PATH%%:*}"\n'
        )
    selected = tmp_path / 'alternate environment'
    monkeypatch.setattr(hooks, '__file__', str(root / 'src/travel_demo/hooks.py'))
    monkeypatch.setattr(sys, 'prefix', str(selected))
    monkeypatch.setattr(sys, 'executable', str(selected / 'bin/python'))
    execute = subprocess.run
    monkeypatch.setattr(hooks.subprocess, 'run', lambda *a, **k: None)
    monkeypatch.setattr(
        hooks.subprocess, 'check_output', lambda *a, **k: str(directory)
    )
    hooks.main()
    for name in ('pre-commit', 'pre-push'):
        result = execute(
            ['bash', str(directory / name)],
            env={'PATH': os.defpath},
            capture_output=True,
            text=True,
            check=True,
        )
        assert result.stdout.splitlines() == [str(selected), str(selected / 'bin')]


@pytest.mark.parametrize('anchor', ['quick-start', 'missing'])
def test_installed_popo_checks_linked_heading_anchors(tmp_path, anchor):
    target = tmp_path / 'getting-started.md'
    target.write_text('# Getting Started\n')
    readme = tmp_path / 'README.md'
    readme.write_text(f'[Jump](#{anchor})\n\n## [Quick Start](getting-started.md)\n')
    before = readme.read_bytes()
    result = subprocess.run(
        [sys.executable, '-m', 'popo', 'check-docs', '--root', str(tmp_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == (0 if anchor == 'quick-start' else 1), result.stdout
    assert readme.read_bytes() == before
