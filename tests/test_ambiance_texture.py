"""Independent texture generation and bounded carrier replacement probes."""
import hashlib
import json
import os
from scripts.ambiance_texture_overlay import historical_ambiance, transform_ambiance, verify_delivered
from pathlib import Path
import unittest

from scripts import generate_ambiance_texture as generator
from scripts.research_ambiance_texture import (
    NEW_SHA, GENERATOR_SHA, candidate, verify_texture,
)
from scripts.research_priority_remediation import REGISTER, read_pinned, pngs


class AmbianceTextureTests(unittest.TestCase):
    def test_deterministic_generation(self):
        raw = generator.generate()
        self.assertEqual(raw, generator.generate())
        self.assertEqual(hashlib.sha256(raw).hexdigest(), NEW_SHA)
        self.assertEqual(hashlib.sha256(Path(generator.__file__).read_bytes()).hexdigest(),
                         GENERATOR_SHA)
        self.assertEqual(verify_texture(raw)["size"], 1196)

    def test_tampered_texture_rejected(self):
        raw = generator.generate()
        with self.assertRaisesRegex(ValueError, "texture identity drift"):
            verify_texture(raw[:-1] + bytes([raw[-1] ^ 1]))

    def test_candidate_exact_only_one_payload(self):
        data = read_pinned(json.loads(REGISTER.read_text("utf-8")))
        archive = os.environ.get("HC_ACE_UPSTREAM_ARCHIVE")
        if not archive:
            self.skipTest("Set HC_ACE_UPSTREAM_ARCHIVE to pinned historical archive")
        original = historical_ambiance(archive)
        output, report = candidate(original, generator.generate())
        self.assertEqual(report["syntax"], "node-check-pass")
        self.assertEqual(output, transform_ambiance(original))
        self.assertEqual(output, data["hass_configurator/vendor/ace/theme-ambiance.js"])
        verify_delivered(output)
        self.assertEqual([x[1] for x in pngs(output)][1:],
                         [x[1] for x in pngs(original)][1:])
        self.assertLess(len(output), len(original))
        with self.assertRaisesRegex(ValueError, "baseline carrier drift"):
            candidate(output, generator.generate())
        with self.assertRaisesRegex(ValueError, "baseline carrier drift"):
            candidate(original + b" ", generator.generate())
