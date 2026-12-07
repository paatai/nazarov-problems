"""Theorem D check (constructor A, two-point-bellman): an explicit finite two-point game tree from (0,0) with
E[|x_leaf| - Lam*y_leaf] > 0 for the L^1-Poincare obstacle |x| - Lam*y.

Moves are instances of (29):  (x,y) -> (x+a, sqrt(a^2+(y+b)^2)), (x-a, sqrt(a^2+(y-b)^2)), each with weight 1/2.
  dyadic move: b = 0;   y-split: a = 0, b = y  -> children (x, 2y) and (x, 0).
Strategy S(m,k): dyadic move a_1 = 1; then for j = 1..m-1: k y-splits (the (x,0) child stops), then a dyadic move
a_{j+1} = 2^{k j}; stop after the m-th dyadic move.  Closed form of the value: (m-1)(1-2^-k) + 1 - Lam sqrt(m).
The tree is built and evaluated recursively (no closed form used), in exact rationals for x and 60-digit floats for y.
"""
import itertools
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 60


def plan(m, k):
    moves = [("dyadic", Fraction(1))]
    for j in range(1, m):
        moves += [("split", None)] * k
        moves.append(("dyadic", Fraction(2) ** (k * j)))
    return moves


def to_mp(q):
    return mp.mpf(q.numerator) / q.denominator


def value(moves, Lam, x=Fraction(0), y=mp.mpf(0), i=0):
    """E[|x_leaf| - Lam y_leaf] under the plan; leaves: (x,0) children of splits, and the end of the plan."""
    if i == len(moves):
        return abs(to_mp(x)) - Lam * y
    kind, a = moves[i]
    if kind == "dyadic":
        y2 = mp.sqrt(to_mp(a) ** 2 + y ** 2)
        return (value(moves, Lam, x + a, y2, i + 1) + value(moves, Lam, x - a, y2, i + 1)) / 2
    # y-split: (x, 2y) continues, (x, 0) is a leaf with payoff |x|
    return (value(moves, Lam, x, 2 * y, i + 1) + abs(to_mp(x))) / 2


if __name__ == "__main__":
    Lam = mp.pi / 2
    for m, k in [(4, 2), (9, 1), (3, 3), (5, 4)]:
        mv = plan(m, k)
        v = value(mv, Lam)
        closed = (m - 1) * (1 - mp.mpf(2) ** -k) + 1 - Lam * mp.sqrt(m)
        print(f"Lam=pi/2, m={m}, k={k}: depth {len(mv)}, tree value {mp.nstr(v, 20)}, closed form {mp.nstr(closed, 20)}")
    # any Lam: m with (m-1)(1-2^-k)+1 > Lam sqrt(m), k = 2
    for Lam in [mp.mpf(2), mp.mpf(5), mp.mpf(10)]:
        m = next(m for m in itertools.count(1) if (m - 1) * mp.mpf(3) / 4 + 1 > Lam * mp.sqrt(m))
        v = value(plan(m, 2), Lam) if m <= 12 else None
        closed = (m - 1) * mp.mpf(3) / 4 + 1 - Lam * mp.sqrt(m)
        print(f"Lam={mp.nstr(Lam, 3)}: m={m}, k=2: closed form {mp.nstr(closed, 12)}"
              + (f", tree value {mp.nstr(v, 12)}" if v is not None else ""))
