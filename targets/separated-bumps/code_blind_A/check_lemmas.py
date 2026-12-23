"""Numerical test of every lemma used in the proof of the testing inequality.

Finite model: a 2^n-adic tree of depth D with equal leaves (a cube R and its dyadic
descendants), w constant on the leaves, S a random family with Carleson constant <= Lam.
For given w and S the weight sigma is chosen EXTREMAL: it maximises
      int ( sum_{Q in S} <w>_Q 1_Q )^rho sigma      under  <sigma>_Q ||w||_{Phi,Q}^{rho-1} <= 1, Q in S.
This is a linear problem with laminar constraints, so the greedy algorithm is exact.

Checked, always with the explicit constants of the proof:
  (J)  kappa(Q) >= 1/Phi^{-1}(1)                                    (Jensen)
  (A)  sum_F kappa(F)^{-(rho-1)} w(F) <= A w(R)                     (Lemma A)
  (B)  sum_F w(union X*_{l,j}(F)) <= 2 w(R) for all l, j            (Lemma B)
  (C)  class estimate, with the constant C1 of Lemma C              (Lemma C)
  (P)  the classes form a partition of S
  (T)  the testing ratio  int(...)^rho sigma / w(R), its maximum is printed

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_lemmas.py [number of trials]
"""
import math
import sys

import numpy as np

rng = np.random.default_rng(20261221)


# ---------------------------------------------------------------- Young functions
def make_piecewise(ts, slopes):
    """Convex piecewise linear Phi, Phi(0)=0, slope slopes[i] on [ts[i], ts[i+1]]."""
    ts = np.array(ts, float)
    slopes = np.array(slopes, float)
    vals = np.concatenate([[0.0], np.cumsum(slopes[:-1] * np.diff(ts))])

    def Phi(t):
        t = np.asarray(t, float)
        i = np.clip(np.searchsorted(ts, t, side="right") - 1, 0, len(ts) - 1)
        return vals[i] + slopes[i] * (t - ts[i])

    return Phi


def young_functions():
    L = lambda t: np.log(math.e + t)
    LL = lambda t: np.log(math.e + np.log(math.e + t))
    out = {
        "t log^{1.5}": lambda t: t * L(t) ** 1.5,
        "t log (loglog)^{1.2}": lambda t: t * L(t) * LL(t) ** 1.2,
        "t^2": lambda t: np.asarray(t, float) ** 2,
        "exp(t)-1": lambda t: np.expm1(np.minimum(t, 700.0)),
        "(t-1)_+^2": lambda t: np.maximum(np.asarray(t, float) - 1.0, 0.0) ** 2,
        # not doubling, and t/Phi(t) decreases in jumps separated by long plateaus
        "lacunary": make_piecewise(
            [0, 1, 2, 4, 32, 40, 4096, 5000, 2.0 ** 40],
            [0.0, 1.0, 1.0, 9.0, 9.5, 200.0, 201.0, 9e4, 1e9],
        ),
    }
    return out


def phi_inverse(Phi, s):
    """sup{t : Phi(t)/t <= s} (phi is nondecreasing)."""
    lo, hi = 0.0, 1.0
    if Phi(np.array(1e-300)) / 1e-300 > s:
        return 0.0
    while Phi(np.array(hi)) / hi <= s:
        hi *= 4.0
        if hi > 1e290:
            return hi
    for _ in range(200):
        mid = math.sqrt(lo) * math.sqrt(hi) if lo > 0 else hi / 2
        if Phi(np.array(mid)) / mid <= s:
            lo = mid
        else:
            hi = mid
        if lo > 0 and hi / lo < 1 + 1e-13:
            break
    return hi


def Phi_inverse_1(Phi):
    lo, hi = 0.0, 1.0
    while Phi(np.array(hi)) <= 1:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if Phi(np.array(mid)) <= 1:
            lo = mid
        else:
            hi = mid
    return hi


