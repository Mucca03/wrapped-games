"""Exercise the generator using only synthetic launcher records."""

from contextlib import closing
from datetime import datetime
import json
import os
from pathlib import Path
import runpy
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

import vdf


SCRIPT = Path(__file__).resolve().parents[1] / "wrapped-games"


class WrappedTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.data = self.root / "data"
        self.config = self.root / "config"
        with patch.dict(os.environ, HOME=str(self.root), XDG_DATA_HOME=str(self.data),
                        XDG_CONFIG_HOME=str(self.config)):
            self.app = runpy.run_path(str(SCRIPT))

    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")

    def test_split_session_and_cap_total(self):
        item = self.app["game"]("Steam", "1", "Example", 60, [])
        self.app["log_months"](item, [(datetime(2025, 12, 31, 23, 59), 120)], 60)
        self.assertEqual(item["years"], {"2025": 30, "2026": 30})
        self.assertEqual(item["counts"], {"2025-12": 1})

    def test_lutris_hours_without_inventing_a_month(self):
        folder = self.data / "lutris"
        folder.mkdir(parents=True)
        with closing(sqlite3.connect(folder / "pga.db")) as db:
            db.execute("CREATE TABLE games (id, name, slug, playtime, installed_at, lastplayed, runner)")
            db.executemany("INSERT INTO games VALUES (?, ?, ?, ?, ?, ?, ?)", [
                (1, "Example", "example", 1.5, datetime(2026, 5, 3).timestamp(),
                 datetime(2026, 6, 3).timestamp(), "wine"),
                (2, "Mirror", None, 2, None, None, "steam"),
            ])
            db.commit()
        item, = self.app["lutris"]({"lutris_1": []})
        self.assertEqual(item["years"], {"2026": 5400})
        self.assertFalse(item["months"])

    def test_heroic_achievement_and_heronite_overlap(self):
        heroic = self.config / "heroic"
        other = self.data / "heronite"
        self.write(heroic / "store/timestamp.json", {
            "a": {"lastPlayed": "2026-06-12T10:00:00Z", "totalPlayed": 60},
        })
        self.write(heroic / "store_cache/gog_achievements.json", {"a": [
            {"achievement_key": "first", "name": "Start", "date_unlocked": "2026-06-09T10:00:00Z"},
        ]})
        self.write(other / "store/timestamp.json", {
            "a": {"totalPlayed": 90}, "lutris_1": {"totalPlayed": 120},
        })
        self.write(other / "local_library/sessions.json", {"sessions": {"a": [
            {"startedAt": "2026-06-09T10:00:00Z", "endedAt": "2026-06-09T10:10:00Z",
             "elapsedSeconds": 600},
        ]}})
        item, = self.app["heroic"](*self.app["imports"]())
        self.assertEqual(item["total"], 5400)
        self.assertEqual(item["months"], {"2026-06": 3600})
        self.assertEqual(len(item["logs"]), 1)

    def test_steam_replay_avoids_overlap_and_keeps_later_sessions(self):
        steam = self.data / "Steam"
        profile = {"apps": {"42": {"Playtime": "120"}}}
        self.write(steam / "userdata/7/config/localconfig.vdf", vdf.dumps({
            "UserLocalConfigStore": {"Software": {"Valve": {"Steam": profile}}}
        }))
        self.write(steam / "logs/gameprocess_log.txt", "".join(
            f"[{day} 10:00:00] AppID 42 adding PID 1\n"
            f"[{day} 10:01:00] AppID 42 adding PID 2\n"
            f"[{day} 10:10:00] Remove 42 from running list\n"
            for day in ("2026-12-05", "2026-12-20")
        ))
        self.write(self.data / "wrapped-games/replay-2026.json", {
            "account": "7", "year": "2026", "games": {"42": {
                "title": "Example", "months": {"2026-12": 3600}, "counts": {"2026-12": 2},
                "marks": [], "first": "", "release": "", "demo": False, "new": False,
            }},
        })
        rows, replay = self.app["steam"](None)
        self.assertEqual(rows[0]["years"], {"2026": 4200})
        self.assertEqual(rows[0]["counts"], {"2026-12": 3})
        self.assertEqual(len(rows[0]["logs"]), 2)
        self.assertNotIn("account", replay["2026"])

    def test_replay_systems(self):
        split = self.app["replay_systems"]
        row = {"stats": {"total_playtime_seconds": 900, "linux_sessions": 1}}
        self.assertEqual(split(row), [900, 0])
        row["stats"]["windows_sessions"] = 1
        self.assertEqual(split(row), [0, 0])
        row["relative_game_stats"] = {
            "linux_playtime_percentagex100": 300,
            "windows_playtime_percentagex100": 500,
            "macos_playtime_percentagex100": 100,
        }
        self.assertEqual(split(row), [300, 500])

    def test_match_allowlist_and_time(self):
        path = self.root / "matches.csv"
        header = "date,seconds,agent,map,result,kills,deaths,assists,player,match_id\n"
        match = "2025-12-31T23:59:00,120,Sage,Bind,victory,12,9,4,private-name,private-id\n"
        self.write(path, header + match)
        result = self.app["valorant"](path)
        self.assertEqual(result["years"], {"2025": 60, "2026": 60})
        self.assertEqual(result["matches"][0]["rank"], "Unknown")
        self.assertNotIn("private-", json.dumps(result))
        self.write(path, header + match * 2)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.app["valorant"](path)

    def test_report_is_private_and_preserves_unrelated_files(self):
        self.write(self.config / "heroic/store/timestamp.json", {"a": {"totalPlayed": 12}})
        self.write(self.config / "heroic/store_cache/gog_library.json", {
            "games": [{"app_name": "a", "title": "One < Two"}],
        })
        target = self.root / self.app["OUTPUT"]
        with patch.object(sys, "argv", [str(SCRIPT), "--dest", str(self.root)]):
            self.app["main"]()
            self.assertEqual(target.stat().st_mode & 0o777, 0o600)
            self.assertIn(r"One \u003c Two", target.read_text(encoding="utf-8"))
            self.write(target, "Keep this")
            with self.assertRaisesRegex(SystemExit, "unrelated"):
                self.app["main"]()
            self.assertEqual(target.read_text(encoding="utf-8"), "Keep this")
