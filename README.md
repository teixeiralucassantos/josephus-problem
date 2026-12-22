# josephus-problem

The Josephus problem built entirely from scratch and solved three
independent ways: n people stand in a circle, and every k-th
remaining person is eliminated going around repeatedly until one
survivor remains - find that survivor's original position.

## Decisions worth knowing

- **The survivor position is solved via the classic O(n) recurrence**
  (`J(1) = 0`, `J(n) = (J(n-1) + k) % n`), implemented both
  recursively and iteratively, rather than only by simulating the
  whole elimination process. The recurrence relates the survivor's
  position in a circle of n people to the survivor's position in
  the smaller circle of n-1 that remains right after the first
  elimination - this is what makes it possible to answer "who
  survives" in O(n) instead of simulating every single elimination
  step explicitly.
- **`elimination_order` exists as a separate, independent
  simulation** (using a `deque`'s O(1) rotation for "advance k-1
  people, then remove the next one") specifically to serve as
  ground truth for verifying the recurrence-based functions, and
  because the full elimination order is sometimes exactly what's
  needed, not just the final survivor.
- **Both the recursive and iterative versions of the recurrence are
  kept as separate, fully independent implementations**, rather
  than one calling the other - this is what makes comparing them
  directly in tests a meaningful check: if one had a translation
  bug turning the recursive relation into its recursive or
  iterative form, the two would disagree.

## Usage

```python
from josephus_problem import survivor_position_recursive, elimination_order

survivor_position_recursive(41, 3)   # 31 - the classic historical example
elimination_order(7, 2)              # [2, 4, 6, 1, 5, 3, 7]
```

## Tests

`pytest` (14 tests) plus an end-to-end demo: the classic 41-people-
every-3rd historical example, a friend-group elimination-order
game, and 500 random (n, k) combinations confirming both O(n)
solvers always agree with direct simulation.

- `test_the_recurrence_based_survivor_matches_direct_simulation`
  and the demo's 500-case stress check are the strongest available
  correctness checks - confirming the recurrence itself correctly
  models the real elimination process, not merely that two
  implementations of the same formula agree with each other.

## Known limitations

- `survivor_position_recursive` uses genuine Python recursion and
  will hit the interpreter's recursion-depth limit for very large
  `n`; `survivor_position_iterative` exists specifically as the
  practical choice for large inputs.
- `elimination_order` is O(n) per elimination step in the worst
  case due to `deque.rotate`, making the full simulation O(n * k)
  overall - acceptable for the moderate sizes this project targets,
  but not as asymptotically efficient as the O(n) recurrence-based
  survivor-only functions.
