from __future__ import annotations

import unittest

from rbtree.tree import RBTree
from rbtree.traversal import step_preorder
from viz.ascii import render as render_ascii


class TestViz(unittest.TestCase):
    def test_small_tree_ascii(self):
        t = RBTree()
        for k in [10, 5, 15]:
            t.insert(k)
        s = render_ascii(t, color=False)
        self.assertIn("10", s)
        self.assertIn("5", s)
        self.assertIn("15", s)
        self.assertIn("/", s)
        self.assertIn("\\", s)

    def test_highlight(self):
        t = RBTree()
        for k in [10, 5, 15]:
            t.insert(k)
        gen = step_preorder(t)
        first = next(gen, None)
        self.assertIsNotNone(first)
        s = render_ascii(t, highlight={first}, color=False)  # type: ignore[arg-type]
        self.assertIn("[10]", s)

    def test_multi_digit(self):
        t = RBTree()
        for k in [100, 50, 150, 25, 75, 125, 175]:
            t.insert(k)
        s = render_ascii(t, color=False)
        for k in (100, 50, 150, 25, 75, 125, 175):
            self.assertIn(str(k), s)


if __name__ == "__main__":
    unittest.main()
