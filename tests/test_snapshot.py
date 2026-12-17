"""
Usage Snapshot Tests
=====================

Unit tests for the opt-in usage snapshot file (whole-percent readings that
an external tool, such as a Claude session, can read without the token).
"""
from __future__ import annotations

import json
import os
import stat
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

import usage_monitor_for_claude.settings as settings_mod
from usage_monitor_for_claude.snapshot import build_snapshot, maybe_write_snapshot, round_pct, write_snapshot

NOW = datetime(2026, 12, 17, 15, 30, 0, tzinfo=timezone.utc)

SAMPLE = {
    'five_hour': {'utilization': 12.4, 'resets_at': '2026-12-17T18:00:00+00:00'},
    'seven_day': {'utilization': 41.5, 'resets_at': '2026-12-21T12:00:00+00:00'},
    'seven_day_sonnet': {'utilization': 3.0, 'resets_at': '2026-12-21T12:00:00+00:00'},
    'seven_day_opus': None,
    'extra_usage': {'is_enabled': False},
}


class TestRoundPct(unittest.TestCase):
    """Whole-percent rounding is half-up, never banker's rounding."""

    def test_half_rounds_up(self):
        self.assertEqual(round_pct(41.5), 42)
        self.assertEqual(round_pct(42.5), 43)

    def test_below_half_rounds_down(self):
        self.assertEqual(round_pct(12.4), 12)

    def test_none_is_zero(self):
        self.assertEqual(round_pct(None), 0)


class TestBuildSnapshot(unittest.TestCase):
    """build_snapshot turns an API response into whole-percent readings."""

    def test_quotas_are_whole_percents(self):
        snap = build_snapshot(SAMPLE, NOW)
        self.assertEqual(snap['quotas']['five_hour']['pct'], 12)
        self.assertEqual(snap['quotas']['seven_day']['pct'], 42)
        self.assertEqual(snap['quotas']['seven_day_sonnet']['pct'], 3)

    def test_null_and_non_quota_fields_skipped(self):
        snap = build_snapshot(SAMPLE, NOW)
        self.assertNotIn('seven_day_opus', snap['quotas'])
        self.assertNotIn('extra_usage', snap['quotas'])

    def test_line_is_ordered_and_compact(self):
        snap = build_snapshot(SAMPLE, NOW)
        self.assertEqual(snap['line'], '5h 12% · 7d 42% · 7d sonnet 3%')

    def test_fetched_at_is_utc_iso(self):
        snap = build_snapshot(SAMPLE, NOW)
        self.assertEqual(snap['fetched_at'], '2026-12-17T15:30:00+00:00')

    def test_resets_at_kept(self):
        snap = build_snapshot(SAMPLE, NOW)
        self.assertEqual(snap['quotas']['five_hour']['resets_at'], '2026-12-17T18:00:00+00:00')

    def test_error_response_returns_none(self):
        self.assertIsNone(build_snapshot({'error': 'offline'}, NOW))

    def test_snapshot_never_carries_unknown_keys(self):
        """Only whitelisted keys leave the process - no profile, no token, no raw response."""
        data = dict(SAMPLE, account={'email': 'a@b.c'}, limits=[{'percent': 9}])
        snap = build_snapshot(data, NOW)
        self.assertEqual(set(snap), {'fetched_at', 'quotas', 'line'})
        self.assertNotIn('a@b.c', json.dumps(snap))


class TestWriteSnapshot(unittest.TestCase):
    """write_snapshot writes atomically, owner-only, creating the folder."""

    def test_writes_json_and_creates_parent(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'nested' / 'usage.json'
            write_snapshot(path, build_snapshot(SAMPLE, NOW))
            self.assertEqual(json.loads(path.read_text())['quotas']['seven_day']['pct'], 42)

    @unittest.skipIf(sys.platform == 'win32', 'POSIX permissions')
    def test_owner_only_permissions(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'usage.json'
            write_snapshot(path, build_snapshot(SAMPLE, NOW))
            self.assertEqual(stat.S_IMODE(os.stat(path).st_mode), 0o600)

    def test_no_temp_file_left_behind(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'usage.json'
            write_snapshot(path, build_snapshot(SAMPLE, NOW))
            write_snapshot(path, build_snapshot(SAMPLE, NOW))
            self.assertEqual(os.listdir(tmp), ['usage.json'])


class TestMaybeWriteSnapshot(unittest.TestCase):
    """maybe_write_snapshot is the app's guarded entry point."""

    def test_disabled_when_path_unset(self):
        with patch('usage_monitor_for_claude.snapshot.write_snapshot') as mock_write:
            maybe_write_snapshot(None, SAMPLE, NOW)
        mock_write.assert_not_called()

    def test_error_response_not_written(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'usage.json'
            maybe_write_snapshot(path, {'error': 'offline'}, NOW)
            self.assertFalse(path.exists())

    def test_error_keeps_last_good_snapshot(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'usage.json'
            maybe_write_snapshot(path, SAMPLE, NOW)
            maybe_write_snapshot(path, {'error': 'offline'}, NOW)
            self.assertEqual(json.loads(path.read_text())['quotas']['five_hour']['pct'], 12)

    def test_os_error_is_swallowed(self):
        with patch('usage_monitor_for_claude.snapshot.write_snapshot', side_effect=OSError('read-only')), \
             self.assertLogs('usage_monitor_for_claude.snapshot', level='WARNING'):
            maybe_write_snapshot(Path('/nonexistent/usage.json'), SAMPLE, NOW)  # must not raise


class TestSnapshotPathSetting(unittest.TestCase):
    """usage_snapshot_path is an optional, non-empty string setting."""

    def _run_validate(self, data: dict) -> tuple[dict, MagicMock]:
        mock_ctypes = MagicMock()
        with patch.object(settings_mod, 'ctypes', mock_ctypes):
            result = settings_mod._validate(dict(data), Path('/fake/settings.json'))
        return result, mock_ctypes

    def test_valid_string_kept(self):
        result, mock = self._run_validate({'usage_snapshot_path': '~/UsageMonitor/usage.json'})
        self.assertEqual(result['usage_snapshot_path'], '~/UsageMonitor/usage.json')
        mock.windll.user32.MessageBoxW.assert_not_called()

    def test_non_string_dropped(self):
        result, _ = self._run_validate({'usage_snapshot_path': 5})
        self.assertNotIn('usage_snapshot_path', result)

    def test_empty_string_dropped(self):
        result, _ = self._run_validate({'usage_snapshot_path': '  '})
        self.assertNotIn('usage_snapshot_path', result)

    def test_resolver_expands_home(self):
        with patch.object(Path, 'home', return_value=Path('/Users/test')):
            self.assertEqual(settings_mod._snapshot_path('~/UsageMonitor/usage.json'), Path('/Users/test/UsageMonitor/usage.json'))

    def test_resolver_none_when_unset(self):
        self.assertIsNone(settings_mod._snapshot_path(None))


if __name__ == '__main__':
    unittest.main()
