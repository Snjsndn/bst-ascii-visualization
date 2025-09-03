# Red-Black Tree ASCII Visualizer (Python CLI)

A Python 3.10+ command-line application that builds and visualizes a Red-Black Tree (self-balancing BST) with insertion, deletion, search, traversals, and step-by-step traversal highlighting. No third-party dependencies.

Features
- Red-Black Tree with shared NIL sentinel; canonical invariants maintained
- Operations: insert, delete, search, min, max, successor, predecessor, height, size
- Traversals: inorder, preorder, postorder (generators and step-by-step)
- Visualization: ASCII rendering with optional ANSI colors and highlighting
- CLI: interactive REPL, batch mode from file, random data generation
- Export: save current ASCII rendering to a text file

Install and run
- Python 3.10+ required
- Clone/download this folder, then either:
  - Run interactive REPL:
    python -m cli.main
  - Or install an entry script (optional):
    pip install .
    rbtviz

Global flags
- --no-color to disable ANSI colors
- --delay-ms <int> delay between steps in step mode (default 300)

Example session
```
> insert 10
> insert 5
> insert 15
> print
  _10_
 /    \
 5    15
> inorder
5 10 15
> step preorder --delay-ms 200  # if invoked with global flag
```

Batch file example (examples/sample_ops.txt)
```
# Build tree and demonstrate traversals
insert 10
insert 5
insert 15
insert 1
insert 7
delete 10
print
inorder
step postorder
```
Run a batch file:
```
> run examples/sample_ops.txt
```

Commands
- insert <int>, delete <int>, search <int>
- print, export <file>
- inorder, preorder, postorder
- step inorder|preorder|postorder
- min, max, succ <int>, pred <int>
- height, size
- rand <n> <min> <max> [seed]
- run <file>, reset, help, quit

Implementation notes
- Single shared NIL sentinel (black) for all leaves; root is always black
- Standard CLRS rotations and fix-up logic for insert/delete
- Invariants are verified after every mutation in CLI
- ASCII renderer composes subtrees recursively and supports multi-digit keys; optional ANSI color for red nodes and inverse for highlight

Testing
- tests/test_rbtree.py runs random mixed sequences and checks invariants
- tests/test_viz.py checks rendering presence and highlight behavior

License
MIT
