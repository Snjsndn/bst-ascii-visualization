from __future__ import annotations

from typing import Generator, Iterable

from .node import Node
from .tree import RBTree


def inorder(tree: RBTree) -> Iterable[int]:
    yield from tree.inorder_keys()


def preorder(tree: RBTree) -> Iterable[int]:
    yield from tree.preorder_keys()


def postorder(tree: RBTree) -> Iterable[int]:
    yield from tree.postorder_keys()


# Step-by-step traversal yielding Node visits

def step_inorder(tree: RBTree) -> Generator[Node, None, None]:
    def walk(x: Node):
        if x is tree.nil:
            return
        yield from walk(x.left)
        if x is not tree.nil:
            yield x
        yield from walk(x.right)

    yield from walk(tree.root)


def step_preorder(tree: RBTree) -> Generator[Node, None, None]:
    def walk(x: Node):
        if x is tree.nil:
            return
        if x is not tree.nil:
            yield x
        yield from walk(x.left)
        yield from walk(x.right)

    yield from walk(tree.root)


def step_postorder(tree: RBTree) -> Generator[Node, None, None]:
    def walk(x: Node):
        if x is tree.nil:
            return
        yield from walk(x.left)
        yield from walk(x.right)
        if x is not tree.nil:
            yield x

    yield from walk(tree.root)
