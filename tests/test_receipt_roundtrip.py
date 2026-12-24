from unittest.mock import patch
from capstand.ledger.receipt import ConvergenceReceipt


def test_missing_simulated_signature_is_bound_to_restored_timestamp():
    with patch("capstand.ledger.receipt.time.time", return_value=10.0):
        original = ConvergenceReceipt("node-a", 7, "root", 5, 12.5)
    saved = original.to_dict()
    del saved["signature"]
    with patch("capstand.ledger.receipt.time.time", return_value=99.0):
        restored = ConvergenceReceipt.from_dict(saved)
    assert restored.timestamp == 10.0
    assert restored.signature == original.signature
    assert restored.signature == restored._generate_simulated_sig()


def test_explicit_signature_is_not_recomputed_on_restore():
    original = ConvergenceReceipt("node-a", 7, "root", 5, 12.5, signature="external")
    assert ConvergenceReceipt.from_dict(original.to_dict()).to_dict() == original.to_dict()
