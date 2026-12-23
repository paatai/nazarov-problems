# Curated by Paata Ivanisvili
# Sanity checks for constructor_A.md (N032). Evidence only; no proof depends on this file.
# Run: nice -n 10 python3 sanity.py
import itertools
import math
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261221)


def check_removal_identities():
    """(5.1), and the dual identity of Section 11, for a random linear T on R^n (n points)."""
    worst = 0.0
    for _ in range(200):
        m = int(rng.integers(1, 7))
        n = 40
        block = rng.integers(-1, m, size=n)  # block[x] = i if x in 3W_i, -1 if x is in no 3W_i
        inner = np.array([np.where((block == i) & (rng.random(n) < 0.5), 1.0, 0.0) for i in range(m)])  # W_i inside 3W_i
        g = rng.normal(size=n)
        T = rng.normal(size=(n, n))
        psi = inner * rng.normal(size=(m, n))
        full = g * (block == -1)  # g_[m]

        def g_G(G):
            return g * np.array([b not in G for b in block])

        subsets = [set(s) for r in range(m + 1) for s in itertools.combinations(range(m), r)]
        for k in range(m):
            avg = sum(g_G(G) for G in subsets if k in G) / 2 ** (m - 1)
            worst = max(worst, np.abs(2 * avg - full - g * (block != k)).max())
        lhs = sum(psi[k] @ (T @ (g * (block != k))) for k in range(m))
        rhs = 4 * sum(sum((psi[k] for k in G), np.zeros(n)) @ (T @ g_G(G)) for G in subsets) / 2 ** m \
            - psi.sum(axis=0) @ (T @ full)
        worst = max(worst, abs(lhs - rhs) / (1 + abs(lhs)))
    return worst


def lewis(u0, w, iters=400):
    """L^1 Lewis position: returns u = A u0 with sum w u u^*/|u| = I (rows of u0 are the values)."""
    n = u0.shape[1]
    A = np.eye(n, dtype=u0.dtype)
    for _ in range(iters):
        u = u0 @ A.T
        r = np.linalg.norm(u, axis=1)
        G = (u.T * (w / r)) @ u.conj()
        ev, U = np.linalg.eigh(G)
        A = (U * ev ** -0.5) @ U.conj().T @ A
    return u0 @ A.T


def check_lewis():
    """Lemma G: int |u| = n and int |omega.u| >= |omega|. Returns max |int|u| - n| and the smallest ratio found."""
    err, ratio = 0.0, 10.0
    for trial in range(60):
        n = int(rng.integers(2, 6))
        pts = int(rng.integers(n, 60))
        cplx = trial % 2 == 1
        u0 = rng.normal(size=(pts, n)) * np.exp(rng.normal(size=(pts, 1)) * 2)
        if cplx:
            u0 = u0 + 1j * rng.normal(size=(pts, n))
        else:
            u0 = u0.astype(float)
        w = rng.random(pts)
        w /= w.sum()
        u = lewis(u0, w)
        err = max(err, abs((w * np.linalg.norm(u, axis=1)).sum() - n))
        om = rng.normal(size=(20000, n)) + (1j * rng.normal(size=(20000, n)) if cplx else 0)
        om = np.vstack([om, np.eye(n), np.linalg.pinv(u).T[: min(pts, 50)]]) if not cplx else np.vstack([om, np.eye(n)])
        val = (np.abs(om @ u.T) * w).sum(axis=1) / np.linalg.norm(om, axis=1)
        ratio = min(ratio, val.min())
    return err, ratio


def check_hilbert_example():
    """Section 9 (b): |H f_{k,i}(x)| >= 1/3 for x in [1/32,31/32], digits 1,1 at positions m_k+1, m_k+2, r >= 4."""
    smallest = 10.0
    for _ in range(4000):
        r = int(rng.integers(4, 7))
        k = int(rng.integers(1, 3))
        mk = k * (r + 2)
        x = rng.uniform(1 / 32, 31 / 32)
        q = math.floor(x * 2 ** mk)
        x = (q + 0.75 + 0.25 * rng.random()) / 2 ** mk
        if not 1 / 32 <= x <= 31 / 32:
            continue
        i = q % 2 ** r
        tau = np.arange(2 ** (mk - r))
        a = (tau * 2 ** r + i) / 2 ** mk
        b = a + 2.0 ** (-mk - 1)
        # (2/pi) * p.v. int_a^b dy/(x-y) = (2/pi) log|(x-a)/(x-b)|
        val = abs((2 / math.pi) * np.log(np.abs((x - a) / (x - b))).sum())
        smallest = min(smallest, val)
    return smallest


