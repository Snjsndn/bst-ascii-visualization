from __future__ import annotations

import random
import unittest

from rbtree.tree import RBTree


class TestRBTree(unittest.TestCase):
    def test_basic_insert_search_delete(self):
        t = RBTree()
        keys = [10, 5, 15, 2, 7, 12, 20]
        for k in keys:
            t.insert(k)
            self.assertTrue(t.check_invariants())
        for k in keys:
            self.assertIsNotNone(t.search(k))
        self.assertEqual(t.min(), 2)
        self.assertEqual(t.max(), 20)
        self.assertEqual(list(t.inorder_keys()), sorted(keys))
        # Delete a middle key
        self.assertTrue(t.delete(10))
        self.assertTrue(t.check_invariants())
        self.assertIsNone(t.search(10))

    def test_successor_predecessor(self):
        t = RBTree()
        for k in [10, 5, 15, 1, 7, 12, 20]:
            t.insert(k)
        self.assertEqual(t.successor(7), 10)
        self.assertEqual(t.predecessor(7), 5)
        self.assertIsNone(t.successor(20))
        self.assertIsNone(t.predecessor(1))

    def test_random_operations_invariants(self):
        t = RBTree()
        rng = random.Random(12345)
        ops = 1000
        present = set()
        for _ in range(ops):
            if rng.random() < 0.6:
                # insert
                k = rng.randint(0, 200)
                before = t.size()
                t.insert(k)
                if k not in present:
                    present.add(k)
                self.assertTrue(t.check_invariants())
            else:
                # delete
                if present and rng.random() < 0.7:
                    k = rng.choice(tuple(present))
                else:
                    k = rng.randint(0, 200)
                ok = t.delete(k)
                if ok and k in present:
                    present.remove(k)
                self.assertTrue(t.check_invariants())
        # final traversal equals sorted present
        self.assertEqual(list(t.inorder_keys()), sorted(present))


if __name__ == "__main__":
    unittest.main()
