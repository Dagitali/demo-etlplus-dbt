"""Reject modified source bundles and unsafe dbt package members."""

import hashlib
import importlib.util
import io
import json
import tarfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    'package_install', ROOT / 'scripts/install_dbt_package.py'
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_real_package_is_neutral_and_pinned():
    files = MODULE.package_files(ROOT)
    assert 'LICENSE' in files
    assert 'models/fct_weather_risk.sql' in files
    assert b'dagster:' not in files['models/schema.yml']


@pytest.mark.parametrize('attack', ['digest', 'revision', 'commit', 'path', 'symlink'])
def test_modified_and_unsafe_packages_fail(tmp_path, attack):
    (tmp_path / 'config').mkdir()
    (tmp_path / 'dbt').mkdir()
    pin = json.loads((ROOT / 'config/dbt-package.json').read_text())
    content = (ROOT / 'dbt/travel-analytics.tar.gz').read_bytes()
    if attack in ('path', 'symlink'):
        stream = io.BytesIO()
        with tarfile.open(
            fileobj=stream, mode='w:gz', pax_headers={'comment': pin['revision']}
        ) as archive:
            member = tarfile.TarInfo(
                'travel_analytics/../escape'
                if attack == 'path'
                else 'travel_analytics/link'
            )
            if attack == 'symlink':
                member.type = tarfile.SYMTYPE
                member.linkname = '/tmp/escape'
            archive.addfile(member)
        content = stream.getvalue()
        pin['sha256'] = hashlib.sha256(content).hexdigest()
    if attack == 'digest':
        content += b'tampered'
    if attack == 'commit':
        pin['revision'] = 'a' * 40
    if attack == 'revision':
        pin['revision'] = 'main'
    (tmp_path / 'dbt/travel-analytics.tar.gz').write_bytes(content)
    (tmp_path / 'config/dbt-package.json').write_text(json.dumps(pin))
    with pytest.raises(ValueError):
        MODULE.package_files(tmp_path)
