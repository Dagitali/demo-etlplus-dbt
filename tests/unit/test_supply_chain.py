"""Reject dependency origin and artifact tampering before advisory lookup."""

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / 'scripts/check_supply_chain.py'
SPEC = importlib.util.spec_from_file_location('supply_chain', SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
REVISION = 'a' * 40


@pytest.fixture
def lock():
    return {
        'package': [
            {'name': 'demo', 'source': {'editable': '.'}},
            {
                'name': 'popo',
                'source': {'git': f'{MODULE.POPO}?rev={REVISION}#{REVISION}'},
            },
            {
                'name': 'example',
                'version': '1.0.0',
                'source': {'registry': 'https://pypi.org/simple'},
                'wheels': [
                    {
                        'url': 'https://files.pythonhosted.org/example.whl',
                        'hash': 'sha256:' + 'b' * 64,
                    }
                ],
            },
        ]
    }


def test_approved_sources_keep_registry_pins(lock):
    assert MODULE.inspect_lock(lock, 'demo', REVISION) == ['example==1.0.0']


@pytest.mark.parametrize('revision', ['main', 'v0.24.6', 'a' * 39])
def test_mutable_or_incomplete_revision_fails(lock, revision):
    with pytest.raises(ValueError, match='immutable'):
        MODULE.inspect_lock(lock, 'demo', revision)


@pytest.mark.parametrize(
    'source',
    [
        {'registry': 'http://pypi.org/simple'},
        {'registry': 'https://unreviewed.example/simple'},
        {'editable': '/tmp/another-project'},
        {'git': 'https://github.com/another/project.git@main'},
    ],
)
def test_unapproved_origins_fail(lock, source):
    lock['package'][2]['source'] = source
    with pytest.raises(ValueError, match='origin'):
        MODULE.inspect_lock(lock, 'demo', REVISION)


@pytest.mark.parametrize(
    'artifact',
    [
        {'url': 'http://files.pythonhosted.org/x', 'hash': 'sha256:' + 'b' * 64},
        {'url': 'https://unreviewed.example/x', 'hash': 'sha256:' + 'b' * 64},
        {'url': 'https://files.pythonhosted.org/x', 'hash': 'sha256:abc'},
    ],
)
def test_artifact_tampering_fails(lock, artifact):
    lock['package'][2]['wheels'] = [artifact]
    with pytest.raises(ValueError, match='artifact|SHA-256'):
        MODULE.inspect_lock(lock, 'demo', REVISION)


def test_missing_artifacts_or_popo_fail(lock):
    lock['package'][2]['wheels'] = []
    with pytest.raises(ValueError, match='Missing hashed'):
        MODULE.inspect_lock(lock, 'demo', REVISION)
    lock['package'] = lock['package'][:1]
    with pytest.raises(ValueError, match='missing'):
        MODULE.inspect_lock(lock, 'demo', REVISION)


@pytest.mark.parametrize('tamper', [False, True])
def test_setup_checks_sources_before_installing(tmp_path, tamper):
    root = SCRIPT.parents[1]
    shutil.copytree(root / '.make', tmp_path / '.make')
    (tmp_path / 'scripts').mkdir()
    shutil.copy(SCRIPT, tmp_path / 'scripts/check_supply_chain.py')
    for filename in ('Makefile', 'pyproject.toml', 'uv.lock'):
        shutil.copy(root / filename, tmp_path / filename)
    if tamper:
        path = tmp_path / 'uv.lock'
        path.write_text(
            path.read_text().replace(
                'https://pypi.org/simple', 'https://unreviewed.example/simple'
            )
        )
    marker = tmp_path / 'installed'
    installer = tmp_path / 'fake-uv'
    installer.write_text(f'#!/bin/sh\ntouch "{marker}"\n')
    installer.chmod(0o755)
    result = subprocess.run(
        [
            'make',
            '--no-print-directory',
            '-o',
            'venv',
            'dev',
            f'VENV_DIR={sys.prefix}',
            f'UV={installer}',
            'DEV_CHECK_COMMAND=true',
            'DBT_INSTALL_COMMAND=true',
        ],
        cwd=tmp_path,
        text=True,
        capture_output=True,
        check=False,
    )
    assert (result.returncode != 0) == tamper, result.stdout + result.stderr
    assert marker.exists() != tamper
