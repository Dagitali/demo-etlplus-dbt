"""Data contracts and failure semantics, using explicitly synthetic weather."""

import copy
import json

import duckdb
import pytest
import requests

from travel_demo import pipeline as p


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    monkeypatch.setenv('TRAVEL_WAREHOUSE', str(tmp_path / 'travel.duckdb'))
    monkeypatch.setattr(p, 'ROOT', tmp_path)
    target = tmp_path / 'tests/fixtures'
    target.mkdir(parents=True)
    source = (
        __import__('pathlib').Path(__file__).parent.parent / 'fixtures/weather.json'
    )
    (target / 'weather.json').write_text(source.read_text())
    return tmp_path


def test_replay_and_backfill_preserve_other_day(isolated):
    p.ingest('2026-11-28', True)
    p.ingest('2026-11-29', True)
    p.ingest('2026-11-29', True)
    with duckdb.connect(str(p.warehouse())) as con:
        assert con.execute('select count(*) from raw.weather').fetchone()[0] == 24
        assert con.execute('select count(*) from raw.ingestion_runs').fetchone()[0] == 3


def test_failed_partition_preserves_previous_load(isolated):
    p.ingest('2026-11-29', True)
    path = isolated / 'tests/fixtures/weather.json'
    data = json.loads(path.read_text())
    data['KEWR'] = []
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match='No observations'):
        p.ingest('2026-11-29', True)
    with duckdb.connect(str(p.warehouse())) as con:
        assert con.execute('select count(*) from raw.weather').fetchone()[0] == 12
        assert con.execute('select count(*) from raw.ingestion_runs').fetchone()[0] == 1


def test_units_nulls_duplicates_and_midnight():
    fixture = json.loads(
        (
            __import__('pathlib').Path(__file__).parent.parent / 'fixtures/weather.json'
        ).read_text()
    )['KBOS']
    assert len(p.normalize(fixture + fixture, '2026-11-29', 'KBOS')) == 4
    assert p.normalize(fixture, '2026-11-29', 'KBOS')[2][4:] == (None, None)
    invalid = copy.deepcopy(fixture)
    invalid[4]['properties']['windSpeed']['unitCode'] = 'wmoUnit:m_s-1'
    with pytest.raises(ValueError, match='Invalid windSpeed'):
        p.normalize(invalid, '2026-11-29', 'KBOS')


def test_pagination_and_http_failure():
    class Client:
        def get(self, *args, **kwargs):
            return {
                'features': [],
                'pagination': {'next': 'https://api.weather.gov/page2'},
            }

    with pytest.raises(ValueError, match='cyclic'):
        p.fetch('2026-11-29', 'KBOS', Client())

    class Broken:
        def get(self, *args, **kwargs):
            raise requests.Timeout('timeout')

    with pytest.raises(requests.Timeout):
        p.fetch('2026-11-29', 'KBOS', Broken())
