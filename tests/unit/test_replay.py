"""Replay trusted captures offline and reject corrupt inputs before mutation."""

import hashlib
import json
import shutil
import sys
from pathlib import Path

import duckdb
import pytest

from travel_demo import pipeline as p


@pytest.fixture
def captured(tmp_path, monkeypatch):
    root = tmp_path / 'source'
    fixtures = root / 'tests/fixtures'
    fixtures.mkdir(parents=True)
    shutil.copy(p.ROOT / 'tests/fixtures/weather.json', fixtures / 'weather.json')
    monkeypatch.setattr(p, 'ROOT', root)
    warehouse = tmp_path / 'source.duckdb'
    monkeypatch.setenv('TRAVEL_WAREHOUSE', str(warehouse))
    result = p.ingest('2026-11-29', True)
    manifest = Path(result['manifest'])

    def no_network(*args, **kwargs):
        raise AssertionError('Replay must not open an HTTP client')

    monkeypatch.setattr(p, 'session', no_network)
    monkeypatch.setattr(p, 'fetch', no_network)
    return manifest, warehouse


def counts(path):
    with duckdb.connect(str(path)) as con:
        return con.execute('select count(*) from raw.weather').fetchone()[
            0
        ], con.execute('select count(*) from raw.ingestion_runs').fetchone()[0]


def test_portable_replay_preserves_mode_and_skips_transport(
    captured, tmp_path, monkeypatch
):
    manifest, _ = captured
    destination = tmp_path / 'portable'
    shutil.copytree(manifest.parent, destination)
    path = tmp_path / 'replayed.duckdb'
    monkeypatch.setenv('TRAVEL_WAREHOUSE', str(path))
    builds = []
    monkeypatch.setattr(p, 'dbt', lambda *args: builds.append(args))
    moved = destination / manifest.name
    result = p.publish(moved, replayed=True)
    p.publish(moved, replayed=True)
    assert result['source_mode'] == 'synthetic_fixture'
    assert result['replayed'] is True
    assert counts(path) == (12, 2)
    assert builds == [('build', '2026-11-29')] * 2


@pytest.mark.parametrize(
    'attack', ['checksum', 'missing', 'duplicate', 'version', 'mode', 'path', 'units']
)
def test_bad_archive_preserves_rows_and_successful_audits(captured, attack):
    manifest, path = captured
    data = json.loads(manifest.read_text())
    entry = data['snapshots'][0]
    snapshot = manifest.parent / entry['path']
    if attack == 'checksum':
        snapshot.write_bytes(snapshot.read_bytes() + b'corrupt')
    elif attack == 'missing':
        data['snapshots'].pop()
    elif attack == 'duplicate':
        data['snapshots'].append(entry)
    elif attack == 'version':
        data['version'] = True
    elif attack == 'mode':
        data['source_mode'] = 'unknown'
    elif attack == 'path':
        entry['path'] = '../escape.json'
    elif attack == 'units':
        features = json.loads(snapshot.read_text())
        selected = next(
            x for x in features if x['properties']['timestamp'].startswith('2026-11-29')
        )
        selected['properties']['windSpeed']['value'] = -5
        content = json.dumps(features, sort_keys=True).encode()
        entry['sha256'] = hashlib.sha256(content).hexdigest()
        entry['path'] = f'{entry["station"]}-{entry["sha256"]}.json'
        (manifest.parent / entry['path']).write_bytes(content)
    manifest.write_text(json.dumps(data))
    with pytest.raises(ValueError):
        p.restore(manifest, replayed=True)
    assert counts(path) == (12, 1)


def test_missing_file_and_symlink_escape_preserve_previous_data(captured, tmp_path):
    manifest, path = captured
    data = json.loads(manifest.read_text())
    snapshot = manifest.parent / data['snapshots'][0]['path']
    saved = tmp_path / 'outside.json'
    snapshot.rename(saved)
    with pytest.raises(OSError):
        p.restore(manifest)
    snapshot.symlink_to(saved)
    with pytest.raises(ValueError, match='escapes'):
        p.restore(manifest)
    assert counts(path) == (12, 1)


def test_raw_only_cli_and_legacy_audit_export(captured, monkeypatch):
    manifest, path = captured
    data = json.loads(manifest.read_text())
    for entry in data['snapshots']:
        entry['path'] = str(manifest.parent / entry['path'])
    with duckdb.connect(str(path)) as con:
        con.execute(
            'update raw.ingestion_runs set snapshots = ?',
            [json.dumps(data['snapshots'])],
        )
        con.execute('alter table raw.ingestion_runs drop column manifest')
        con.execute('alter table raw.ingestion_runs drop column replayed')
    monkeypatch.setattr(
        p, 'dbt', lambda *args: pytest.fail('raw-only must not run dbt')
    )
    monkeypatch.setattr(
        sys, 'argv', ['travel-demo', 'replay', '--date', '2026-11-29', '--raw-only']
    )
    p.main()
    assert counts(path) == (12, 2)
    with duckdb.connect(str(path)) as con:
        assert con.execute(
            'select count(*) from raw.ingestion_runs where replayed'
        ).fetchone() == (1,)


@pytest.mark.parametrize(
    'args',
    [
        ['replay'],
        ['replay', '--date', '2026-11-29', '--manifest', 'x'],
        ['replay', '--manifest', 'x', '--fixture'],
        ['run', '--raw-only'],
    ],
)
def test_cli_rejects_ambiguous_replay_inputs(args, monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['travel-demo', *args])
    with pytest.raises(SystemExit) as error:
        p.main()
    assert error.value.code == 2


def test_stage_cli_never_opens_the_warehouse(tmp_path, monkeypatch, capsys):
    root = tmp_path / 'capture'
    fixtures = root / 'tests/fixtures'
    fixtures.mkdir(parents=True)
    shutil.copy(p.ROOT / 'tests/fixtures/weather.json', fixtures / 'weather.json')
    monkeypatch.setattr(p, 'ROOT', root)
    monkeypatch.setattr(p, 'warehouse', lambda: pytest.fail('stage opened warehouse'))
    monkeypatch.setattr(
        sys, 'argv', ['travel-demo', 'stage', '--date', '2026-11-29', '--fixture']
    )
    p.main()
    manifest = Path(json.loads(capsys.readouterr().out)['manifest'])
    assert manifest.is_file()
    assert json.loads(manifest.read_text())['source_mode'] == 'synthetic_fixture'


@pytest.mark.parametrize('raw_only', [False, True])
def test_manifest_cli_build_selection(captured, monkeypatch, raw_only):
    manifest, path = captured
    builds = []
    monkeypatch.setattr(p, 'dbt', lambda *args: builds.append(args))
    monkeypatch.setattr(
        sys,
        'argv',
        [
            'travel-demo',
            'replay',
            '--manifest',
            str(manifest),
            *(['--raw-only'] if raw_only else []),
        ],
    )
    p.main()
    assert builds == ([] if raw_only else [('build', '2026-11-29')])
    assert counts(path) == (12, 2)
