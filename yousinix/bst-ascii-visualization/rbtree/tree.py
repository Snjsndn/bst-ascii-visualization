from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Optional, Tuple
import warnings

from .node import Node, new_node


@dataclass
class RBTree:
    root: Node = Node.NIL

    def __post_init__(self) -> None:
        self.nil = Node.NIL
        if self.root is None:
            self.root = self.nil
        self._size = 0

    # ---------- Basic utilities ----------
    def is_empty(self) -> bool:
        return self.root is self.nil

    def size(self) -> int:
        return self._size

    def height(self) -> int:
        def h(x: Node) -> int:
            if x is self.nil:
                return 0
            return 1 + max(h(x.left), h(x.right))

        return h(self.root)

    # ---------- Search & order statistics ----------
    def search(self, key: int) -> Optional[Node]:
        x = self.root
        while x is not self.nil:
            if key == x.key:
                return x
            x = x.left if key < x.key else x.right
        return None

    def min(self) -> Optional[int]:
        x = self._minimum(self.root)
        return None if x is self.nil else int(x.key)  # type: ignore[arg-type]

    def max(self) -> Optional[int]:
        x = self._maximum(self.root)
        return None if x is self.nil else int(x.key)  # type: ignore[arg-type]

    def successor(self, key: int) -> Optional[int]:
        node = self.search(key)
        if node is None:
            return None
        s = self._successor_node(node)
        return None if s is self.nil else int(s.key)  # type: ignore[arg-type]

    def predecessor(self, key: int) -> Optional[int]:
        node = self.search(key)
        if node is None:
            return None
        p = self._predecessor_node(node)
        return None if p is self.nil else int(p.key)  # type: ignore[arg-type]

    # ---------- Insert ----------
    def insert(self, key: int) -> None:
        z = new_node(key)
        # BST insert
        y = self.nil
        x = self.root
        while x is not self.nil:
            y = x
            if z.key == x.key:
                warnings.warn(f"Duplicate key {key} ignored", RuntimeWarning)
                return
            x = x.left if z.key < x.key else x.right
        z.parent = y
        if y is self.nil:
            self.root = z
        elif z.key < y.key:
            y.left = z
        else:
            y.right = z
        z.left = self.nil
        z.right = self.nil
        z.color = "R"
        self._size += 1
        self._insert_fixup(z)

    def _insert_fixup(self, z: Node) -> None:
        while z.parent.color == "R":
            if z.parent is z.parent.parent.left:
                y = z.parent.parent.right  # uncle
                if y.color == "R":
                    z.parent.color = "B"
                    y.color = "B"
                    z.parent.parent.color = "R"
                    z = z.parent.parent
                else:
                    if z is z.parent.right:
                        z = z.parent
                        self._rotate_left(z)
                    z.parent.color = "B"
                    z.parent.parent.color = "R"
                    self._rotate_right(z.parent.parent)
            else:
                y = z.parent.parent.left  # uncle
                if y.color == "R":
                    z.parent.color = "B"
                    y.color = "B"
                    z.parent.parent.color = "R"
                    z = z.parent.parent
                else:
                    if z is z.parent.left:
                        z = z.parent
                        self._rotate_right(z)
                    z.parent.color = "B"
                    z.parent.parent.color = "R"
                    self._rotate_left(z.parent.parent)
        self.root.color = "B"

    # ---------- Delete ----------
    def delete(self, key: int) -> bool:
        z = self.search(key)
        if z is None:
            return False
        y = z
        y_original_color = y.color
        if z.left is self.nil:
            x = z.right
            self._transplant(z, z.right)
        elif z.right is self.nil:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._minimum(z.right)
            y_original_color = y.color
            x = y.right
            if y.parent is z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        self._size -= 1
        if y_original_color == "B":
            self._delete_fixup(x)
        return True

    def _delete_fixup(self, x: Node) -> None:
        while x is not self.root and x.color == "B":
            if x is x.parent.left:
                w = x.parent.right  # sibling
                if w.color == "R":
                    w.color = "B"
                    x.parent.color = "R"
                    self._rotate_left(x.parent)
                    w = x.parent.right
                if w.left.color == "B" and w.right.color == "B":
                    w.color = "R"
                    x = x.parent
                else:
                    if w.right.color == "B":
                        w.left.color = "B"
                        w.color = "R"
                        self._rotate_right(w)
                        w = x.parent.right
                    w.color = x.parent.color
                    x.parent.color = "B"
                    w.right.color = "B"
                    self._rotate_left(x.parent)
                    x = self.root
            else:
                w = x.parent.left
                if w.color == "R":
                    w.color = "B"
                    x.parent.color = "R"
                    self._rotate_right(x.parent)
                    w = x.parent.left
                if w.right.color == "B" and w.left.color == "B":
                    w.color = "R"
                    x = x.parent
                else:
                    if w.left.color == "B":
                        w.right.color = "B"
                        w.color = "R"
                        self._rotate_left(w)
                        w = x.parent.left
                    w.color = x.parent.color
                    x.parent.color = "B"
                    w.left.color = "B"
                    self._rotate_right(x.parent)
                    x = self.root
        x.color = "B"

    # ---------- Rotations and helpers ----------
    def _rotate_left(self, x: Node) -> None:
        y = x.right
        x.right = y.left
        if y.left is not self.nil:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is self.nil:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _rotate_right(self, x: Node) -> None:
        y = x.left
        x.left = y.right
        if y.right is not self.nil:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is self.nil:
            self.root = y
        elif x is x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    def _transplant(self, u: Node, v: Node) -> None:
        if u.parent is self.nil:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent

    def _minimum(self, x: Node) -> Node:
        while x.left is not self.nil:
            x = x.left
        return x

    def _maximum(self, x: Node) -> Node:
        while x.right is not self.nil:
            x = x.right
        return x

    def _successor_node(self, x: Node) -> Node:
        if x.right is not self.nil:
            return self._minimum(x.right)
        y = x.parent
        while y is not self.nil and x is y.right:
            x = y
            y = y.parent
        return y

    def _predecessor_node(self, x: Node) -> Node:
        if x.left is not self.nil:
            return self._maximum(x.left)
        y = x.parent
        while y is not self.nil and x is y.left:
            x = y
            y = y.parent
        return y

    # ---------- Traversal helpers (integer sequences) ----------
    def inorder_keys(self) -> Iterable[int]:
        def walk(x: Node):
            if x is self.nil:
                return
            yield from walk(x.left)
            yield int(x.key)  # type: ignore[arg-type]
            yield from walk(x.right)

        yield from walk(self.root)

    def preorder_keys(self) -> Iterable[int]:
        def walk(x: Node):
            if x is self.nil:
                return
            yield int(x.key)  # type: ignore[arg-type]
            yield from walk(x.left)
            yield from walk(x.right)

        yield from walk(self.root)

    def postorder_keys(self) -> Iterable[int]:
        def walk(x: Node):
            if x is self.nil:
                return
            yield from walk(x.left)
            yield from walk(x.right)
            yield int(x.key)  # type: ignore[arg-type]

        yield from walk(self.root)

    # ---------- Invariant checks ----------
    def check_invariants(self) -> bool:
        if self.root.color != "B":
            return False

        # BST ordering and red property; compute black height counts
        def dfs(x: Node) -> Tuple[bool, int, Optional[int], Optional[int]]:
            # returns (ok, black_height, min_key, max_key)
            if x is self.nil:
                return True, 1, None, None  # NIL contributes 1 black
            ok_l, bh_l, min_l, max_l = dfs(x.left)
            ok_r, bh_r, min_r, max_r = dfs(x.right)
            if not ok_l or not ok_r:
                return False, 0, None, None
            # No red-red violation
            if x.color == "R":
                if x.left.color == "R" or x.right.color == "R":
                    return False, 0, None, None
            # BST ordering
            if x.left is not self.nil and int(x.left.key) >= int(x.key):  # type: ignore[arg-type]
                return False, 0, None, None
            if x.right is not self.nil and int(x.right.key) <= int(x.key):  # type: ignore[arg-type]
                return False, 0, None, None
            if max_l is not None and max_l >= int(x.key):  # type: ignore[arg-type]
                return False, 0, None, None
            if min_r is not None and min_r <= int(x.key):  # type: ignore[arg-type]
                return False, 0, None, None
            # Black height equality
            if bh_l != bh_r:
                return False, 0, None, None
            bh = bh_l + (1 if x.color == "B" else 0)
            # update min/max
            mn = min_l if min_l is not None else int(x.key)  # type: ignore[arg-type]
            mx = max_r if max_r is not None else int(x.key)  # type: ignore[arg-type]
            return True, bh, mn, mx

        ok, _, _, _ = dfs(self.root)
        return ok
