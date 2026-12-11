"""Constructor L, scratch numerics (evidence only).

(HM): for q in Omega_n, weights c, conductances w_{st} = c_s c_t psi(q_s - q_t mod 1), let eta be harmonic at every
index except 0, 1, with eta_0 = 0, eta_1 = 1. Is eta nonincreasing along the arc 1, 2, ..., n-1, n(=0)?
(Infinitesimal (Stretch) along the constrained merging path of the pair (0,1).)
Tests: random configurations (not equilibria) and equilibria with atoms.
"""
import sys
import numpy as np
from scipy.special import zeta
sys.path.insert(0, "../code_J")
from qmin import minimise


def psi(z, b):
    z = np.mod(z, 1.0)
    return b * (zeta(1 + b, z) + zeta(1 + b, 1 - z))


def eta_of(q, c, b):
    n = len(q)
    D = q[:, None] - q[None, :]
    W = np.zeros((n, n))
    off = ~np.eye(n, dtype=bool)
    W[off] = (c[:, None] * c[None, :] * np.ones((n, n)))[off] * psi(D[off], b)
    L = np.diag(W.sum(1)) - W
    idx = np.arange(2, n)
    A = L[np.ix_(idx, idx)]
    rhs = -L[np.ix_(idx, [1])][:, 0] * 1.0
    eta = np.zeros(n)
    eta[1] = 1.0
    eta[idx] = np.linalg.solve(A, rhs)
    return eta


def worst_increase(eta):
    seq = np.concatenate([eta[1:], [0.0]])
    return np.max(np.diff(seq))  # > 0 means a violation of monotonicity


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    worst = -np.inf
    for trial in range(3000):
        n = int(rng.integers(3, 60))
        b = float(rng.uniform(0.05, 0.95))
        kind = trial % 3
        if kind == 0:
            q = np.sort(rng.uniform(0, 1, n))
        elif kind == 1:
            q = np.sort(np.concatenate([rng.uniform(0, 0.05, n // 2), rng.uniform(0, 1, n - n // 2)]))
        else:
            q = np.sort(rng.beta(0.3, 0.3, n))
        q = q - q[0]
        if np.min(np.diff(np.concatenate([q, [1.0]]))) < 1e-9:
            continue
        c = np.exp(rng.uniform(-6, 6, n))
        r = int(rng.integers(0, n))
        q = np.roll(q, -r); q[q < q[0]] += 1; q = q - q[0]
        c = np.roll(c, -r)
        e = eta_of(q, c, b)
        wi = worst_increase(e)
        if wi > worst:
            worst = wi
            print(f"trial {trial}: n={n} beta={b:.3f} kind={kind} worst increase so far = {wi:+.3e}", flush=True)
    print(f"random configurations: max increase over 3000 trials = {worst:+.3e}")
    # equilibria with atoms, pair = two consecutive units next to an atom and far from it
    for b in [0.3, 0.5, 0.9]:
        for parts in ([50, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1] * 3, [500, 1, 1, 2, 1, 1, 1] * 6, [1] * 20 + [1000] + [1] * 20):
            c = np.array(parts, float); c /= c.sum()
            q0 = np.cumsum(c) - c / 2
            q, gn = minimise(q0.copy(), c, b, tol=1e-12, maxit=600)
            n = len(c)
            w = -np.inf
            for r in range(n):
                if parts[r] == 1 and parts[(r + 1) % n] == 1:
                    qq = np.roll(q, -r); qq[qq < qq[0]] += 1; qq = qq - qq[0]
                    w = max(w, worst_increase(eta_of(qq, np.roll(c, -r), b)))
            print(f"equilibrium beta={b} n={n}: max increase over all unit pairs = {w:+.3e} (residual {gn:.1e})", flush=True)
