"""Tests for StealthNav fingerprint collector."""

import os
import platform
import sys
import unittest
from unittest.mock import patch

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from stealthnav.collector import FingerprintCollector, FingerprintData
from stealthnav.scorer import ScoringEngine


class TestFingerprintCollector(unittest.TestCase):
    """Test cases for FingerprintCollector."""

    def setUp(self):
        """Set up test fixtures."""
        self.collector = FingerprintCollector()

    def test_collect_all_returns_fingerprint_data(self):
        """Test that collect_all returns a FingerprintData instance."""
        result = self.collector.collect_all()
        self.assertIsInstance(result, FingerprintData)

    def test_collect_system_info(self):
        """Test system info collection."""
        self.collector._collect_system_info()
        fp = self.collector._fingerprint
        self.assertNotEqual(fp.os_info, "")
        self.assertNotEqual(fp.python_version, "")
        self.assertNotEqual(fp.cpu_arch, "")

    def test_collect_platform_info(self):
        """Test platform info collection."""
        self.collector._collect_platform_info()
        fp = self.collector._fingerprint
        self.assertNotEqual(fp.platform, "")
        self.assertNotEqual(fp.user_agent, "")
        self.assertIn("StealthNav", fp.user_agent)

    def test_collect_display_info(self):
        """Test display info collection."""
        self.collector._collect_display_info()
        fp = self.collector._fingerprint
        self.assertNotEqual(fp.screen_resolution, "")
        self.assertGreater(fp.color_depth, 0)

    def test_collect_locale_info(self):
        """Test locale info collection."""
        self.collector._collect_locale_info()
        fp = self.collector._fingerprint
        self.assertNotEqual(fp.language, "")
        self.assertIsInstance(fp.languages, list)
        self.assertGreater(len(fp.languages), 0)

    def test_collect_hardware_info(self):
        """Test hardware info collection."""
        self.collector._collect_hardware_info()
        fp = self.collector._fingerprint
        self.assertGreaterEqual(fp.hardware_concurrency, 0)

    def test_collect_canvas_fingerprint(self):
        """Test canvas fingerprint generation."""
        self.collector._collect_platform_info()
        self.collector._collect_canvas_fingerprint()
        fp = self.collector._fingerprint
        self.assertNotEqual(fp.canvas_hash, "")
        self.assertEqual(len(fp.canvas_hash), 16)

    def test_collect_webgl_info(self):
        """Test WebGL info collection."""
        self.collector._collect_webgl_info()
        fp = self.collector._fingerprint
        self.assertNotEqual(fp.webgl_vendor, "")
        self.assertNotEqual(fp.webgl_renderer, "")
        self.assertNotEqual(fp.webgl_version, "")
        self.assertGreater(len(fp.webgl_extensions), 0)

    def test_collect_audio_fingerprint(self):
        """Test audio fingerprint generation."""
        self.collector._collect_system_info()
        self.collector._collect_audio_fingerprint()
        fp = self.collector._fingerprint
        self.assertNotEqual(fp.audio_hash, "")
        self.assertEqual(len(fp.audio_hash), 16)

    def test_collect_font_info(self):
        """Test font detection."""
        self.collector._collect_font_info()
        fp = self.collector._fingerprint
        self.assertIsInstance(fp.fonts_detected, list)

    def test_collect_plugin_info(self):
        """Test plugin info collection."""
        self.collector._collect_plugin_info()
        fp = self.collector._fingerprint
        self.assertIsInstance(fp.plugins, list)

    def test_collect_privacy_info(self):
        """Test privacy info collection."""
        self.collector._collect_privacy_info()
        fp = self.collector._fingerprint
        self.assertIsInstance(fp.cookies_enabled, bool)
        self.assertIsInstance(fp.local_storage, bool)

    def test_collect_math_fingerprint(self):
        """Test math fingerprint collection."""
        self.collector._collect_math_fingerprint()
        fp = self.collector._fingerprint
        self.assertIsInstance(fp.math_constants, dict)
        self.assertGreater(len(fp.math_constants), 0)

    def test_collect_error_fingerprint(self):
        """Test error fingerprint collection."""
        self.collector._collect_error_fingerprint()
        fp = self.collector._fingerprint
        self.assertIsInstance(fp.error_messages, dict)
        self.assertGreater(len(fp.error_messages), 0)

    def test_fingerprint_data_to_dict(self):
        """Test FingerprintData serialization."""
        fp = FingerprintData()
        fp.user_agent = "test"
        d = fp.to_dict()
        self.assertIsInstance(d, dict)
        self.assertEqual(d["user_agent"], "test")

    def test_fingerprint_data_to_json(self):
        """Test FingerprintData JSON serialization."""
        fp = FingerprintData()
        fp.user_agent = "test"
        j = fp.to_json()
        self.assertIsInstance(j, str)
        self.assertIn("test", j)

    def test_canvas_hash_deterministic(self):
        """Test that canvas hash is deterministic for same inputs."""
        self.collector._collect_platform_info()
        self.collector._collect_display_info()
        self.collector._collect_locale_info()
        self.collector._collect_hardware_info()
        self.collector._collect_canvas_fingerprint()
        hash1 = self.collector._fingerprint.canvas_hash

        collector2 = FingerprintCollector()
        collector2._collect_platform_info()
        collector2._collect_display_info()
        collector2._collect_locale_info()
        collector2._collect_hardware_info()
        collector2._collect_canvas_fingerprint()
        hash2 = collector2._fingerprint.canvas_hash

        self.assertEqual(hash1, hash2)


