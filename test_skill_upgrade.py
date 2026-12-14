"""Use fixture digests. No private skill content, accounts or network needed."""
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import connect


class Upgrade(unittest.TestCase):
    def test_only_reviewed_versions(self):
        old, second, third, fourth, new = (f"approved v{i}".encode() for i in range(1, 6))
        with tempfile.TemporaryDirectory() as d:
            skill = Path(d) / "sales" / "SKILL.md"
            with patch.multiple(connect, SKILL=skill, SHA=hashlib.sha256(new).hexdigest(),
                                PRIOR_SKILL_DIGESTS=frozenset(hashlib.sha256(v).hexdigest()
                                                              for v in (old, second, third, fourth))):
                connect.install_skill(new)
                self.assertEqual(skill.read_bytes(), new)
                for previous in (old, second, third, fourth):
                    skill.write_bytes(previous)
                    connect.preflight({})
                    self.assertEqual(skill.read_bytes(), previous)
                    self.assertRaises(connect.Stop, connect.install_skill, previous)
                    connect.install_skill(new)
                    connect.install_skill(new)
                    self.assertEqual(skill.read_bytes(), new)
                skill.write_bytes(b"custom")
                self.assertRaises(connect.Stop, connect.install_skill, new)
                self.assertRaises(connect.Stop, connect.install_skill, b"unknown")
                self.assertEqual(skill.read_bytes(), b"custom")
                if hasattr(Path, "symlink_to"):
                    dest = Path(d) / "target"
                    dest.write_bytes(old)
                    skill.unlink()
                    try:
                        skill.symlink_to(dest)
                    except OSError:
                        self.skipTest("Symlink creation unavailable")
                    self.assertRaises(connect.Stop, connect.install_skill, new)
                    self.assertEqual(dest.read_bytes(), old)
