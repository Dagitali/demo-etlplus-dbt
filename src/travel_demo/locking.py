"""Serialize warehouse operations across local processes and threads."""

import fcntl
import math
import os
import threading
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

_REGISTRY: dict[str, threading.RLock] = {}
_REGISTRY_LOCK = threading.Lock()
_LOCAL = threading.local()


def _after_fork() -> None:
    """Discard inherited thread ownership without bypassing kernel locks."""
    global _REGISTRY, _REGISTRY_LOCK, _LOCAL
    _REGISTRY = {}
    _REGISTRY_LOCK = threading.Lock()
    _LOCAL = threading.local()


os.register_at_fork(after_in_child=_after_fork)


@contextmanager
def writer_lock(path: Path, timeout: float | None = None) -> Iterator[None]:
    """Hold a reentrant, warehouse-scoped POSIX advisory writer lock.

    Parameters
    ----------
    path : Path
        Database path; aliases resolve to the same lock identity.
    timeout : float or None, optional
        Maximum wait in seconds, defaulting to TRAVEL_LOCK_TIMEOUT or 30.

    Yields
    ------
    None
        The caller may perform one complete ingest and dbt operation.

    Raises
    ------
    ValueError
        If the timeout is negative or non-finite.
    TimeoutError
        If another writer does not release the lock before the deadline.
    OSError
        If the lock file cannot be opened or locked.

    Notes
    -----
    Locks are advisory and apply to cooperating demo entry points. The
    persistent lock file is never unlinked; waiters retain the same inode.
    The kernel releases the lock after process termination. Linux and macOS are
    supported; network filesystems and distributed execution are excluded.
    """
    seconds = (
        float(os.environ.get('TRAVEL_LOCK_TIMEOUT', '30'))
        if timeout is None
        else timeout
    )
    if not math.isfinite(seconds) or seconds < 0:
        raise ValueError('Lock timeout must be finite and nonnegative')
    resolved = path.resolve()
    key = str(resolved)
    deadline = time.monotonic() + seconds
    with _REGISTRY_LOCK:
        mutex = _REGISTRY.setdefault(key, threading.RLock())
    if not mutex.acquire(timeout=seconds):
        raise TimeoutError(f'Warehouse writer lock timed out: {resolved}')
    held: set[str] = getattr(_LOCAL, 'held', set())
    try:
        if key in held:
            yield
            return
        resolved.parent.mkdir(parents=True, exist_ok=True)
        with Path(str(resolved) + '.writer.lock').open('a') as stream:
            while True:
                try:
                    fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() >= deadline:
                        raise TimeoutError(
                            f'Warehouse writer lock timed out: {resolved}'
                        ) from None
                    time.sleep(min(0.05, max(0, deadline - time.monotonic())))
            _LOCAL.held = held | {key}
            try:
                yield
            finally:
                _LOCAL.held = held
                fcntl.flock(stream.fileno(), fcntl.LOCK_UN)
    finally:
        mutex.release()
