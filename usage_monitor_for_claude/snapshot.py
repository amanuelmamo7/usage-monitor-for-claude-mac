"""
Usage Snapshot
===============

Opt-in, whole-percent usage readings written to a small JSON file so an
external tool (for example a Claude session that prints usage before and
after each task) can read current usage without ever touching the token.

Disabled unless ``usage_snapshot_path`` is set in the settings file.  The
snapshot holds only whitelisted fields - quota names, whole percentages,
reset times, and the fetch time.  No token, no account profile, no raw API
response.  It is rewritten atomically after every successful update and
left untouched on errors, so a reader always sees the last good reading
(``fetched_at`` tells it how old that reading is).
"""
from __future__ import annotations

import json
import logging
import math
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .formatting import expand_popup_fields, parse_field_name

__all__ = ['build_snapshot', 'maybe_write_snapshot', 'round_pct', 'write_snapshot']

log = logging.getLogger(__name__)

_UNIT_ABBREVIATIONS = {'hour': 'h', 'day': 'd'}


def round_pct(value: float | None) -> int:
    """Round a utilization percentage to the nearest whole percent, half up."""
    return int(math.floor((value or 0) + 0.5))


def _short_label(field: str) -> str:
    """Return a compact label such as ``'5h'`` or ``'7d sonnet'``."""
    parsed = parse_field_name(field)
    if parsed is None:
        return field
    number, unit, variant = parsed
    label = f'{number}{_UNIT_ABBREVIATIONS.get(unit, unit)}'
    return f'{label} {variant.replace("_", " ")}' if variant else label


def build_snapshot(data: dict[str, Any], now: datetime) -> dict[str, Any] | None:
    """Build the snapshot dict from an API response, or None for an error response.

    Parameters
    ----------
    data : dict
        Usage API response (after scoped-limit merging).
    now : datetime
        Timezone-aware fetch time.
    """
    if 'error' in data:
        return None

    quotas: dict[str, dict[str, Any]] = {}
    for field in expand_popup_fields(['*'], data):
        entry = data[field]
        quotas[field] = {'pct': round_pct(entry.get('utilization')), 'resets_at': entry.get('resets_at')}

    line = ' · '.join(f'{_short_label(field)} {quota["pct"]}%' for field, quota in quotas.items())
    return {
        'fetched_at': now.astimezone(timezone.utc).isoformat(),
        'quotas': quotas,
        'line': line,
    }


def write_snapshot(path: Path, snapshot: dict[str, Any]) -> None:
    """Write *snapshot* to *path* atomically with owner-only permissions."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix='.usage-snapshot-', suffix='.tmp')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as handle:
            json.dump(snapshot, handle, ensure_ascii=False, indent=2)
        os.chmod(tmp_name, 0o600)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def maybe_write_snapshot(path: Path | None, data: dict[str, Any], now: datetime | None = None) -> None:
    """Write a snapshot when enabled and *data* is a good response; never raise.

    A failed write (read-only folder, disk full) is logged and ignored so
    the snapshot can never disturb polling.
    """
    if path is None:
        return
    snapshot = build_snapshot(data, now or datetime.now(timezone.utc))
    if snapshot is None:
        return
    try:
        write_snapshot(path, snapshot)
    except OSError:
        log.warning('usage snapshot write failed', exc_info=True)
