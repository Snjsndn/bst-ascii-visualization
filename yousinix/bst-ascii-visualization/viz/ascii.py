from __future__ import annotations

import re
from typing import Iterable, List, Optional, Sequence, Set, Tuple, Union

from rbtree.node import Node
from rbtree.tree import RBTree

ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")


def _visible_len(s: str) -> int:
    return len(ANSI_RE.sub("", s))


def _pad_visible(s: str, width: int) -> str:
    pad = width - _visible_len(s)
    if pad > 0:
        return s + " " * pad
    return s


def _colorize(label: str, node: Node, highlight: bool, color: bool) -> str:
    if not color:
        if highlight:
            return f"[{label}]"
        return label
    # Color + optional highlight (use inverse video for highlight)
    red = "\x1b[31m"
    reset = "\x1b[0m"
    inv = "\x1b[7m"
    s = label
    if node.is_red:
        s = f"{red}{label}{reset}"
    if highlight:
        s = f"{inv}{s}{reset}"
    return s


def _label(node: Node, highlight_keys: Set[int], highlight_nodes: Set[Node], color: bool) -> Tuple[str, int]:
    raw = "NIL" if node is Node.NIL else str(int(node.key))  # type: ignore[arg-type]
    hl = (node not in (None, Node.NIL) and (node in highlight_nodes or (node.key is not None and int(node.key) in highlight_keys)))
    styled = _colorize(raw, node, hl, color) if node is not Node.NIL else raw
    return styled, len(raw)


# Core algorithm adapted to support ANSI strings by tracking visible widths

def _display_aux(node: Node, highlight_keys: Set[int], highlight_nodes: Set[Node], color: bool) -> Tuple[List[str], int, int, int]:
    if node is Node.NIL:
        return ["NIL"], 3, 1, 1

    label, lab_w = _label(node, highlight_keys, highlight_nodes, color)

    # No child.
    if node.left is Node.NIL and node.right is Node.NIL:
        return [label], lab_w, 1, lab_w // 2

    # Only left child.
    if node.right is Node.NIL:
        left_lines, n, p, x = _display_aux(node.left, highlight_keys, highlight_nodes, color)
        # first line: left branch to label
        first = " " * (x + 1) + "_" * (n - x - 1) + label
        second = " " * x + "/" + " " * (n - x - 1 + lab_w)
        # pad left subtree lines to width n
        left_lines = [ln if _visible_len(ln) == n else _pad_visible(ln, n) for ln in left_lines]
        shifted = [ln + " " * lab_w for ln in left_lines]
        return [first, second] + shifted, n + lab_w, p + 2, (n + lab_w) // 2

    # Only right child.
    if node.left is Node.NIL:
        right_lines, n, p, x = _display_aux(node.right, highlight_keys, highlight_nodes, color)
        first = label + "_" * x + " " * (n - x)
        second = " " * (lab_w + x) + "\\" + " " * (n - x - 1)
        right_lines = [ln if _visible_len(ln) == n else _pad_visible(ln, n) for ln in right_lines]
        shifted = [" " * lab_w + ln for ln in right_lines]
        return [first, second] + shifted, lab_w + n, p + 2, lab_w // 2

    # Two children.
    left_lines, n, p, x = _display_aux(node.left, highlight_keys, highlight_nodes, color)
    right_lines, m, q, y = _display_aux(node.right, highlight_keys, highlight_nodes, color)
    first = " " * (x + 1) + "_" * (n - x - 1) + label + "_" * y + " " * (m - y)
    second = " " * x + "/" + " " * (n - x - 1 + lab_w + y) + "\\" + " " * (m - y - 1)
    # Adjust line heights
    if p < q:
        left_lines += [" " * n] * (q - p)
    elif q < p:
        right_lines += [" " * m] * (p - q)
    # Pad each line to width
    left_lines = [ln if _visible_len(ln) == n else _pad_visible(ln, n) for ln in left_lines]
    right_lines = [ln if _visible_len(ln) == m else _pad_visible(ln, m) for ln in right_lines]
    zipped = [l + " " * lab_w + r for l, r in zip(left_lines, right_lines)]
    return [first, second] + zipped, n + m + lab_w, max(p, q) + 2, (n + lab_w) // 2


def render(tree: RBTree, highlight: Optional[Union[Set[int], Set[Node]]] = None, color: bool = True) -> str:
    highlight_keys: Set[int] = set()
    highlight_nodes: Set[Node] = set()
    if highlight:
        # Detect element type
        any_item = next(iter(highlight))
        if isinstance(any_item, Node):
            highlight_nodes = set(highlight)  # type: ignore[arg-type]
        else:
            highlight_keys = {int(k) for k in highlight}  # type: ignore[arg-type]
    lines, _, _, _ = _display_aux(tree.root, highlight_keys, highlight_nodes, color)
    return "\n".join(lines)
