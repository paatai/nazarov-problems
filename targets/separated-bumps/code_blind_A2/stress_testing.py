"""Curated by Paata Ivanisvili

Numerical stress test of the main estimate (Theorem 2 with Section 4) of the blind reconstruction A2.
Not part of any proof.

A finite family S is a tree.  Node Q: |Q|, children inside Q of total measure <= |Q|/4, and u is constant (or 0) on a
part of E_Q = Q minus children.  For given u and S the worst v with sup_{Q in S} ||u||_{Phi,Q}^{p-1} <v>_Q <= 1 maximizes
    LHS = int (sum_{Q in S} <u>_Q 1_Q)^p v
under the nested constraints v(Q) <= |Q| ||u||_{Phi,Q}^{1-p}.  For nested constraints the greedy choice (largest value of
the sum first) is optimal, so sup_v LHS is computed exactly.  The claim is  sup_v LHS <= C (1+I) u(R).
A random local search over trees tries to make the ratio LHS/((1+I) u(R)) large, for growing numbers of nodes.
For comparison: the same search with Phi(t) = t(1+log t), p = 2, where I = infinity (the ratio with I replaced by 0 may grow).
"""
import math
import random
import sys
import numpy as np


def phi_log(d):
    f = lambda t: t * (1 + np.log(np.maximum(t, 1.0))) ** d
    return f


def phi_jump(t):
    """Phi(t) = 2^{4k} (1+k)^2 for 2^{4(k-1)} < t <= 2^{4k}, Phi(1) = 1, Phi(t) = 0 for t < 1; Phi(t)/t is not monotone"""
    t = np.maximum(np.asarray(t, float), 0)
    lt = np.log2(np.maximum(t, 1e-300))
    k = np.ceil(np.maximum(lt, 0) / 4.0)
    return np.where(t < 1, 0.0, 2.0 ** (4 * k) * (1 + k) ** 2)


def bump_integral(phi, p):
    """I up to t = 2^400 only, so I is slightly too small and the ratios below are slightly too large"""
    x = np.linspace(0, 400 * math.log(2), 400001)
    t = np.exp(x)
    y = (t / phi(t)) ** (p - 1)
    return float(np.sum((y[1:] + y[:-1]) / 2) * (x[1] - x[0]))


class Tree:
    def __init__(self, n, rng):
        self.n = n
        self.par = np.full(n, -1)
        self.dl = np.zeros(n)              # log2 of |Q|/|parent| (<= -2)
        self.lev = np.zeros(n)             # log2 of u on its part of E_Q, relative to 1/|Q|-scale, see values()
        self.frac = np.full(n, 0.5)        # part of |Q| on which u is nonzero (at most 1/2)
        for j in range(1, n):
            self.par[j] = rng.randrange(max(0, j - 3), j)
            self.dl[j] = -2 - rng.random() * 2
            self.lev[j] = rng.uniform(-3, 3)

    def copy(self):
        t = Tree.__new__(Tree)
        t.n = self.n
        for a in ("par", "dl", "lev", "frac"):
            setattr(t, a, getattr(self, a).copy())
        return t


def ratio(T, phi, p, I):
    n = T.n
    size = np.ones(n)
    want = np.zeros(n)                            # sum of the wanted relative sizes of the children
    for j in range(1, n):
        want[T.par[j]] += 2.0 ** T.dl[j]
    for j in range(1, n):                         # rescaled so that the children fill at most 1/4 of the parent
        q = T.par[j]
        size[j] = size[q] * 2.0 ** T.dl[j] / max(1.0, 4 * want[q])
    mass_e = 2.0 ** T.lev                         # u-mass on E_Q
    val = mass_e / (T.frac * size)                # value of u there
    anc = [[] for _ in range(n)]
    sub = [[] for _ in range(n)]
    for j in range(n):
        q = j
        while q >= 0:
            anc[j].append(q)
            sub[q].append(j)
            q = T.par[q]
    um = np.array([mass_e[s].sum() for s in sub])
    avg = um / size
    cap = np.zeros(n)
    for q in range(n):
        s = sub[q]
        v, m = val[s], T.frac[s] * size[s] / size[q]
        lo, hi = avg[q] / 2 * 0.999, max(v.max(), avg[q]) * 4
        while float(np.sum(phi(v / hi) * m)) > 1:
            hi *= 2
        for _ in range(45):
            mid = math.sqrt(lo * hi)
            if float(np.sum(phi(v / mid) * m)) <= 1:
                hi = mid
            else:
                lo = mid
        cap[q] = size[q] * hi ** (1 - p)
    g = np.array([avg[a].sum() for a in anc])
    res, lhs = cap.copy(), 0.0
    for j in np.argsort(-g):
        a = anc[j]
        x = res[a].min()
        if x > 0:
            res[a] -= x
            lhs += g[j] ** p * x
    return lhs / ((1 + I) * um[0])


def search(n, phi, p, I, seed, steps):
    rng = random.Random(seed)
    best, bt = -1, None
    for _ in range(20):
        t = Tree(n, rng)
        r = ratio(t, phi, p, I)
        if r > best:
            best, bt = r, t
    temp = 0.03
    cur, ct = best, bt.copy()
    for s in range(steps):
        t = ct.copy()
        for _ in range(rng.choice((1, 1, 2, 4))):
            j = rng.randrange(n)
            k = rng.random()
            if k < 0.35:
                t.lev[j] += rng.gauss(0, 2)
            elif k < 0.6 and j > 0:
                t.dl[j] = min(-2, t.dl[j] + rng.gauss(0, 1.5))
            elif k < 0.8 and j > 0:
                t.par[j] = rng.randrange(max(0, j - 6), j)
            else:
                t.frac[j] = min(0.5, max(2.0 ** -60, t.frac[j] * 2.0 ** rng.gauss(0, 3)))
        r = ratio(t, phi, p, I)
        if r > cur * (1 - temp * (1 - s / steps)):
            cur, ct = r, t
            if r > best:
                best, bt = r, t.copy()
    return best


if __name__ == "__main__":
    quick = len(sys.argv) > 1
    cases = [("t(1+log t)^2, p=2", phi_log(2), 2.0), ("t(1+log t)^1.2, p=2", phi_log(1.2), 2.0),
             ("jumps, p=2", phi_jump, 2.0), ("t(1+log t)^1, p=3", phi_log(1), 3.0), ("t(1+log t)^3, p=1.5", phi_log(3), 1.5)]
    print("largest ratio LHS/((1+I) u(R)) found, for n nodes")
    for name, phi, p in cases:
        I = bump_integral(phi, p)
        row = [search(n, phi, p, I, 1, 300 if quick else 2500) for n in (8, 16, 32, 64)]
        print(f"  {name:22s} I = {I:7.3f}   " + "  ".join(f"n={n}: {r:7.3f}" for n, r in zip((8, 16, 32, 64), row)), flush=True)
    row = [search(n, phi_log(1), 2.0, 0.0, 1, 300 if quick else 2500) for n in (8, 16, 32, 64)]
    print("  comparison, I = oo: t(1+log t), p=2, I replaced by 0:  " + "  ".join(f"n={n}: {r:7.3f}" for n, r in zip((8, 16, 32, 64), row)))
