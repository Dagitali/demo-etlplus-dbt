"""Verify cross-process writer exclusion, reentrancy and crash recovery."""

import os
import subprocess
import sys

import pytest

from travel_demo.locking import writer_lock


def test_reentrant_and_invalid_timeout(tmp_path):
    path = tmp_path / 'warehouse.duckdb'
    with writer_lock(path, 0), writer_lock(path, 0):
        pass
    for seconds in (-1, float('nan'), float('inf')):
        with pytest.raises(ValueError):
            with writer_lock(path, seconds):
                pass


def test_other_process_blocks_and_crash_releases(tmp_path):
    path = tmp_path / 'warehouse.duckdb'
    code = """
import sys,time
from pathlib import Path
from travel_demo.locking import writer_lock
with writer_lock(Path(sys.argv[1])):
 print('ready',flush=True)
 time.sleep(60)
"""
    process = subprocess.Popen(
        [sys.executable, '-c', code, str(path)], stdout=subprocess.PIPE, text=True
    )
    try:
        assert process.stdout.readline().strip() == 'ready'
        with pytest.raises(TimeoutError):
            with writer_lock(path, 0.05):
                pass
        with writer_lock(tmp_path / 'independent.duckdb', 0):
            pass
    finally:
        process.kill()
        process.wait(timeout=5)
    with writer_lock(path, 0.2):
        pass


def test_complete_cli_operations_do_not_interleave(tmp_path):
    warehouse = tmp_path / 'shared.duckdb'
    events = tmp_path / 'events'
    code = """
import sys,time
from pathlib import Path
from travel_demo import pipeline as p
original=p.ingest
label=sys.argv[1]
events=Path(sys.argv[2])
def event(value):
 with events.open('a') as f: f.write(label+':'+value+'\\n')
def ingest(*a,**k):
 event('ingest')
 return original(*a,**k)
def build(*a,**k):
 event('build-start')
 time.sleep(.2)
 event('build-end')
p.ingest=ingest
p.dbt=build
sys.argv=['travel-demo','run','--date','2026-11-29','--fixture']
p.main()
"""
    env = {**os.environ, 'TRAVEL_WAREHOUSE': str(warehouse)}
    processes = [
        subprocess.Popen(
            [sys.executable, '-c', code, label, str(events)],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        for label in ('a', 'b')
    ]
    for process in processes:
        out, err = process.communicate(timeout=30)
        assert process.returncode == 0, out + err
    lines = events.read_text().splitlines()
    first, second = (lines[0][0], lines[-1][0])
    assert first != second
    assert lines == [
        f'{label}:{phase}'
        for label in (first, second)
        for phase in ('ingest', 'build-start', 'build-end')
    ]


def test_threads_and_fork_cannot_inherit_ownership(tmp_path):
    from concurrent.futures import ThreadPoolExecutor

    path = tmp_path / 'warehouse.duckdb'

    def attempt():
        with pytest.raises(TimeoutError):
            with writer_lock(path, 0.02):
                pass

    with writer_lock(path):
        with ThreadPoolExecutor(max_workers=1) as pool:
            pool.submit(attempt).result(timeout=2)
        pid = os.fork()
        if pid == 0:
            try:
                with writer_lock(path, 0):
                    os._exit(1)
            except TimeoutError:
                os._exit(0)
        _, status = os.waitpid(pid, 0)
        assert os.waitstatus_to_exitcode(status) == 0
