"""Convergence intervals must be positive, whether set in the config or on the command line."""

from pathlib import Path
import subprocess
import sys

import pytest

from capstand.config import CapstanConfig

ROOT = Path(__file__).resolve().parents[1]


def write_config(tmp_path, value):
    config = tmp_path / "capstand.conf"
    config.write_text(f"[engine]\nconvergence_interval_sec = {value}\n", encoding="utf-8")
    return config


@pytest.mark.parametrize("value", [0, -5])
def test_config_rejects_nonpositive_convergence_interval(tmp_path, value):
    with pytest.raises(ValueError, match="convergence_interval_sec must be at least 1"):
        CapstanConfig.from_file(write_config(tmp_path, value))


def test_config_keeps_positive_convergence_interval(tmp_path):
    assert CapstanConfig.from_file(write_config(tmp_path, 25)).convergence_interval_sec == 25


@pytest.mark.parametrize("value", ["0", "-1"])
def test_daemon_rejects_nonpositive_interval_option(value):
    result = subprocess.run(
        [sys.executable, str(ROOT / "bin" / "capstand"), "--interval", value, "--dry-run"],
        capture_output=True, text=True, timeout=10,
    )
    assert result.returncode == 2
    assert result.stderr.strip() == "capstand: --interval must be at least 1 second"
    assert "Traceback" not in result.stderr


def test_daemon_applies_positive_interval_option():
    result = subprocess.run(
        [sys.executable, str(ROOT / "bin" / "capstand"), "--interval", "5", "--dry-run"],
        capture_output=True, text=True, timeout=10,
    )
    assert result.returncode == 0
    assert "configured for 5 seconds" in result.stderr + result.stdout


def test_daemon_without_interval_option_keeps_configured_cycle():
    result = subprocess.run(
        [sys.executable, str(ROOT / "bin" / "capstand"), "--dry-run"],
        capture_output=True, text=True, timeout=10,
    )
    assert result.returncode == 0
    assert "configured for 10 seconds" in result.stderr + result.stdout
