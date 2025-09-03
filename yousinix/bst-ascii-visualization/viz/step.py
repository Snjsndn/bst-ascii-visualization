from __future__ import annotations

import sys
import time
from typing import Generator, Iterable, Optional

from rbtree.node import Node
from rbtree.tree import RBTree
from .ascii import render as render_ascii


def _root_of(n: Node) -> Node:
    x = n
    while x.parent is not Node.NIL:
        x = x.parent
    return x


def clear_terminal() -> None:
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def render_steps(step_generator: Iterable[Node], delay_ms: int = 300, color: bool = True, clear_between: bool = True) -> None:
    for node in step_generator:
        if clear_between:
            clear_terminal()
        root = _root_of(node)
        t = RBTree(root=root)
        print(render_ascii(t, highlight={node}, color=color))
        time.sleep(max(0, delay_ms) / 1000.0)
