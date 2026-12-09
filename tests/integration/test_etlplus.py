"""Exercise the installed ETLPlus HTTP boundary, retries and NWS pagination."""

import json
from unittest.mock import patch

import pytest
import requests
from etlplus.api import EndpointClient

from travel_demo import pipeline as p


def feature(name):
    return {
        'id': name,
        'properties': {
            'timestamp': '2026-12-01T00:00:00Z',
            'station': 'https://api.weather.gov/stations/KBOS',
        },
    }


def response(status, payload):
    result = requests.Response()
    result.status_code = status
    result._content = json.dumps(payload).encode()
    result.url = 'https://api.weather.gov/test'
    result.headers['Content-Type'] = 'application/json'
    return result


def test_real_etlplus_transport_retries_and_follows_next_link():
    replies = [
        response(503, {'error': 'busy'}),
        response(
            200,
            {
                'features': [feature('first')],
                'pagination': {'next': 'https://api.weather.gov/page2'},
            },
        ),
        response(200, {'features': [feature('second')]}),
    ]
    with patch.object(requests.Session, 'request', side_effect=replies) as request:
        with p.session() as client:
            assert isinstance(client, EndpointClient)
            rows = p.fetch('2026-12-01', 'KBOS', client)
        assert [r['id'] for r in rows] == ['first', 'second']
        assert request.call_count == 3
        assert request.call_args_list[-1].kwargs.get('params') in (None, {})
        assert request.call_args_list[0].kwargs['timeout'] == (10, 45)


@pytest.mark.parametrize(
    'next_url', ['http://api.weather.gov/page2', 'https://example.com/page2']
)
def test_rejects_untrusted_pagination(next_url):
    with patch.object(
        requests.Session,
        'request',
        return_value=response(200, {'features': [], 'pagination': {'next': next_url}}),
    ) as request:
        with p.session() as client, pytest.raises(ValueError, match='Unsafe'):
            p.fetch('2026-12-01', 'KBOS', client)
        assert request.call_count == 1


def test_invalid_payload_fails_closed():
    with patch.object(requests.Session, 'request', return_value=response(200, [])):
        with (
            p.session() as client,
            pytest.raises(ValueError, match='FeatureCollection'),
        ):
            p.fetch('2026-12-01', 'KBOS', client)


def test_etlplus_projection_retains_weather_contract():
    fixture = json.loads((p.ROOT / 'tests/fixtures/weather.json').read_text())['KBOS']
    rows = p.normalize(fixture, '2026-11-29', 'KBOS')
    assert len(rows) == 4
    assert rows[1][4:] == (45.0, 1000.0)
    assert rows[2][4:] == (None, None)


def test_nws_geojson_media_type_through_real_etlplus_client():
    reply = response(200, {'features': [feature('nws-geojson')]})
    reply.headers['Content-Type'] = 'application/geo+json; charset=utf-8'
    with patch.object(requests.Session, 'request', return_value=reply):
        with p.session() as client:
            assert p.fetch('2026-12-01', 'KBOS', client) == [feature('nws-geojson')]
