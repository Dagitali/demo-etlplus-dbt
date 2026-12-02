"""Prove contract drift fails locally and across independently edited clones."""

import hashlib
import json

from travel_demo.parity import verify
from travel_demo.pipeline import ROOT


def project(root):
    root.mkdir()
    (root / 'config').mkdir()
    (root / 'sample.sql').write_text('select 1\n')
    manifest = {
        'version': 1,
        'files': {
            'sample.sql': hashlib.sha256((root / 'sample.sql').read_bytes()).hexdigest()
        },
    }
    (root / 'config/shared-contract.json').write_text(json.dumps(manifest))
    return root


def test_committed_contract():
    assert verify(ROOT) == []


def test_changes_and_missing_files_fail(tmp_path):
    root = project(tmp_path / 'local')
    assert verify(root) == []
    (root / 'sample.sql').write_text('select 2\n')
    assert verify(root)
    (root / 'sample.sql').unlink()
    assert verify(root)


def test_reference_cannot_hide_coordinated_manifest_edits(tmp_path):
    root = project(tmp_path / 'local')
    other = project(tmp_path / 'reference')
    assert verify(root, other) == []
    (other / 'sample.sql').write_text('select 2\n')
    changed = {
        'version': 1,
        'files': {
            'sample.sql': hashlib.sha256(
                (other / 'sample.sql').read_bytes()
            ).hexdigest()
        },
    }
    (other / 'config/shared-contract.json').write_text(json.dumps(changed))
    assert verify(other) == []
    assert verify(root, other)
