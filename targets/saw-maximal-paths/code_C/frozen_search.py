"""Simulated annealing over Hamiltonian paths of a w x h box (backbite moves), minimising the size of a greedy
disjoint family of flexible windows (side <= 3) lying in the deep part of the box (distance >= 2 from the boundary).
A small minimum would be evidence of locally frozen Hamiltonian paths. Usage: python3 frozen_search.py W H STEPS SEED"""
import sys, math, random
from local_moves import backbite_random, movable_windows, greedy_disjoint, neighbors, is_saw

def score(pi, w, h, sizes):
    deep = {(x, y) for x in range(2, w - 2) for y in range(2, h - 2)} - {pi[0], pi[-1]}
    wins = movable_windows(pi, sizes, region=deep)
    return len(greedy_disjoint(wins)), len(wins)

def backbite_step(pi, w, h, rng):
    pi = pi[::-1] if rng.random() < 0.5 else pi[:]
    end = pi[-1]
    pos = {v: t for t, v in enumerate(pi)}
    nb = [u for u in neighbors(end) if 0 <= u[0] < w and 0 <= u[1] < h and u != pi[-2]]
    if not nb:
        return pi
    j = pos[rng.choice(nb)]
    return pi[:j + 1] + pi[j + 1:][::-1]

if __name__ == "__main__":
    w, h, steps, seed = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    sizes = [(2, 2), (2, 3), (3, 2), (3, 3)]
    pi = backbite_random(w, h, 5000, rng)
    cur, _ = score(pi, w, h, sizes)
    best, best_pi = cur, pi
    for s in range(steps):
        T = 2.0 * (1 - s / steps) + 0.05
        cand = pi
        for _ in range(rng.randint(1, 3)):
            cand = backbite_step(cand, w, h, rng)
        sc, _ = score(cand, w, h, sizes)
        if sc <= cur or rng.random() < math.exp((cur - sc) / T):
            pi, cur = cand, sc
            if cur < best:
                best, best_pi = cur, pi
    assert is_saw(best_pi) and len(best_pi) == w * h
    d, tot = score(best_pi, w, h, sizes)
    print(f"box {w}x{h}, steps {steps}, seed {seed}: deep region {(w-4)*(h-4)} sites; "
          f"min greedy disjoint flexible family {d} (flexible windows {tot})")
    print("best path:", best_pi)
