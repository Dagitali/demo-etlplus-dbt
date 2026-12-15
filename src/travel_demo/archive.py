"""Create portable immutable snapshots and validate them before replay."""

import hashlib
import json
import re
from datetime import date
from pathlib import Path
from uuid import uuid4

from travel_demo.contracts import Feature, parse_features

STATIONS = ('KBOS', 'KJFK', 'KEWR')


def capture(root: Path, day: str, mode: str, records: dict[str, list[Feature]]) -> Path:
    """Write content-addressed station snapshots and a relative-path manifest.

    Parameters
    ----------
    root : Path
        Checkout archive root.
    day : str
        Validated UTC partition date.
    mode : str
        Original source label, preserved during replay.
    records : dict[str, list[Feature]]
        Complete original station records, before projection/normalization.

    Returns
    -------
    Path
        Immutable manifest path for this capture.

    Raises
    ------
    OSError
        If snapshot or manifest persistence fails.
    ValueError
        If partition, mode or station coverage is invalid.
    """
    date.fromisoformat(day)
    if mode not in ('synthetic_fixture', 'nws_live') or set(records) != set(STATIONS):
        raise ValueError(
            'Capture requires one source-preserving record set per station'
        )
    directory = root / 'data/raw' / day
    directory.mkdir(parents=True, exist_ok=True)
    snapshots = []
    for station in STATIONS:
        content = json.dumps(records[station], sort_keys=True).encode()
        digest = hashlib.sha256(content).hexdigest()
        path = directory / f'{station}-{digest}.json'
        if not path.exists():
            temporary = directory / f'.{uuid4().hex}.tmp'
            temporary.write_bytes(content)
            temporary.replace(path)
        elif path.read_bytes() != content:
            raise OSError('Existing content-addressed snapshot is corrupt')
        snapshots.append({'station': station, 'sha256': digest, 'path': path.name})
    manifest = directory / f'capture-{uuid4().hex}.json'
    manifest.write_text(
        json.dumps(
            {'version': 1, 'day': day, 'source_mode': mode, 'snapshots': snapshots},
            sort_keys=True,
        )
    )
    return manifest.resolve()


def read(
    manifest: Path,
) -> tuple[str, str, dict[str, list[Feature]], list[dict[str, str]]]:
    """Verify a complete manifest before returning original station records.

    Parameters
    ----------
    manifest : Path
        Portable archive manifest whose station files share its directory.

    Returns
    -------
    tuple[str, str, dict[str, list[Feature]], list[dict[str, str]]]
        Partition, provenance, station payloads and validated snapshot entries.

    Raises
    ------
    ValueError
        If metadata, coverage, paths, hashes or JSON shapes are invalid.
    OSError
        If a manifest or snapshot cannot be read.
    """
    data = json.loads(manifest.read_text())
    if (
        not isinstance(data, dict)
        or type(data.get('version')) is not int
        or data.get('version') != 1
    ):
        raise ValueError('Unsupported archive manifest')
    day = data.get('day')
    mode = data.get('source_mode')
    if not isinstance(day, str) or mode not in ('synthetic_fixture', 'nws_live'):
        raise ValueError('Invalid archive partition or source provenance')
    snapshots = data.get('snapshots')
    if not isinstance(snapshots, list):
        raise ValueError('Invalid archive snapshots')
    records = {}
    validated = []
    parent = manifest.resolve().parent
    for item in snapshots:
        if not isinstance(item, dict):
            raise ValueError('Invalid archive entry')
        station, digest = item.get('station'), item.get('sha256')
        if (
            station not in STATIONS
            or station in records
            or not isinstance(digest, str)
            or not re.fullmatch(r'[0-9a-f]{64}', digest)
        ):
            raise ValueError('Invalid archive station or digest')
        expected = f'{station}-{digest}.json'
        if item.get('path') != expected:
            raise ValueError(
                'Archive snapshot path must be its content-addressed basename'
            )
        path = (parent / expected).resolve()
        if not path.is_relative_to(parent):
            raise ValueError('Archive snapshot escapes its directory')
        content = path.read_bytes()
        if hashlib.sha256(content).hexdigest() != digest:
            raise ValueError('Archive snapshot checksum mismatch')
        records[station] = parse_features(json.loads(content))
        validated.append({'station': station, 'sha256': digest, 'path': expected})
    if set(records) != set(STATIONS):
        raise ValueError('Archive must contain exactly one snapshot per station')
    return day, mode, records, validated
