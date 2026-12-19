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

    def test_finite_threshold_is_unchanged(self):
        self.assertEqual(self.load_threshold("8.5"), 8.5)


if __name__ == "__main__":
    unittest.main()
