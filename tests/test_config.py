"""
Tests for Capstan Configuration Loader.
"""

import os
import tempfile
from capstand.config import CapstanConfig

def test_default_config():
    cfg = CapstanConfig()
    assert cfg.node_id == "edge-node-01"
    assert cfg.cluster_name == "edge-mesh-alpha"
    assert cfg.convergence_interval_sec == 10
    assert cfg.enable_ebpf is True

def test_config_from_file():
    content = """
[node]
id = edge-test-node
cluster = test-cluster
role = compute_worker

[engine]
convergence_interval_sec = 25
log_level = debug

[telemetry]
enable_ebpf = false
drift_threshold_percent = 8.5
"""
    with tempfile.NamedTemporaryFile("w", delete=False) as f:
        f.write(content)
        f_path = f.name

    try:
        cfg = CapstanConfig.from_file(f_path)
        assert cfg.node_id == "edge-test-node"
        assert cfg.cluster_name == "test-cluster"
        assert cfg.role == "compute_worker"
        assert cfg.convergence_interval_sec == 25
        assert cfg.log_level == "debug"
        assert cfg.enable_ebpf is False
        assert cfg.drift_threshold_percent == 8.5
    finally:
        os.remove(f_path)


def test_storage_paths_preserve_literal_percent_characters(tmp_path):
    settings = tmp_path / "capstan.ini"
    settings.write_text(
        "[storage]\ndata_dir = /Volumes/100% full\nledger_dir = /var/lib/%(node)s/ledger\n",
        encoding="utf-8",
    )
    config = CapstanConfig.from_file(settings)
    assert config.data_dir == "/Volumes/100% full"
    assert config.ledger_dir == "/var/lib/%(node)s/ledger"


def test_existing_non_file_config_does_not_silently_load_defaults(tmp_path):
    import pytest

    settings = tmp_path / "capstan.ini"
    settings.mkdir()
    with pytest.raises(IsADirectoryError):
        CapstanConfig.from_file(settings)


def test_absent_default_config_still_uses_builtin_settings(tmp_path):
    assert CapstanConfig.from_file(tmp_path / "absent.ini") == CapstanConfig()
