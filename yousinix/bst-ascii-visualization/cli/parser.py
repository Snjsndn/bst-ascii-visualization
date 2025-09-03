from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Tuple


@dataclass
class Command:
    name: str
    args: List[str]


def parse_command(line: str) -> Optional[Command]:
    s = line.strip()
    if not s or s.startswith("#"):
        return None
    parts = s.split()
    name = parts[0].lower()
    args = parts[1:]
    # Accept aliases
    if name == "load":
        name = "run"
    return Command(name=name, args=args)
