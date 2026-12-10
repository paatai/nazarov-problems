"""Hostile audit B, checks of Lemma 2.1, Lemma 2.2/(2.1) and Theorem 2.3 of constructor_B.md.

Part A  Lemma 2.1 on a dense grid of the unit circle (both sides are q-homogeneous), many q >= 1; sanity: fails for q < 1.
Part B  Theorem 2.3 chain  sum_i||D_i g||_p^p <= E(g^m) <= min(mk,n) E g^{2m},  deg g^m <= min(mk,n),
        and ||Delta g||_p <= n^{1-1/p} min(mk,n)^{1/p} ||g||_p, on many random families of real g in P^n_k.
        Also (2.1) at non-integer p/2 (Lemma 2.2 with q = p/2 not an integer).
Part C  complex g: both bounds of Theorem 2.3; the averaging identity used in its proof.
Part D  exact integer arithmetic: all integer coefficient vectors in a box, small (n,k); Theorem 2.3 at p=6,10
        and the Conjecture 4.1 ratio  sum_i||D_i g||_p^p / (k ||g||_p^p).
Usage: nice -n 10 python3 hb_check_power.py [A|B|C|D ...]
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
import itertools
import math
import time
import numpy as np
from hb_common import popcounts, wht, flips, coeffs, from_coeffs, degree, dirichlet, D, sum_inf_p, lap, normp_p

rng = np.random.default_rng(20261210)


def phi(x, q):
    return np.sign(x) * np.abs(x) ** q


def partA():
    print("== Part A: Lemma 2.1  |phi_q(a)-phi_q(b)| >= 2^{1-q}|a-b|^q ==")
    th = np.linspace(0, 2 * np.pi, 2_000_001)[:-1]
    a, b = np.cos(th), np.sin(th)
    keep = np.abs(a - b) > 1e-9
    a, b = a[keep], b[keep]
    for q in [1.0, 1.01, 1.1, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 7.0, 9.0, 13.0, 25.0]:
        lhs = np.abs(phi(a, q) - phi(b, q))
        rhs = 2.0 ** (1 - q) * np.abs(a - b) ** q
        r = lhs / rhs
        j = np.argmin(r)
        print(f"q={q:6.2f}: min ratio = {r[j]:.12f} at (a,b)=({a[j]:+.6f},{b[j]:+.6f})  [equality expected at b=-a]")
    for q in [0.5, 0.9]:
        lhs = np.abs(phi(a, q) - phi(b, q))
        rhs = 2.0 ** (1 - q) * np.abs(a - b) ** q
        print(f"q={q:4.2f} (outside hypothesis): min ratio = {np.min(lhs / rhs):.4f}  (< 1 expected: lemma needs q >= 1)")
    # m = 3 identity
    x, y = rng.standard_normal(10**6), rng.standard_normal(10**6)
    err = np.max(np.abs(x**3 - y**3 - (x - y) * (0.25 * (x - y) ** 2 + 0.75 * (x + y) ** 2)))
    print(f"m=3 identity a^3-b^3=(a-b)((a-b)^2/4+3(a+b)^2/4): max abs error on 1e6 normal pairs = {err:.2e}")


def random_family(n, k, kind, size):
    """Return array (size, 2^n) of real g in P^n_k."""
    N = 1 << n
    pc = popcounts(n)
    mask = pc <= k
    out = np.zeros((size, N))
    for t in range(size):
        c = np.zeros(N)
        if kind == "gauss":
            c[mask] = rng.standard_normal(mask.sum())
        elif kind == "top":
            mk = pc == k
            c[mk] = rng.standard_normal(mk.sum())
        elif kind == "sparse":
            idx = np.flatnonzero(mask)
            sel = rng.choice(idx, size=min(len(idx), rng.integers(1, 4)), replace=False)
            c[sel] = rng.standard_normal(len(sel))
        elif kind == "cauchy":
            c[mask] = rng.standard_cauchy(mask.sum())
        elif kind == "nearchar":
            idx = np.flatnonzero(pc == k)
            c[rng.choice(idx)] = 1.0
            c[mask] += 10 ** rng.uniform(-4, -0.5) * rng.standard_normal(mask.sum())
        elif kind == "product":
            # prod_{i in S}(a_i + b_i x_i), |S| <= k, times a random sign pattern
            S = rng.choice(n, size=k, replace=False)
            X = 1 - 2 * ((np.arange(N)[:, None] >> np.arange(n)[None, :]) & 1)
            g = np.ones(N)
            for i in S:
                g *= rng.standard_normal() + rng.standard_normal() * X[:, i]
            out[t] = g
            continue
        elif kind == "symmetric":
            # random polynomial in j = |x| of degree <= k (values via Chebyshev in a random affine variable)
            j = popcounts(n).astype(float)
            u = (2 * j - n) / max(n, 1)
            cc = rng.standard_normal(k + 1) * (rng.uniform(0.3, 1.0) ** np.arange(k + 1))
            out[t] = np.polynomial.chebyshev.chebval(u * rng.uniform(0.5, 3.0) + rng.uniform(-1, 1), cc)
            continue
        elif kind == "chebedge":
            # T_k(1 - 2|x|/lam) with lam = 2/(1-cos(pi/k)) (paper, Prop. linf) or lam = n
            j = popcounts(n).astype(float)
            lam = 2 / (1 - np.cos(np.pi / k)) if (t % 2 == 0 and k >= 1) else float(n)
            cc = np.zeros(k + 1)
            cc[k] = 1.0
            out[t] = np.polynomial.chebyshev.chebval(1 - 2 * j / lam, cc)
            continue
        elif kind == "kernel":
            # low-degree projection of a point mass (reproducing kernel) or of a random Boolean function
            v = np.zeros(N)
            if t % 2 == 0:
                v[rng.integers(N)] = 1.0
            else:
                v = rng.choice([-1.0, 1.0], size=N)
            cv = coeffs(v)
            cv[~mask] = 0
            out[t] = from_coeffs(cv)
            continue
        out[t] = from_coeffs(c)
    return out


def partB():
    print("== Part B: Theorem 2.3 chain for real g (p = 2m, m odd) ==")
    kinds = ["gauss", "top", "sparse", "cauchy", "nearchar", "product", "symmetric", "chebedge", "kernel"]
    worst = {}
    tot = 0
    viol = {"L2.2-sum": 0, "spectral": 0, "degree": 0, "Delta": 0}
    for n in range(2, 11):
        fl = flips(n)
        size = 60 if n <= 8 else 25
        for k in range(1, n + 1):
            for kind in kinds:
                G = random_family(n, k, kind, size)
                for m in [3, 5, 7]:
                    p = 2 * m
                    B = min(m * k, n)
                    for g in G:
                        if not np.all(np.isfinite(g)) or np.max(np.abs(g)) == 0:
                            continue
                        g = g / np.max(np.abs(g))
                        tot += 1
                        L = sum_inf_p(g, fl, p)
                        h = g**m
                        Em = dirichlet(h)
                        R = B * np.mean(g ** (2 * m))
                        dg = degree(h, tol=1e-10)
                        if L > Em * (1 + 1e-9) + 1e-300:
                            viol["L2.2-sum"] += 1
                        if Em > R * (1 + 1e-9):
                            viol["spectral"] += 1
                        if dg > B:
                            viol["degree"] += 1
                        lapn = np.mean(np.abs(lap(g, fl)) ** p) ** (1 / p)
                        bound = n ** (1 - 1 / p) * B ** (1 / p) * np.mean(np.abs(g) ** p) ** (1 / p)
                        if lapn > bound * (1 + 1e-9):
                            viol["Delta"] += 1
                        key = (p,)
                        r = L / R
                        if r > worst.get(key, (0,))[0]:
                            worst[key] = (r, n, k, kind, L / np.mean(g ** (2 * m)) / k)
    print(f"tested {tot} (g, p) pairs; violations: {viol}")
    for key, v in sorted(worst.items()):
        print(f"p={key[0]}: max sum_i||D_ig||_p^p/(min(mk,n)||g||_p^p) = {v[0]:.6f} at n={v[1]}, k={v[2]}, family={v[3]}; "
              f"there sum/(k||g||^p) = {v[4]:.6f}")
    # equality case k = n, g = w_[n]
    for n in [3, 5, 8]:
        fl = flips(n)
        g = 1.0 - 2 * (popcounts(n) % 2)
        for m in [3, 5]:
            p = 2 * m
            print(f"equality check n={n}, k=n, g=w_[n], p={p}: sum_i||D_ig||^p = {sum_inf_p(g, fl, p):.6f}, "
                  f"min(mk,n)||g||^p = {min(m * n, n) * np.mean(g ** p):.6f}")
    # (2.1) with non-integer p/2
    print("-- (2.1): sum_i||D_ig||_p^p <= E(phi_{p/2}(g)) for non-integer p/2 --")
    for p in [2.0, 2.3, 3.0, 4.0, 4.7, 8.0, 11.0]:
        mx = 0.0
        cnt = 0
        for n in [3, 5, 7, 9]:
            fl = flips(n)
            for k in range(1, n + 1):
                for g in random_family(n, k, "gauss", 20):
                    cnt += 1
                    mx = max(mx, sum_inf_p(g, fl, p) / dirichlet(phi(g, p / 2)))
        print(f"p={p:5.2f}: max ratio over {cnt} random g = {mx:.6f} (claim <= 1)")


def partC():
    print("== Part C: complex g ==")
    th = np.linspace(0, 2 * np.pi, 4097)[:-1]
    for p in [6.0, 10.0]:
        w = rng.standard_normal(5) + 1j * rng.standard_normal(5)
        vals = [np.mean(np.abs(np.real(np.exp(-1j * th) * z)) ** p) / np.abs(z) ** p for z in w]
        gam = math.gamma((p + 1) / 2) / (math.sqrt(math.pi) * math.gamma(p / 2 + 1))
        print(f"p={p}: gamma_p numerically {np.round(vals, 12)}; Gamma formula {gam:.12f}")
    viol = 0
    mx = {6: 0.0, 10: 0.0}
    mxd = {6: 0.0, 10: 0.0}
    cnt = 0
    for n in range(2, 10):
        fl = flips(n)
        pc = popcounts(n)
        for k in range(1, n + 1):
            for t in range(40):
                c = np.zeros(1 << n, dtype=complex)
                msk = pc <= k
                c[msk] = rng.standard_normal(msk.sum()) + 1j * rng.standard_normal(msk.sum())
                if t % 3 == 0:  # near a complex multiple of a character
                    c[msk] *= 1e-2
                    c[rng.choice(np.flatnonzero(pc == k))] = np.exp(1j * rng.uniform(0, 6.3))
                g = wht(c)
                for m in [3, 5]:
                    p = 2 * m
                    B = min(m * k, n)
                    cnt += 1
                    L = sum_inf_p(g, fl, p)
                    nr = normp_p(g, p)
                    ld = np.mean(np.abs(lap(g, fl)) ** p) ** (1 / p) / (n ** (1 - 1 / p) * B ** (1 / p) * nr ** (1 / p))
                    if L > B * nr * (1 + 1e-9) or ld > 1 + 1e-9:
                        viol += 1
                    mx[p] = max(mx[p], L / (B * nr))
                    mxd[p] = max(mxd[p], ld)
    print(f"complex: {cnt} tests, violations {viol}; max sum/(min(mk,n)||g||^p): {mx}; max ||Lap g||/bound: {mxd}")


def exact_box(n, k, vals, ps=(6, 10)):
    """All integer coefficient vectors with entries in vals on {|S|<=k}; exact integer checks."""
    N = 1 << n
    pc = popcounts(n)
    idxS = np.flatnonzero(pc <= k)
    M = len(idxS)
    H = np.array([[(-1) ** bin(S & x).count("1") for x in range(N)] for S in idxS], dtype=np.int64)  # M x N
    fl = flips(n)
    vals = np.array(list(vals), dtype=np.int64)
    base = len(vals)
    total = base**M
    res = {p: {"thm_viol": 0, "conj_viol": 0, "max_thm": 0.0, "max_conj": 0.0, "count": 0} for p in ps}
    chunk = 400000
    gmax = int(np.abs(vals).max()) * M  # |g| <= gmax, |2 D_i g| <= 2 gmax
    LIM = 2**62
    for p in ps:
        m = p // 2
        # int64 safety: n * N * (2 gmax)^p and n * 2^p * N * gmax^p must stay below 2^62
        assert n * N * (2 * gmax) ** p < LIM and n * (2**p) * N * gmax**p < LIM, (n, k, p, gmax)
    degS = pc[idxS]
    for s in range(0, total, chunk):
        ids = np.arange(s, min(total, s + chunk), dtype=np.int64)
        C = np.empty((len(ids), M), dtype=np.int64)
        r = ids.copy()
        for j in range(M):
            C[:, j] = vals[r % base]
            r //= base
        G = C @ H  # exact integer values of g on the cube
        nz = np.any(G != 0, axis=1)
        G, C = G[nz], C[nz]
        degs = np.max(np.where(C != 0, degS[None, :], 0), axis=1)  # exact Walsh degree
        for p in ps:
            m = p // 2
            normp = np.sum(G**p, axis=1)  # = N ||g||_p^p
            infl = np.zeros(len(G), dtype=np.int64)
            for i in range(n):
                Dd = G - G[:, fl[i]]  # = 2 D_i g
                infl += np.sum(Dd**p, axis=1)  # sum = 2^p N sum_i ||D_i g||_p^p
            rth = np.minimum(m * degs, n) * (2**p) * normp
            rconj = degs * (2**p) * normp
            res[p]["thm_viol"] += int(np.sum(infl > rth))
            res[p]["conj_viol"] += int(np.sum(infl > rconj))
            pos = degs > 0
            if pos.any():
                res[p]["max_thm"] = max(res[p]["max_thm"], float(np.max(infl[pos] / rth[pos])))
                res[p]["max_conj"] = max(res[p]["max_conj"], float(np.max(infl[pos] / rconj[pos])))
            res[p]["count"] += len(G)
    return total, res


def partD():
    print("== Part D: exact integer enumerations (Theorem 2.3 at p=6,10; Conjecture 4.1 ratio) ==")
    cases = [(3, 1, range(-4, 5)), (3, 2, range(-2, 3)), (3, 3, (-1, 0, 1)), (4, 1, range(-4, 5)), (4, 2, (-1, 0, 1)),
             (5, 1, range(-3, 4)), (6, 1, range(-2, 3)), (8, 1, (-1, 0, 1)), (10, 1, (-1, 0, 1)), (5, 2, (-1, 0, 1))]
    for n, k, vals in cases:
        t0 = time.time()
        total, res = exact_box(n, k, list(vals))
        for p, r in res.items():
            print(f"n={n} k<={k} coeffs in {list(vals)[0]}..{list(vals)[-1]} ({total} vectors) p={p}: "
                  f"Thm2.3 violations {r['thm_viol']}, max ratio to min(mk,n) {r['max_thm']:.6f}; "
                  f"Conj4.1 violations {r['conj_viol']}, max ratio to k {r['max_conj']:.6f}  [{time.time() - t0:.0f}s]", flush=True)


if __name__ == "__main__":
    parts = sys.argv[1:] or ["A", "B", "C", "D"]
    for P in parts:
        {"A": partA, "B": partB, "C": partC, "D": partD}[P]()
        sys.stdout.flush()
