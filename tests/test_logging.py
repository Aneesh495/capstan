"""Structured logs retain creation time across delayed formatting."""
import json
import logging

from capstand.logging import JsonFormatter


def test_json_formatter_uses_record_creation_time():
    record = logging.LogRecord("capstan.test", logging.INFO, __file__, 1, "ready", (), None)
    record.created = 946684800.0
    formatter = JsonFormatter()
    data = json.loads(formatter.format(record))
    assert data["timestamp"] == "2000-01-01T00:00:00Z"
    assert data["message"] == "ready"
    assert data["logger"] == "capstan.test"
    assert json.loads(formatter.format(record)) == data
