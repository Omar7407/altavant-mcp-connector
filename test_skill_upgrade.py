"""Use fixture digests. No private skill content, accounts or network needed."""
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import connect


class Upgrade(unittest.TestCase):
    def test_only_reviewed_versions(self):
        old, second, new = b"approved v1", b"approved v2", b"approved v3"
        with tempfile.TemporaryDirectory() as d:
            skill = Path(d) / "sales" / "SKILL.md"
            with patch.multiple(connect, SKILL=skill, SHA=hashlib.sha256(new).hexdigest(),
                                V2_SHA=hashlib.sha256(second).hexdigest(),
                                PREVIOUS_SHA=hashlib.sha256(old).hexdigest()):
                connect.install_skill(new)
                self.assertEqual(skill.read_bytes(), new)
                skill.write_bytes(old)
                connect.preflight({})
                self.assertEqual(skill.read_bytes(), old)
                connect.install_skill(new)
                connect.install_skill(new)
                self.assertEqual(skill.read_bytes(), new)
                skill.write_bytes(second)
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
