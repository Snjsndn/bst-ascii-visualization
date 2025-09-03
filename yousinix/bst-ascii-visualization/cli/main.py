from __future__ import annotations

import argparse
import os
import random
import sys
from typing import Iterable, Optional

from rbtree.tree import RBTree
from rbtree.traversal import (
    inorder as inorder_keys,
    postorder as postorder_keys,
    preorder as preorder_keys,
    step_inorder,
    step_postorder,
    step_preorder,
)
from viz.ascii import render as render_ascii
from viz.step import render_steps
from .parser import Command, parse_command


HELP_TEXT = """
Commands:
  insert <int>         Insert a key
  delete <int>         Delete a key (if present)
  search <int>         Search a key; prints FOUND/NOT FOUND
  print                Render ASCII tree
  export <file>        Export current ASCII rendering to a text file
  inorder              Print inorder traversal keys
  preorder             Print preorder traversal keys
  postorder            Print postorder traversal keys
  step inorder         Step-by-step inorder visualization
  step preorder        Step-by-step preorder visualization
  step postorder       Step-by-step postorder visualization
  min                  Print minimum key
  max                  Print maximum key
  succ <int>           Print successor of key (if any)
  pred <int>           Print predecessor of key (if any)
  height               Print height (nodes)
  size                 Print number of nodes
  rand <n> <min> <max> [seed]   Insert n random integers in [min, max]
  run <file>           Run commands from file (lines starting with # are comments)
  reset                Reset to empty tree
  help                 Show this help
  quit                 Exit
""".strip()


def print_keys(seq: Iterable[int]) -> None:
    print(" ".join(str(x) for x in seq))


def process(tree: RBTree, cmd: Command, *, color: bool, delay_ms: int) -> bool:
    name = cmd.name
    args = cmd.args
    try:
        if name == "insert":
            if len(args) != 1:
                print("Usage: insert <int>")
            else:
                key = int(args[0])
                before = tree.size()
                tree.insert(key)
                if not tree.check_invariants():
                    print("[ERROR] RB invariants violated after insert")
                after = tree.size()
                if after == before:
                    print(f"Duplicate {key} ignored")
        elif name == "delete":
            if len(args) != 1:
                print("Usage: delete <int>")
            else:
                key = int(args[0])
                ok = tree.delete(key)
                if not tree.check_invariants():
                    print("[ERROR] RB invariants violated after delete")
                if not ok:
                    print(f"Key {key} not found")
        elif name == "search":
            if len(args) != 1:
                print("Usage: search <int>")
            else:
                key = int(args[0])
                n = tree.search(key)
                print("FOUND" if n is not None else "NOT FOUND")
        elif name == "print":
            print(render_ascii(tree, color=color))
        elif name == "export":
            if len(args) != 1:
                print("Usage: export <file>")
            else:
                text = render_ascii(tree, color=color)
                with open(args[0], "w", encoding="utf-8") as f:
                    f.write(text + "\n")
                print(f"Exported to {args[0]}")
        elif name == "inorder":
            print_keys(inorder_keys(tree))
        elif name == "preorder":
            print_keys(preorder_keys(tree))
        elif name == "postorder":
            print_keys(postorder_keys(tree))
        elif name == "step":
            if len(args) != 1 or args[0] not in {"inorder", "preorder", "postorder"}:
                print("Usage: step inorder|preorder|postorder")
            else:
                kind = args[0]
                if kind == "inorder":
                    render_steps(step_inorder(tree), delay_ms=delay_ms, color=color)
                elif kind == "preorder":
                    render_steps(step_preorder(tree), delay_ms=delay_ms, color=color)
                else:
                    render_steps(step_postorder(tree), delay_ms=delay_ms, color=color)
        elif name == "min":
            print("None" if tree.is_empty() else tree.min())
        elif name == "max":
            print("None" if tree.is_empty() else tree.max())
        elif name == "succ":
            if len(args) != 1:
                print("Usage: succ <int>")
            else:
                print(tree.successor(int(args[0])))
        elif name == "pred":
            if len(args) != 1:
                print("Usage: pred <int>")
            else:
                print(tree.predecessor(int(args[0])))
        elif name == "height":
            print(tree.height())
        elif name == "size":
            print(tree.size())
        elif name == "rand":
            if len(args) not in (3, 4):
                print("Usage: rand <n> <min> <max> [seed]")
            else:
                n, a, b = int(args[0]), int(args[1]), int(args[2])
                if len(args) == 4:
                    random.seed(int(args[3]))
                if b < a:
                    a, b = b, a
                # Prefer unique sample when possible
                if b - a + 1 >= n:
                    values = random.sample(range(a, b + 1), n)
                else:
                    values = [random.randint(a, b) for _ in range(n)]
                for v in values:
                    tree.insert(v)
                    if not tree.check_invariants():
                        print("[ERROR] RB invariants violated after insert")
                print(f"Inserted {len(values)} keys")
        elif name == "run":
            if len(args) != 1:
                print("Usage: run <file>")
            else:
                path = args[0]
                if not os.path.exists(path):
                    print(f"No such file: {path}")
                else:
                    with open(path, "r", encoding="utf-8") as f:
                        for line in f:
                            c = parse_command(line)
                            if c is None:
                                continue
                            if c.name == "quit":
                                return False
                            if not process(tree, c, color=color, delay_ms=delay_ms):
                                return False
        elif name == "reset":
            tree.root = tree.nil
            tree._size = 0
            print("Tree reset")
        elif name == "help":
            print(HELP_TEXT)
        elif name in {"quit", "exit"}:
            return False
        else:
            print(f"Unknown command: {name}")
    except ValueError:
        print("Invalid numeric value")
    return True


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="rbtviz", add_help=True)
    parser.add_argument("-n", "--no-color", action="store_true", help="Disable ANSI colors")
    parser.add_argument("--delay-ms", type=int, default=300, help="Delay in ms for step mode")
    parsed, unknown = parser.parse_known_args(argv)

    color = not parsed.no_color
    delay_ms = parsed.delay_ms

    tree = RBTree()
    # Interactive REPL
    if unknown:
        # Treat remaining args as immediate command lines (batch)
        cmd = parse_command(" ".join(unknown))
        if cmd:
            process(tree, cmd, color=color, delay_ms=delay_ms)
        return 0

    print("Red-Black Tree CLI. Type 'help' for commands.")
    while True:
        try:
            line = input("> ")
        except EOFError:
            print()
            break
        cmd = parse_command(line)
        if cmd is None:
            continue
        if not process(tree, cmd, color=color, delay_ms=delay_ms):
            break
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
