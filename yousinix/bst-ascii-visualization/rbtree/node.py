from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Literal, Optional

Color = Literal["R", "B"]


@dataclass
class Node:
    key: Optional[int]
    color: Color
    left: "Node"
    right: "Node"
    parent: "Node"

    NIL: ClassVar["Node"]

    def is_nil(self) -> bool:
        return self is Node.NIL

    @property
    def is_red(self) -> bool:
        return self.color == "R"

    @property
    def is_black(self) -> bool:
        return self.color == "B"

    def __repr__(self) -> str:
        if self is Node.NIL:
            return "NIL"
        return f"Node(key={self.key}, color={'R' if self.is_red else 'B'})"


def _make_nil() -> Node:
    # Create a singleton NIL sentinel: black, self-referential pointers
    n = object.__new__(Node)
    n.key = None
    n.color = "B"  # Black
    n.left = n  # type: ignore[assignment]
    n.right = n  # type: ignore[assignment]
    n.parent = n  # type: ignore[assignment]
    return n  # type: ignore[return-value]


# Initialize the shared NIL sentinel once
Node.NIL = _make_nil()


def new_node(key: int) -> Node:
    n = Node(key=key, color="R", left=Node.NIL, right=Node.NIL, parent=Node.NIL)
    return n
