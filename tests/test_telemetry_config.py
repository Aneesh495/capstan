"""Validate telemetry thresholds before starting the daemon."""

from pathlib import Path
import tempfile
import unittest

from capstand.config import CapstanConfig


class TelemetryConfigTest(unittest.TestCase):
    def load_threshold(self, value):
        with tempfile.TemporaryDirectory() as directory:
            settings = Path(directory) / "capstan.ini"
            settings.write_text(
                f"[telemetry]\ndrift_threshold_percent = {value}\n", encoding="utf-8"
            )
            return CapstanConfig.from_file(settings).drift_threshold_percent

    def test_nonfinite_thresholds_fail_during_configuration(self):
        for value in ("nan", "inf", "-inf"):
            with self.subTest(value=value), self.assertRaisesRegex(
                ValueError, "drift_threshold_percent must be finite"
            ):
                self.load_threshold(value)

    def test_out_of_range_thresholds_are_rejected(self):
        for value in ("-5", "0", "0.09", "100.01"):
            with self.subTest(value=value), self.assertRaisesRegex(
                ValueError, "drift_threshold_percent must be between"
            ):
                self.load_threshold(value)

    def test_documented_threshold_endpoints_are_allowed(self):
        self.assertEqual(self.load_threshold("0.1"), 0.1)
        self.assertEqual(self.load_threshold("100"), 100.0)

    def test_finite_threshold_is_unchanged(self):
        self.assertEqual(self.load_threshold("8.5"), 8.5)


if __name__ == "__main__":
    unittest.main()
