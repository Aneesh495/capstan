import unittest
from capstand.ledger.merkle import MerkleStateTree


class ProofInputTests(unittest.TestCase):
    def test_rejects_invalid_proof_direction(self):
        tree = MerkleStateTree(["a", "b", "c"])
        proof = tree.generate_proof(1)
        self.assertEqual(proof[0][1], "L")
        self.assertTrue(tree.verify_proof("b", proof, tree.root_hash))
        for invalid in ("", "left", "?", None):
            with self.subTest(direction=invalid):
                changed = [(proof[0][0], invalid), *proof[1:]]
                self.assertFalse(tree.verify_proof("b", changed, tree.root_hash))

    def test_all_odd_tree_leaves_still_verify(self):
        tree = MerkleStateTree(["a", "b", "c"])
        for index, leaf in enumerate(tree.raw_leaves):
            self.assertTrue(tree.verify_proof(leaf, tree.generate_proof(index), tree.root_hash))
