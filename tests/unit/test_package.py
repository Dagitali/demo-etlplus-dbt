"""Reject dependency pin drift and altered installed source offline."""

import importlib.util
import json
import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    'package_check', ROOT / 'scripts/check_dbt_package.py'
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.fixture
def package(tmp_path):
    for name in ('config/dbt-package.json', 'dbt/packages.yml', 'dbt/package-lock.yml'):
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    shutil.copytree(
        ROOT / 'dbt/dbt_packages/travel_analytics',
        tmp_path / 'dbt/dbt_packages/travel_analytics',
        ignore=shutil.ignore_patterns('.git', '.venv', '__pycache__'),
    )
    return tmp_path


def test_real_package_is_neutral_and_pinned():
    MODULE.verify(ROOT)
    project = ROOT / 'dbt/dbt_packages/travel_analytics'
    assert b'dagster:' not in (project / 'models/schema.yml').read_bytes()
    assert not (ROOT / 'dbt/models').exists()
    assert not (ROOT / 'dbt/tests').exists()


def test_verification_never_writes(package):
    before = {p: p.read_bytes() for p in package.rglob('*') if p.is_file()}
    MODULE.verify(package)
    assert {p: p.read_bytes() for p in package.rglob('*') if p.is_file()} == before


@pytest.mark.parametrize(
    'attack',
    [
        'repository',
        'revision',
        'declaration',
        'lock',
        'lock_hash',
        'hash_path',
        'source',
        'missing',
        'extra',
        'macro',
        'ignore',
        'symlink',
        'destination_link',
        'version',
    ],
)
def test_metadata_and_source_drift_fail(package, attack):
    pin_path = package / 'config/dbt-package.json'
    pin = json.loads(pin_path.read_text())
    source = package / 'dbt/dbt_packages/travel_analytics'
    sql = source / 'models/fct_weather_risk.sql'
    if attack == 'repository':
        pin['repository'] = 'https://example.com/unreviewed.git'
    elif attack == 'revision':
        pin['revision'] = 'main'
    elif attack == 'declaration':
        (package / 'dbt/packages.yml').write_text('packages: []\n')
    elif attack == 'lock':
        path = package / 'dbt/package-lock.yml'
        path.write_text(path.read_text().replace(pin['revision'], '0' * 40))
    elif attack == 'lock_hash':
        with (package / 'dbt/package-lock.yml').open('a') as stream:
            stream.write('# changed\n')
    elif attack == 'hash_path':
        pin['files']['models/../../escape'] = '0' * 64
    elif attack == 'source':
        sql.write_text('select 1\n')
    elif attack == 'missing':
        sql.unlink()
    elif attack == 'extra':
        (source / 'models/unreviewed.sql').write_text('select 1\n')
    elif attack == 'macro':
        (source / 'macros').mkdir()
        (source / 'macros/unreviewed.sql').write_text('select 1\n')
    elif attack == 'ignore':
        (source / '.dbtignore').write_text('models/*\n')
    elif attack == 'symlink':
        sql.unlink()
        sql.symlink_to(source / 'models/stg_weather.sql')
    elif attack == 'destination_link':
        renamed = source.with_name('other')
        source.rename(renamed)
        source.symlink_to(renamed, target_is_directory=True)
    elif attack == 'version':
        pin['version'] = '0.0.0'
    pin_path.write_text(json.dumps(pin))
    with pytest.raises(ValueError):
        MODULE.verify(package)


def test_preflight_needs_no_installed_package(package):
    shutil.rmtree(package / 'dbt/dbt_packages')
    MODULE.verify(package, metadata_only=True)
    with pytest.raises(ValueError, match='make dbt-deps'):
        MODULE.verify(package)
