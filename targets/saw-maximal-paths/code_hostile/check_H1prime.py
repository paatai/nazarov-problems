"""Padded counterexample H1' to (ML-B): the failure of the neutralising surgery persists on the event where
S15 uses (ML-B), i.e. M_n <= (1 - delta_2) n, |Pi_max| small, and the maximal walk pi has linearly many R-clean free
turns y with g_y >= omega_y.  d = 2, weights in {0,1}.

Configuration H1'(n, a, R, l):
  prefix (0,0),...,(a,0) = J; u = (a-1,0) is a zero.
  pi: prefix, then R steps -e2 to y = (a,-R) = pi_{a+R}, then a staircase +e1 (l steps), -e2 (l steps), +e1, ...
      Tail turns at k' = a+R+l*j (j >= 1, k' <= n-1); the site pi_{k'-1} just before each tail turn is a zero.
  sigma: prefix, then +e2 up to (a, n-a); zeros at the same depths below J as the tail zeros of pi.
  omega = 1 on (pi u sigma) minus the zeros, 0 elsewhere.

Exact maxima by a pruned DFS: every SAW of weight >= lower is found (prune once the number of zero sites visited
exceeds n+1-lower); with lower = W_pi <= M_n this yields M_n and the full set Pi_max.

Run: python3 check_H1prime.py
"""
import sys
from saw_tools import DIRS, turns, box, is_saw

sys.setrecursionlimit(10000)


def heavy_walks(n, ones, lower):
    """All SAWs of n steps from (0,0) with weight >= lower (weight = number of sites in `ones`)."""
    zmax = n + 1 - lower
    out = []
    path = [(0, 0)]
    on = {(0, 0)}

    def rec(z):
        if z > zmax:
            return
        if len(path) == n + 1:
            out.append((n + 1 - z, tuple(path)))
            return
        x, y = path[-1]
        for dx, dy in DIRS:
            q = (x + dx, y + dy)
            if q in on:
                continue
            path.append(q)
            on.add(q)
            rec(z + (q not in ones))
            on.discard(q)
            path.pop()

    rec(0 if (0, 0) in ones else 1)
    return out


def maxima(n, ones, lower):
    hw = heavy_walks(n, ones, lower)
    M = max(w for w, _ in hw)
    return M, [p for w, p in hw if w == M]


def build(n, a, R, l, deficit="u"):
    """deficit = "u": the shared corridor zero is u = (a-1,0) (then J is itself an eligible turn of pi);
    deficit = "J": the shared zero is J = (a,0) (then J is a bifurcation, hence not eligible)."""
    pi = [(i, 0) for i in range(a + 1)] + [(a, -j) for j in range(1, R + 1)]
    dirs = [(1, 0), (0, -1)]
    seg = 0
    while len(pi) < n + 1:
        d = dirs[seg % 2]
        for _ in range(l):
            if len(pi) == n + 1:
                break
            pi.append((pi[-1][0] + d[0], pi[-1][1] + d[1]))
        seg += 1
    k = a + R
    tail = [k + l * j for j in range(1, n) if k + l * j <= n - 1]
    zeros = {(a - 1, 0) if deficit == "u" else (a, 0)} | {pi[t - 1] for t in tail}
    sigma = [(i, 0) for i in range(a + 1)] + [(a, j) for j in range(1, n - a + 1)]
    zeros |= {(a, t - 1 - a) for t in tail}
    ones = (set(pi) | set(sigma)) - zeros
    return pi, sigma, ones, k, tail


def neutralise_many(ones, pi, ks, R):
    new = set(ones)
    for k in ks:
        y = pi[k]
        B = box(y, R)
        new = {z for z in new if z not in B} | {z for z in B if z in pi and z != y}
    return new


def eligible(pi, ones, R):
    n = len(pi) - 1
    res = []
    for k, y, ys, free in turns(pi):
        if not free or not (y in ones and ys not in ones):
            continue
        B = box(y, R)
        strand = [i for i, z in enumerate(pi) if z in B]
        clean = strand == list(range(strand[0], strand[-1] + 1)) and R < k < n - R
        gy = sum(1 for z in pi if z in B and z != y and z not in ones)
        if clean and gy >= 1:
            res.append((k, gy))
    return res


def linf(p, q):
    return max(abs(p[0] - q[0]), abs(p[1] - q[1]))


def run(n, a=3, R=2, l=7, deficit="u"):
    pi, sigma, ones, k, tail = build(n, a, R, l, deficit)
    assert is_saw(pi) and is_saw(sigma) and len(pi) == len(sigma) == n + 1
    W = lambda p, o: sum(1 for z in p if z in o)
    Wpi, Wsig = W(pi, ones), W(sigma, ones)
    M, mx = maxima(n, ones, Wpi)
    el = eligible(pi, ones, R)
    S = []
    for kk, _ in el:
        if all(linf(pi[kk], pi[s]) > 2 * R + 2 for s in S):
            S.append(kk)
    print(f"n = {n} (a={a}, R={R}, l={l}, deficit at {deficit}): W_pi = {Wpi}, W_sigma = {Wsig}, M_n = {M} "
          f"(M_n/n = {M / n:.3f}), |Pi_max| = {len(mx)}, pi in Pi_max: {tuple(pi) in set(mx)}")
    tl = turns(pi)
    print(f"    turns of pi (k, free, bifurcation): {[(t[0], t[3], (t[1] in ones) == (t[2] in ones)) for t in tl]}")
    print(f"    eligible turns of pi (k, g_y) [R-clean, free, omega_y=1>omega_y*=0, g_y>=1]: {el}; S = {S}")
    for label, ks in (("S (all, greedy)", S), ("{y}", [k]), ("S minus y", [s for s in S if s != k])):
        if not ks:
            continue
        o2 = neutralise_many(ones, pi, ks, R)
        Wp2, Ws2 = W(pi, o2), W(sigma, o2)
        M2, mx2 = maxima(n, o2, Wp2)
        print(f"    Phi^N at {label:16s}: W'_pi = {Wp2}, W'_sigma = {Ws2}, M_n(omega') = {M2}, "
              f"pi in Pi_max(omega'): {tuple(pi) in set(mx2)}, |Pi_max(omega')| = {len(mx2)}")


if __name__ == "__main__":
    print("=== shared zero at u = (a-1,0)")
    for n in (12, 16, 20, 24, 28):
        run(n)
    for n in (20, 26):
        run(n, a=4, R=3, l=9)
    print("\n=== shared zero at the junction J = (a,0) (family H1'' of the audit)")
    for n in (12, 16, 20, 24, 28, 34, 40):
        run(n, deficit="J")
    for n in (20, 26, 34, 44):
        run(n, a=4, R=3, l=9, deficit="J")
