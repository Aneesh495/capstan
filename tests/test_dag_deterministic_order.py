import unittest
from capstand.compiler.dag import DependencyDAG, CycleError


class DeterministicDAGTests(unittest.TestCase):
    def test_canonical_ready_order_for_broad_fanout(self):
        dag = DependencyDAG()
        for i in reversed(range(2500)):
            dag.add_dependency("root", f"node-{i:04d}")
        self.assertEqual(dag.topological_sort(), ["root"] + [f"node-{i:04d}" for i in range(2500)])
        self.assertEqual(dag.topological_sort(), ["root"] + [f"node-{i:04d}" for i in range(2500)])

    def test_cycle_remainder_diagnostic_is_ordered_and_repeatable(self):
        dag = DependencyDAG()
        dag.add_dependency("z", "a")
        dag.add_dependency("a", "z")
        dag.add_dependency("z", "m")
        dag.add_node("independent")
        for _ in range(2):
            with self.assertRaises(CycleError) as ctx:
                dag.topological_sort()
            self.assertEqual(str(ctx.exception), "Dependency cycle detected among resources: ['a', 'm', 'z']")