def check_lemma_H():
    """Lemma H (1), (2) for random intervals R containing x (N = 1). Returns the maximal value of <f>_R 2^r in case (2)."""
    worst1, worst2 = 0.0, 0.0
    for _ in range(4000):
        r = int(rng.integers(1, 6))
        k = int(rng.integers(1, 3))
        mk = k * (r + 2)
        q = int(rng.integers(0, 2 ** mk))
        x = (q + 0.75 + 0.25 * rng.random()) / 2 ** mk
        i = q % 2 ** r
        tau = np.arange(2 ** (mk - r))
        a = (tau * 2 ** r + i) / 2 ** mk
        b = a + 2.0 ** (-mk - 1)

        def avg(lo, hi):
            return 2 * np.clip(np.minimum(b, hi) - np.maximum(a, lo), 0, None).sum() / (hi - lo)

        length = 2.0 ** (-mk - 2) * rng.random()
        lo = x - length * rng.random()
        worst1 = max(worst1, avg(lo, lo + length))
        length = math.exp(rng.uniform(math.log(2.0 ** (-mk + r)), 0))
        lo = x - length * rng.random()
        worst2 = max(worst2, avg(lo, lo + length) * 2 ** r)
    return worst1, worst2


def check_pair_position():
    """Lemma P (real case): min over A of int|A u0| int|A^{-T} w0| <= K_G n beta, K_G <= 1.783; beta by brute force over signs."""
    worst = 0.0
    for trial in range(30):
        n = int(rng.integers(2, 5))
        a, b = 9, 9
        p = rng.normal(size=(a, n)) * np.exp(1.5 * rng.normal(size=(a, 1)))
        q = rng.normal(size=(b, n)) * np.exp(1.5 * rng.normal(size=(b, 1)))
        if trial % 3 == 0:  # atoms close to the coordinate directions
            p = np.vstack([np.eye(n)] * 5)[:a] * np.exp(rng.normal(size=(a, 1))) + 0.01 * rng.normal(size=(a, n))
        nu, nup = np.full(a, 1 / a), np.full(b, 1 / b)
        B = (p * nu[:, None]) @ (q * nup[:, None]).T
        signs = np.array(list(itertools.product([-1.0, 1.0], repeat=a)))
        beta = np.abs(signs @ B).sum(axis=1).max()  # maximum over t in {-1,1}^b is attained at the signs of s^T B

        def value(z):
            A = z.reshape(n, n)
            det = np.linalg.det(A)
            if abs(det) < 1e-12:
                return 1e6
            Ainv = np.linalg.inv(A)
            return math.log((nu * np.linalg.norm(p @ A.T, axis=1)).sum() * (nup * np.linalg.norm(q @ Ainv, axis=1)).sum())

        best = min(minimize(value, (np.eye(n) + 0.3 * rng.normal(size=(n, n))).ravel(), method="BFGS").fun for _ in range(3))
        worst = max(worst, math.exp(best) / (n * beta))
    return worst


def check_chains():
    """Lemma J: sum mu(Q0)/mu(R_i) <= 2 Lambda for Lambda-Carleson chains (greedy slowest growth and random chains)."""
    worst = 0.0
    for lam in [1.0, 1.3, 2.0, 3.7, 10.0, 55.5]:
        for trial in range(200):
            total, s, extra = 0.0, 0.0, 0.0
            mu = 1.0
            for _ in range(3000):
                need = max(mu, total / (lam - 1) if lam > 1 else math.inf) if total > 0 else 1.0
                if not math.isfinite(need):
                    break
                mu = need * (1 if trial == 0 else 1 + rng.random() * 0.5)
                total += mu
                assert total <= lam * mu * (1 + 1e-9)
                s += 1 / mu
                if mu > 1e12:
                    break
            worst = max(worst, s / (2 * lam))
    return worst


if __name__ == "__main__":
    print("removal identities, max error:", check_removal_identities())
    print("Lewis position, |int|u| - n| and min int|om.u|/|om| (should be >= 1):", check_lewis())
    print("Hilbert example, min |H f_{k,i}(x)| (should be >= 1/3):", check_hilbert_example())
    print("Lemma H, case (1) (should be 0) and case (2) times 2^r (should be <= 3):", check_lemma_H())
    print("Lemma P, max of int|Au0| int|A^{-T}w0| / (n beta) (should be <= K_G < 1.783):", check_pair_position())
    print("Lemma J, max of sum/(2 Lambda) (should be <= 1):", check_chains())
