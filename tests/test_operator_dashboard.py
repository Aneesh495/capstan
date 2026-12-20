"""Exercise both dashboard commands through the installed-layout CLI."""

from pathlib import Path
import subprocess
import sys

import pytest


CLI = Path(__file__).resolve().parents[1] / "bin" / "capstan"


def test_cluster_labels_fixed_peer_snapshot_as_simulated(tmp_path):
    config = tmp_path / "operator.ini"
    config.write_text("[node]\nid = bench-node-19\ncluster = lab-replay\n", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(CLI), "--config", str(config), "cluster"],
        cwd=tmp_path, capture_output=True, text=True, timeout=10, check=True,
    )
    assert "lab-replay" in result.stdout
    assert "Simulated peer snapshot (not live)" in result.stdout
    assert "Configured node:    bench-node-19" in result.stdout
    assert "bench-node-19 (LEADER" not in result.stdout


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


@pytest.mark.parametrize("command", ["top", "tui"])
def test_dashboard_frame_aligns_for_long_inventory_names(tmp_path, command):
    node = "nightly-warehouse-reconciliation-audit-node-042"
    cluster = "central-inventory-reconciliation-and-audit"
    config = tmp_path / "operator.ini"
    config.write_text(f"[node]\nid = {node}\ncluster = {cluster}\n", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(CLI), "--config", str(config), command],
        cwd=tmp_path, capture_output=True, text=True, timeout=10, check=True,
    )
    lines = result.stdout.splitlines()
    frame = [line for line in lines if line.startswith(("+", "|"))]
    assert len(frame) >= 10
    assert f"Node: {node}" in result.stdout
    assert f"Cluster: {cluster}" in result.stdout
    assert {len(line) for line in frame} == {len(frame[0])}
    assert all(line.endswith(line[0]) for line in frame)
