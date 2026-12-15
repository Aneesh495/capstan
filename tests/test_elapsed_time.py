from unittest.mock import patch

from capstand.engine.loop import ConvergenceEngine
from capstand.telemetry.monitor import TelemetryMonitor


def test_sample_interval_uses_monotonic_time_but_timestamp_uses_wall_clock():
    with patch("capstand.telemetry.monitor.time.monotonic", side_effect=[2.0, 2.125]), \
         patch("capstand.telemetry.monitor.time.time", return_value=100.0) as wall:
        monitor = TelemetryMonitor()
        wall.return_value = 20.0
        sample = monitor.sample_system_metrics()
    assert sample["timestamp"] == 20.0
    assert sample["sample_interval_ms"] == 125.0


def test_convergence_duration_does_not_run_backward_with_wall_clock():
    engine = ConvergenceEngine()
    with patch.object(engine.telemetry, "sample_system_metrics"), \
         patch("capstand.engine.loop.time.time", side_effect=[100.0, 20.0, 20.0]), \
         patch("capstand.engine.loop.time.monotonic", side_effect=[5.0, 5.25]):
        receipt = engine.execute_convergence_cycle()
    assert receipt.duration_ms == 250.0
