"""The Josephus problem, built from scratch: n people stand in a
circle, and every k-th remaining person is eliminated going around
repeatedly until one survivor remains - find that survivor's
original position. Solved three independent ways: a direct
simulation (for getting the full elimination order, not just the
survivor), and two implementations of the classic O(n) recurrence
(recursive and iterative), which exist specifically to answer "who
survives" far faster than simulating the whole elimination for
large n."""

from __future__ import annotations

from collections import deque

__all__ = ["survivor_position_recursive", "survivor_position_iterative", "elimination_order"]


def _validate(n: int, k: int) -> None:
    if n < 1:
        raise ValueError("n must be at least 1")
    if k < 1:
        raise ValueError("k must be at least 1")


def survivor_position_recursive(n: int, k: int) -> int:
    """Returns the 1-indexed position of the survivor, via the
    classic recurrence `J(1) = 0`, `J(n) = (J(n-1) + k) % n`
    (0-indexed internally). The recurrence works by relating the
    survivor's position in a circle of n people to the survivor's
    position in the smaller circle of n-1 people that remains right
    after the first elimination - re-indexed relative to the new
    starting point, which is exactly the `+ k` shift."""
    _validate(n, k)

    def solve(count: int) -> int:
        if count == 1:
            return 0
        return (solve(count - 1) + k) % count

    return solve(n) + 1


def survivor_position_iterative(n: int, k: int) -> int:
    """The same recurrence as `survivor_position_recursive`, but
    computed bottom-up in a loop instead of via recursive calls -
    avoiding Python's recursion-depth limit for large `n`, which the
    purely recursive version would eventually hit."""
    _validate(n, k)

    position = 0  # 0-indexed survivor position among 1 person
    for count in range(2, n + 1):
        position = (position + k) % count
    return position + 1


def elimination_order(n: int, k: int) -> list[int]:
    """Returns the 1-indexed original positions in the order they
    are eliminated, via direct simulation with a `deque` (whose O(1)
    rotation makes "advance k-1 people, then remove the next one"
    cheap) - this is the ground-truth, obviously-correct approach
    used to verify the O(n) recurrence-based functions above, and is
    also useful on its own when the full elimination order (not just
    the final survivor) is actually needed."""
    _validate(n, k)

    circle = deque(range(1, n + 1))
    order = []
    while circle:
        circle.rotate(-(k - 1))
        order.append(circle.popleft())
    return order