class TestScoringEngine(unittest.TestCase):
    """Test cases for ScoringEngine."""

    def setUp(self):
        """Set up test fixtures."""
        self.engine = ScoringEngine()
        self.collector = FingerprintCollector()
        self.fingerprint = self.collector.collect_all()

    def test_score_returns_fingerprint_score(self):
        """Test that score returns a FingerprintScore instance."""
        from stealthnav.scorer import FingerprintScore
        result = self.engine.score(self.fingerprint)
        self.assertIsInstance(result, FingerprintScore)

    def test_score_has_total_entropy(self):
        """Test that score has total entropy."""
        result = self.engine.score(self.fingerprint)
        self.assertGreater(result.total_entropy_bits, 0)

    def test_score_has_uniqueness(self):
        """Test that score has uniqueness percentage."""
        result = self.engine.score(self.fingerprint)
        self.assertGreater(result.uniqueness_percent, 0)
        self.assertLessEqual(result.uniqueness_percent, 100)

    def test_score_has_risk_level(self):
        """Test that score has a valid risk level."""
        result = self.engine.score(self.fingerprint)
        self.assertIn(result.risk_level, ["low", "medium", "high", "critical"])

    def test_score_has_signal_scores(self):
        """Test that score has signal scores."""
        result = self.engine.score(self.fingerprint)
        self.assertGreater(len(result.signal_scores), 0)

    def test_score_has_recommendations(self):
        """Test that score has recommendations."""
        result = self.engine.score(self.fingerprint)
        self.assertGreater(len(result.recommendations), 0)

    def test_score_has_summary(self):
        """Test that score has a summary."""
        result = self.engine.score(self.fingerprint)
        self.assertNotEqual(result.summary, "")

    def test_score_to_dict(self):
        """Test score serialization to dict."""
        result = self.engine.score(self.fingerprint)
        d = result.to_dict()
        self.assertIsInstance(d, dict)
        self.assertIn("total_entropy_bits", d)
        self.assertIn("uniqueness_percent", d)
        self.assertIn("risk_level", d)

    def test_score_to_json(self):
        """Test score serialization to JSON."""
        result = self.engine.score(self.fingerprint)
        j = result.to_json()
        self.assertIsInstance(j, str)
        self.assertIn("risk_level", j)

    def test_risk_level_thresholds(self):
        """Test risk level assignment."""
        # Test with empty fingerprint
        empty_fp = FingerprintData()
        result = self.engine.score(empty_fp)
        self.assertIn(result.risk_level, ["low", "medium", "high", "critical"])


class TestReportGenerator(unittest.TestCase):
    """Test cases for ReportGenerator."""

    def setUp(self):
        """Set up test fixtures."""
        from stealthnav.reporter import ReportGenerator
        self.collector = FingerprintCollector()
        self.fingerprint = self.collector.collect_all()
        self.engine = ScoringEngine()
        self.score = self.engine.score(self.fingerprint)
        self.generator = ReportGenerator()

    def test_generate_json(self):
        """Test JSON report generation."""
        import json
        report = self.generator.generate_json(self.fingerprint, self.score)
        data = json.loads(report)
        self.assertIn("report_id", data)
        self.assertIn("fingerprint", data)
        self.assertIn("score", data)

    def test_generate_markdown(self):
        """Test Markdown report generation."""
        report = self.generator.generate_markdown(self.fingerprint, self.score)
        self.assertIn("#", report)
        self.assertIn("StealthNav", report)

    def test_generate_html(self):
        """Test HTML report generation."""
        report = self.generator.generate_html(self.fingerprint, self.score)
        self.assertIn("<html", report)
        self.assertIn("</html>", report)
        self.assertIn("StealthNav", report)

    def test_generate_text(self):
        """Test text report generation."""
        report = self.generator.generate_text(self.fingerprint, self.score)
        self.assertIn("StealthNav", report)
        self.assertIn("Fingerprint", report)


if __name__ == "__main__":
    unittest.main()
