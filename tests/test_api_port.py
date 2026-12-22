"""Match the Python reader's API port bounds to the catalog schema."""
from pathlib import Path
import tempfile
import unittest

from capstand.config import CapstanConfig


class ApiPortTests(unittest.TestCase):
    def test_bounds_match_stdlib_port(self):
        with tempfile.TemporaryDirectory() as name:
            path = Path(name) / "capstan.ini"
            for port in (-1, 65536, 999999):
                with self.subTest(port=port):
                    path.write_text(f"[engine]\napi_port = {port}\n")
                    with self.assertRaisesRegex(ValueError, "engine.api_port"):
                        CapstanConfig.from_file(path)
            for port in (0, 1, 8443, 65535):
                path.write_text(f"[engine]\napi_port = {port}\n")
                self.assertEqual(CapstanConfig.from_file(path).api_port, port)
