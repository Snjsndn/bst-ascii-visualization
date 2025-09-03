# Red-Black Tree CLI & ASCII Visualization — Report

Team
- Deep – 240170146013
- Dhruv – 240170146015
- Nirmal – 240170146016
- Jay – 240170146055

## 1. Problem statement analysis
Implement a robust command-line tool to build, query, and visualize a self-balancing Binary Search Tree. The tool must support interactive use, batch scripts, and animated step-by-step traversal highlighting in a terminal-only environment without external dependencies. Reliability is critical: all Red-Black Tree invariants must hold after arbitrary sequences of insertions and deletions.

## 2. Data structure exploration
- BST: Simple but may degrade to O(n) operations in worst-case insertion order.
- AVL: Strict balancing (height difference ≤ 1) yields fast lookups but more rotations and complicated deletion.
- Red-Black Tree (RBT): Looser balancing using node colors with guarantees:
  - Root and NIL leaves are black
  - No red-red parent/child
  - Every root→NIL path has the same number of black nodes (black height)
  Provides O(log n) search, insertion, and deletion with simpler rotations than AVL deletion. This project adopts RBT.

## 3. Design of proposed solution
- Core package `rbtree/` with a single shared NIL sentinel node for all leaves
- `RBTree` exposes operations: insert, delete, search, min/max, successor/predecessor, height, size, and `check_invariants`
- Traversals in `rbtree/traversal.py` provide both key generators and step-wise node generators for visualization
- ASCII renderer in `viz/ascii.py` composes subtrees recursively, handles multi-digit keys, supports ANSI color and highlighting
- Step visualization in `viz/step.py` re-renders after each node visit with a configurable delay
- CLI `cli/main.py` supplies REPL, batch file execution, random data generation, and export to text

## 4. Algorithms (pseudocode)
Rotations (left):
```
rotate_left(x):
  y = x.right
  x.right = y.left
  if y.left != NIL: y.left.parent = x
  y.parent = x.parent
  if x.parent == NIL: root = y
  else if x == x.parent.left: x.parent.left = y
  else: x.parent.right = y
  y.left = x
  x.parent = y
```

Insertion with fix-up:
```
insert(z): BST insert as red
while z.parent is red:
  if z.parent is left child:
    y = uncle (grandparent.right)
    if y is red: recolor parent, uncle, grandparent; z = grandparent
    else:
      if z is right child: z = parent; rotate_left(z)
      recolor parent, grandparent; rotate_right(grandparent)
  else: (mirror image)
root.color = black
```

Deletion with fix-up (CLRS cases):
```
if z has < 2 children: splice z; x = child (possibly NIL)
else: y = successor(z); move y into z's position; x = y.right
if y.original_color was black: fix double-black at x
while x != root and x is black:
  if x is left child:
    w = sibling (parent.right)
    if w is red: rotate_left(parent) after recolors; w = parent.right
    if w.left, w.right are black: w.color=red; x=parent
    else:
      if w.right is black: rotate_right(w) after recolors; w = parent.right
      rotate_left(parent) after recolors; x = root
  else: (mirror image)
x.color = black
```

Traversals: standard recursive inorder, preorder, postorder; step-variants yield each visited node.

ASCII layout: recursively return (lines, width, height, root_pos) for each subtree; merge child blocks with connectors `/` and `\\` and use underscores to indicate branches; use visible string width to align colored labels.

## 5. Implementation details
- `Node`: dataclass with `key`, `color` in {R,B}, `left/right/parent` references; one global `NIL` singleton (black) whose pointers reference itself.
- `RBTree`: stores `root`, `nil` (alias of Node.NIL), and `_size`. Public API matches the spec. Invariants validated via `check_invariants` (root black; no red-red; equal black-height on all root→NIL paths; BST ordering).
- Traversals: both integer-key iterators and step generators yielding `Node` objects for highlighting.
- Renderer: strings built with ANSI optionally; highlighting via inverse video (color) or brackets (no color). Multi-digit keys supported by tracking visible width and padding lines accordingly.
- CLI: argparse for global flags, then a small parser for per-line commands. After every mutation, invariants are checked and errors are reported.

## 6. Results
- Correctness: random sequences (1000 ops) maintain RBT invariants in tests.
- Usability: REPL, batch files, and random generation make it easy to demo and test.
- Visualization: clear ASCII, multi-digit handling, connectors, highlighting during step traversals.

## 7. Complexity analysis
- Search/insert/delete: O(log n) amortized
- Traversals: O(n)
- Rendering: O(n) lines; width depends on key widths and tree shape

## 8. Conclusion
The implemented CLI provides a dependable and ergonomic way to explore Red-Black Trees entirely in the terminal. The design emphasizes reliability (invariant checks), clarity (rendering), and interactivity (REPL, step mode), meeting the functional and non-functional requirements.

## 9. References
- Cormen, Leiserson, Rivest, Stein. Introduction to Algorithms (CLRS) — Red-Black Trees
- ANSI escape codes for terminal control
