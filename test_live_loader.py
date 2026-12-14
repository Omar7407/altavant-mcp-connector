"""Isolated fixtures. No private guides, credentials or network access."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import hashlib

import connect as c


def release(version, text):
    digest = hashlib.sha256(text.encode()).hexdigest()
    return dict(status="found", revision=version, sha256=digest,
                freshness_check=f"guidance.sales_check.{digest}.1800000000000",
                record=dict(id="guidance.altavant_sales", kind="skill", text=text))


class Session:
    def __init__(self, payload):
        self.payload = payload

    def call(self, name, tool, **args):
        assert (name, tool, args) == (c.KB, "read", {"section_id": self.payload["freshness_check"]})
        return dict(status="current", revision=self.payload["revision"], sha256=self.payload["sha256"])


class LoaderTests(TestCase):
    def test_new_guide_does_not_require_an_installer_release(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)/"skills"/"SKILL.md"
            with patch.object(c, "SKILL", path):
                c.install_skill(c.LOADER)
                for version, text in [("v12", "sample instructions"), ("v13", "newer instructions")]:
                    guide = release(version, text)
                    c.check_live_guide(Session(guide), guide)
                    self.assertEqual(path.read_bytes(), c.LOADER)
                    self.assertNotIn(text.encode(), c.LOADER)
                    self.assertRaises(c.Stop, c.install_skill, text.encode())
                self.assertIn(b"every sales request", c.LOADER)
                self.assertIn(b"Never fall back", c.LOADER)

    def test_recognized_old_release_changes_only_during_install(self):
        old = b"previous standard guide"
        with TemporaryDirectory() as folder:
            path = Path(folder)/"skills"/"SKILL.md"
            path.parent.mkdir()
            path.write_bytes(old)
            prior = {hashlib.sha256(old).hexdigest()}
            with patch.multiple(c, SKILL=path, PRIOR_SKILL_DIGESTS=prior):
                c.preflight({})
                self.assertEqual(path.read_bytes(), old)
                c.install_skill(c.LOADER)
                self.assertEqual(path.read_bytes(), c.LOADER)
                path.write_bytes(b"custom")
                self.assertRaises(c.Stop, c.install_skill, c.LOADER)
                self.assertEqual(path.read_bytes(), b"custom")

    def test_abort_without_good_fresh_read(self):
        a = release("v12", "example")
        for bad in [dict(revision=""), dict(status="missing"), dict(sha256="0"*64),
                    dict(freshness_check="other"), dict(record={}), dict(record=dict(a["record"], text="changed")),
                    dict(record=dict(a["record"], id="unrelated")), dict(record=dict(a["record"], kind="note"))]:
            self.assertRaises(c.Stop, c.check_live_guide, Session(a), {**a, **bad})
        for response in [dict(status="refresh_required"), dict(status="current", revision="v13", sha256=a["sha256"]),
                         dict(status="current", revision="v12", sha256="0"*64)]:
            with patch.object(Session, "call", return_value=response):
                self.assertRaises(c.Stop, c.check_live_guide, Session(a), a)
