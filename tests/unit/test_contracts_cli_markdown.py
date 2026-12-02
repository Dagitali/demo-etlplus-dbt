"""Exercise source contracts, CLI errors and heading enforcement offline."""

import copy
import subprocess
import sys

import pytest

from travel_demo import pipeline as p
from travel_demo.contracts import next_page, parse_features
from travel_demo.markdown import heading_errors


def feature():
    return {
        'properties': {
            'station': 'KBOS',
            'timestamp': '2026-11-29T00:00:00Z',
            'windSpeed': {'value': None},
        }
    }


@pytest.mark.parametrize('bad', [True, '12', float('nan'), float('inf')])
def test_rejects_invalid_numeric_input(bad):
    item = feature()
    item['properties']['windSpeed']['value'] = bad
    with pytest.raises(ValueError, match='finite numeric'):
        parse_features([item])


def test_retains_nulls_and_extra_raw_fields():
    item = feature()
    item['geometry'] = {'type': 'Point'}
    original = copy.deepcopy(item)
    assert parse_features([item]) == [original]
    assert item == original


@pytest.mark.parametrize(
    'payload', [[], {'pagination': []}, {'pagination': {'next': 123}}]
)
def test_pagination_contract(payload):
    with pytest.raises(ValueError):
        next_page(payload)


@pytest.mark.parametrize(
    'arguments',
    [
        ['run', '--date', '2026-02-30'],
        ['run', '--date', 'not-a-date'],
        ['backfill', '--date', '2026-11-29', '--end', '2026-11-28'],
        ['backfill', '--date', '2026-11-01', '--end', '2026-12-02'],
        ['run', '--end', '2026-11-29'],
    ],
)
def test_cli_rejects_invalid_ranges_before_side_effects(arguments, monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['travel-demo', *arguments])
    monkeypatch.setattr(p, 'ingest', lambda *a, **k: pytest.fail('Unexpected load'))
    with pytest.raises(SystemExit) as error:
        p.main()
    assert error.value.code == 2


def test_dbt_failure_is_propagated(monkeypatch, tmp_path):
    monkeypatch.setenv('TRAVEL_WAREHOUSE', str(tmp_path / 'test.duckdb'))

    def fail(*args, **kwargs):
        assert kwargs['check'] is True
        raise subprocess.CalledProcessError(7, 'dbt')

    monkeypatch.setattr(p.subprocess, 'run', fail)
    with pytest.raises(subprocess.CalledProcessError) as error:
        p.dbt('build', '2026-11-29')
    assert error.value.returncode == 7


@pytest.mark.parametrize(
    ('text', 'expected'),
    [
        ('# Quick Start\n## Units and UTC Dates\n', []),
        ('# Quick start\n', [1]),
        ('Quick start\n===========\n', [1]),
        ('```sh\n# a shell comment\n```\n# Valid Heading\n', []),
        ('---\nname: bug report\n---\n# Valid Heading\n', []),
        ('## ETLPlus and `dbt` Contracts\n', []),
    ],
)
def test_heading_conventions(text, expected):
    assert heading_errors(text) == expected