def constant_A(Phi, rho):
    """4 * sum_{k >= k0} 2^{-(rho-1)k} N_k,  N_k = 1 + log2^+( 2^{k+3} phi^{-1}(2^{k+2}) )."""
    k0 = math.floor(math.log2(1.0 / Phi_inverse_1(Phi)) - 1e-9)
    tot = 0.0
    for k in range(k0, k0 + 400):
        x = phi_inverse(Phi, 2.0 ** (k + 2))
        N = 1 + (max(0.0, (k + 3) + math.log2(x)) if x > 0 else 0.0)
        term = 2.0 ** (-(rho - 1) * k) * N
        tot += term
        if x > 1e289:
            # beyond this level phi^{-1} is not representable: the sum up to here is a LOWER bound of A,
            # which makes test (A) only stricter
            break
        if term < 1e-12 * tot and k > k0 + 20:
            break
    return 4 * tot


# ---------------------------------------------------------------- tree
class Tree:
    def __init__(self, n, D):
        self.b, self.D = 2 ** n, D
        self.N = self.b ** D

    def cubes(self):
        for g in range(self.D + 1):
            for i in range(self.b ** g):
                yield (g, i)

    def leaves(self, Q):
        g, i = Q
        s = self.b ** (self.D - g)
        return slice(i * s, (i + 1) * s)

    def parent(self, Q):
        g, i = Q
        return (g - 1, i // self.b) if g > 0 else None

    def meas(self, Q):
        return float(self.b) ** (-Q[0])


def luxemburg(Phi, vals):
    """||w||_{Phi,Q} for equally weighted values, by bisection (upper end returned)."""
    m = vals.max()
    if m == 0:
        return 0.0
    mean = vals.mean()
    f = lambda lam: float(np.mean(Phi(vals / lam)))
    hi = mean
    while f(hi) > 1:
        hi *= 2
    lo = hi
    while f(lo) <= 1:
        lo /= 2
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        if f(mid) <= 1:
            hi = mid
        else:
            lo = mid
        if hi / lo < 1 + 1e-13:
            break
    return hi


def crossing_weight(D, b):
    """Recursive weights with many 'crossings': spikes whose side mass sits on flat pieces."""
    N = b ** D
    w = np.zeros(N)

    def fill(g, i, mass, budget):
        size = b ** (D - g)
        lo = i * size
        if g >= D or budget <= 0 or rng.random() < 0.25:
            w[lo:lo + size] += mass / size
            return
        eps = rng.choice([0.02, 0.1, 0.3, 0.5])
        down = int(rng.integers(1, 3))
        side = int(rng.integers(1, D + 1))
        g1 = min(D, g + down)
        i1 = i * b ** (g1 - g) + int(rng.integers(0, b ** (g1 - g)))
        fill(g1, i1, (1 - eps) * mass, budget - 1)
        g2 = min(D, g + side)
        i2 = i * b ** (g2 - g) + int(rng.integers(0, b ** (g2 - g)))
        fill(g2, i2, eps * mass, budget - 1)

    fill(0, 0, float(N), 7)
    return w


def random_weight(N, D, b):
    kind = rng.integers(0, 9)
    if kind >= 6:
        return crossing_weight(D, b)
    if kind == 0:
        w = np.exp(rng.normal(0, rng.uniform(0.2, 4), N))
    elif kind == 1:
        w = rng.pareto(rng.uniform(0.3, 2.0), N) + (rng.random() < 0.5)
    elif kind == 2:  # multiplicative cascade
        w = np.ones(1)
        a = rng.uniform(0.1, 1.0)
        for _ in range(D):
            x = rng.dirichlet(a * np.ones(b), size=len(w)) * b
            w = (w[:, None] * x).ravel()
    elif kind == 3:  # spikes with zeros
        w = np.where(rng.random(N) < rng.uniform(0.005, 0.3), np.exp(rng.exponential(3, N)), 0.0)
    elif kind == 4:  # one-sided chain + background
        x = (np.arange(N) + 0.5) / N
        w = x ** (-rng.uniform(0, 1.5)) + rng.choice([0, 1e-3, 1.0])
    else:  # two scales: flat pieces and concentrated pieces
        w = np.ones(1)
        for _ in range(D):
            if_flat = rng.random(len(w)) < rng.uniform(0.2, 0.9)
            x = rng.dirichlet(0.15 * np.ones(b), size=len(w)) * b
            x[if_flat] = 1.0
            w = (w[:, None] * x).ravel()
    if not np.any(w > 0):
        w[0] = 1.0
    return w


def random_family(T, Lam, dens):
    """Random S with Carleson constant <= Lam: bottom-up choice."""
    S = set()
    tot = {}
    for g in range(T.D, -1, -1):
        for i in range(T.b ** g):
            Q = (g, i)
            s = sum(tot[(g + 1, i * T.b + c)] for c in range(T.b)) if g < T.D else 0.0
            if rng.random() < dens and s + T.meas(Q) <= Lam * T.meas(Q) * (1 + 1e-12):
                S.add(Q)
                s += T.meas(Q)
            tot[Q] = s
    if not S:
        S.add((0, 0))
    return S


def extremal_sigma(T, S, cap, c):
    """Greedy maximisation of sum c(x) sigma(x) under sigma(Q) <= cap[Q], Q in S. Returns leaf masses."""
    rem = dict(cap)
    chain = {}
    order = np.argsort(-c, kind="stable")
    sig = np.zeros(T.N)
    for x in order:
        Q = (T.D, int(x))
        anc = []
        while Q is not None:
            if Q in S:
                anc.append(Q)
            Q = T.parent(Q)
        if not anc:
            continue
        m = min(rem[A] for A in anc)
        if m <= 0:
            continue
        sig[x] = m
        for A in anc:
            rem[A] -= m
    return sig


def one_trial(Phi, rho, A, c0, n, D, Lam, dens, verbose=False):
    T = Tree(n, D)
    w = random_weight(T.N, D, T.b)
    S = random_family(T, Lam, dens)
    leafm = 1.0 / T.N
    mean = lambda Q, f: float(f[T.leaves(Q)].mean())
    wQ = {Q: mean(Q, w) for Q in S}
    S = {Q for Q in S if wQ[Q] > 0}
    if not S:
        return None
    nor = {Q: luxemburg(Phi, w[T.leaves(Q)]) for Q in S}
    kap = {Q: nor[Q] / wQ[Q] for Q in S}
    # (J)
    assert min(kap.values()) >= c0 * (1 - 1e-9), "Jensen bound"
    tot = np.zeros(T.N)
    for Q in S:
        tot[T.leaves(Q)] += wQ[Q]
    cap = {Q: T.meas(Q) * nor[Q] ** (-(rho - 1)) for Q in S}
    if rng.random() < 0.7:
        sig = extremal_sigma(T, S, cap, tot ** rho)
    else:  # random admissible sigma
        sig = extremal_sigma(T, S, cap, rng.random(T.N)) * rng.random(T.N)
    sm = {Q: float(sig[T.leaves(Q)].sum()) for Q in S}
    for Q in S:
        assert sm[Q] <= cap[Q] * (1 + 1e-9)
    S = {Q for Q in S if sm[Q] > 1e-280}
    if not S:
        return None
    # every maximal cube R of S is a separate instance; the lemmas are additive over them
    WR = float(w.sum()) * leafm
    # principal cubes
    F, pi = set(), {}
    for Q in sorted(S):
        P = T.parent(Q)
        while P is not None and P not in S:
            P = T.parent(P)
        if P is None or wQ[Q] > 2 * wQ[pi[P]]:
            F.add(Q)
            pi[Q] = Q
        else:
            pi[Q] = pi[P]
    for Q in S:
        assert wQ[Q] <= 2 * wQ[pi[Q]] * (1 + 1e-12)
    w_of = {Q: wQ[Q] * T.meas(Q) for Q in S}
    # (A)
    la = sum(kap[Q] ** (-(rho - 1)) * w_of[Q] for Q in F)
    assert la <= A * WR * (1 + 1e-9), "Lemma A"
    # levels; the small shift makes the numerical levels consistent at the boundaries
    a = {Q: sm[Q] / T.meas(Q) * wQ[Q] ** (rho - 1) for Q in S}
    kF = {Q: math.floor(math.log2(kap[Q])) for Q in F}
    jj = {Q: max(0, math.ceil(math.log2(wQ[pi[Q]] / wQ[Q]))) for Q in S}
    ll = {Q: math.floor(-math.log2(a[Q]) / (rho - 1)) for Q in S}
    classes = {}
    for Q in S:
        k = kF[pi[Q]]
        key = ("X", ll[Q], jj[Q]) if ll[Q] <= k - 3 else ("R", ll[Q] - k, jj[Q])
        classes.setdefault(key, []).append(Q)
    assert sum(len(c) for c in classes.values()) == len(S)
    M = math.ceil(2 * Lam)
    C1 = 4.0 ** (rho - 1) * sum((m ** (2 * rho) - (m - 1) ** (2 * rho)) * 2.0 ** (-((m - 1) // M)) for m in range(1, 200 * M))
    c_half = 1 / (1 - 2 ** -0.5)
    maxB = 0.0
    for key, C in classes.items():
        Cs = set(C)
        byF = {}
        for Q in C:
            byF.setdefault(pi[Q], []).append(Q)
        maxim = {}
        for P, L in byF.items():
            Ls = set(L)
            mm = []
            for Q in L:
                up = T.parent(Q)
                ok = True
                while up is not None and up != T.parent(P):
                    if up in Ls:
                        ok = False
                        break
                    up = T.parent(up)
                if ok:
                    mm.append(Q)
            maxim[P] = mm
        if key[0] == "X":
            b = sum(w_of[Q] for L in maxim.values() for Q in L) / WR
            maxB = max(maxB, b)
            assert b <= 2 * (1 + 1e-9), ("Lemma B", key, b)
        lhs = np.zeros(T.N)
        for Q in C:
            lhs[T.leaves(Q)] += wQ[Q]
        L = float((lhs ** rho * sig).sum())
        Rr = sum(wQ[Q] ** rho * sm[Q] for X in maxim.values() for Q in X)
        assert L <= 2 ** rho * (2 * c_half) ** rho * C1 * Rr * (1 + 1e-9), "Lemma C"
    ratio = float((tot_restricted(T, S, wQ) ** rho * sig).sum()) / WR
    return ratio, la / WR, maxB, len(classes)


def tot_restricted(T, S, wQ):
    tot = np.zeros(T.N)
    for Q in S:
        tot[T.leaves(Q)] += wQ[Q]
    return tot


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    print("Young function | rho | A of Lemma A | max of (A)-sum/w(R) | max of (B)-sum/w(R) (<=2) | max testing ratio")
    for name, Phi in young_functions().items():
        c0 = 1.0 / Phi_inverse_1(Phi)
        for rho in (1.4, 2.0, 3.5):
            A = constant_A(Phi, rho)
            best = [0.0, 0.0, 0.0]
            for _ in range(trials):
                n, D = [(1, 8), (1, 10), (2, 4), (2, 5)][rng.integers(0, 4)]
                r = one_trial(Phi, rho, A, c0, n, D, rng.uniform(1.5, 6), rng.uniform(0.3, 1.0))
                if r is None:
                    continue
                best = [max(best[0], r[0]), max(best[1], r[1]), max(best[2], r[2])]
            print(f"{name:22s} | {rho:3.1f} | {A:9.2f} | {best[1]:8.3f} | {best[2]:6.3f} | {best[0]:9.3f}", flush=True)
    print("all assertions passed")


if __name__ == "__main__":
    main()
