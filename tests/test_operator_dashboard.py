"""Exercise both dashboard commands through the installed-layout CLI."""

from pathlib import Path
import subprocess
import sys

import pytest


CLI = Path(__file__).resolve().parents[1] / "bin" / "capstan"


@pytest.mark.parametrize("command", ["top", "tui"])
def test_dashboard_uses_configured_identity_and_labels_example_metrics(tmp_path, command):
    config = tmp_path / "operator.ini"
    config.write_text("[node]\nid = bench-node-19\ncluster = lab-replay\n", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(CLI), "--config", str(config), command],
        cwd=tmp_path, capture_output=True, text=True, timeout=10, check=True,
    )
    assert "Node: bench-node-19" in result.stdout
    assert "Cluster: lab-replay" in result.stdout
    assert "edge-node-01" not in result.stdout
    assert "Example telemetry and consensus data (not live)" in result.stdout
