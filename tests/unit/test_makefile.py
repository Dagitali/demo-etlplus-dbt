"""Verify Make composition, safe check boundaries and contributor commands."""

import re
import subprocess
import sys

from travel_demo.pipeline import ROOT


def make(*arguments):
    return subprocess.run(
        ['make', *arguments], cwd=ROOT, text=True, capture_output=True, check=False
    )


def test_each_target_has_adjacent_phony_declaration():
    files = [ROOT / 'Makefile', *sorted((ROOT / '.make').glob('*.mk'))]
    targets = []
    for path in files:
        lines = path.read_text().splitlines()
        for index, line in enumerate(lines):
            match = re.match(r'^([A-Za-z0-9_-]+):', line)
            if match:
                name = match.group(1)
                assert index and lines[index - 1] == f'.PHONY: {name}', path
                targets.append(name)
    assert len(targets) == len(set(targets)), 'Duplicate target definitions'


def test_make_help_discovers_root_and_included_targets():
    result = make('help')
    assert result.returncode == 0, result.stderr
    for target in (
        'check',
        'lint-python',
        'docs-markdown',
        'self-check',
        'show-venv',
        'install',
        'smoke',
        'backfill',
    ):
        assert re.search(rf'^  {target}\s+', result.stdout, re.MULTILINE)


def test_default_gate_does_not_install_or_rewrite():
    result = make('-n')
    assert result.returncode == 0, result.stderr
    for forbidden in (
        'sync --frozen',
        'pip install',
        'ruff check --fix',
        'pre_commit install',
    ):
        assert forbidden not in result.stdout
    assert '-m pytest' in result.stdout
    assert '-m mypy' in result.stdout
    assert 'ruff format --check' in result.stdout


def test_date_overrides_reach_project_workflows():
    demo = make('-n', 'demo', 'DEMO_DATE=2026-11-28')
    assert demo.returncode == 0
    assert 'run --date "2026-11-28" --fixture' in demo.stdout
    backfill = make(
        '-n', 'backfill', 'BACKFILL_START=2026-11-29', 'BACKFILL_END=2026-11-29'
    )
    assert backfill.returncode == 0
    assert '--date "2026-11-29" --end "2026-11-29" --fixture' in backfill.stdout


def test_explicit_setup_reuses_the_frozen_lockfile():
    result = make('-n', 'install')
    assert result.returncode == 0, result.stderr
    assert 'sync --frozen' in result.stdout
    assert '-m travel_demo.hooks' not in result.stdout


def test_unusable_environment_is_not_replaced(tmp_path):
    directory = tmp_path / 'existing'
    directory.mkdir()
    marker = directory / 'keep.txt'
    marker.write_text('user-owned data')
    result = make('venv', f'VENV_DIR={directory}', f'PY={sys.executable}')
    assert result.returncode != 0
    assert marker.read_text() == 'user-owned data'
    assert not (directory / 'pyvenv.cfg').exists()


def test_configured_gate_propagates_tool_failure(tmp_path):
    tool = tmp_path / 'failing-tool'
    tool.write_text('#!/bin/sh\nexit 7\n')
    tool.chmod(0o755)
    result = make('check', 'CHECK_TARGETS=lint', f'RUFF={tool}')
    assert result.returncode != 0
    assert str(tool) in result.stdout
