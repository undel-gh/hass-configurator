"""Bounded negative checks for known historical Emmet core markers, not an absence proof."""
import hashlib
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / "hass_configurator"
ACE = ROOT / "vendor" / "ace"


class EmmetResearchTests(unittest.TestCase):
    def test_adapter_pin_and_known_core_markers(self):
        adapter = (ACE / "ext-emmet.js").read_bytes()
        self.assertEqual(hashlib.sha256(adapter).hexdigest(),
                         "41b098c35e9c658b6e4c7679dcc968cd9db57e66710c1984f9bcabc3cc55facf")
        modules = set(re.findall(rb'ace\.define\(["\x27]([^"\x27]+)', adapter))
        self.assertEqual(modules, {b"ace/ext/emmet", b"ace/snippets"})
        self.assertIn(b"$updateTabstops", adapter)
        self.assertIn(b"script for emmet-core is not loaded", adapter)
        for path in ACE.rglob("*.js"):
            with self.subTest(path=path.relative_to(ACE)):
                data = path.read_bytes()
                self.assertNotRegex(data, rb"\bemmet\.define\s*\(")
                self.assertNotRegex(data, rb"Underscore\.js\s+1\.3\.3\b")
        self.assertFalse(any("emmet" in p.name.lower() and p.name != "ext-emmet.js"
                             for p in ACE.rglob("*") if p.is_file()))

    def test_historical_notice_pin(self):
        data = (ROOT / "third_party/licenses/embedded/emmet-sublime-mit-reference.txt").read_bytes()
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        self.assertEqual(blob, "e94c2b4932850938b9d011bc8ab566ca6f63c2ab")
