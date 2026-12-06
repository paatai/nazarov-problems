"""LP design of a candidate supersolution S (floating point; design only, not a proof).

S = 1 - A^{-1} on [0,1] (paper's identity), S = C Phi on [x*, inf),
S = sigma(Phi(x)) on [1, x*] with sigma piecewise linear in u = Phi(x) on knots.
Sampled Bellman constraints S(x) - (S(x-)+S(x+))/2 >= marg(x,tau) are linear in (sigma, C).
Constraint generation over a fine (x,tau) sample.  Minimise C.
"""
import sys
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from explore1 import Phi, bridge

S3 = np.sqrt(3.0)
tB, AB = bridge(22)


def B01(y):
    return 1.0 - np.interp(y, AB, tB)


class Design:
    def __init__(self, N=200, xstar=S3, grading=1.0):
        self.xs = xstar
        z = np.linspace(0, 1, N + 1) ** grading
        self.xi = 1.0 + (xstar - 1.0) * z        # knots in x
        self.u = Phi(self.xi)                     # decreasing in i
        self.N = N
        self.nv = N + 2                           # sigma_0..sigma_N, C   (sigma_0 at x=1 fixed 1/2)

    def rows(self, y):
        """linear representation of S(y): returns (cols, vals, const) per point (vectorised)."""
        y = np.asarray(y, dtype=float)
        n = len(y)
        cols = np.full((n, 2), 0, dtype=int)
        vals = np.zeros((n, 2))
        const = np.zeros(n)
        lo = y <= 1.0
        hi = y >= self.xs
        mid = ~(lo | hi)
        const[lo] = B01(y[lo])
        cols[hi, 0] = self.N + 1
        vals[hi, 0] = Phi(y[hi])
        ym = y[mid]
        k = np.clip(np.searchsorted(self.xi, ym) - 1, 0, self.N - 1)
        uu = Phi(ym)
        w = (uu - self.u[k]) / (self.u[k + 1] - self.u[k])
        cols[mid, 0] = k
        cols[mid, 1] = k + 1
        vals[mid, 0] = 1 - w
        vals[mid, 1] = w
        return cols, vals, const

    def constraint_matrix(self, X, T, marg):
        """rows: S(x) - (S(x-)+S(x+))/2 >= marg   ->  -(...) <= -marg + consts."""
        sq = np.sqrt(1 - T ** 2)
        xm = (X - T) / sq
        xp = (X + T) / sq
        n = len(X)
        c0, v0, k0 = self.rows(X)
        c1, v1, k1 = self.rows(xm)
        c2, v2, k2 = self.rows(xp)
        R = np.repeat(np.arange(n), 6)
        Cc = np.concatenate([c0, c1, c2], axis=1).ravel()
        V = np.concatenate([v0, -0.5 * v1, -0.5 * v2], axis=1).ravel()
        A = sp.csr_matrix((-V, (R, Cc)), shape=(n, self.nv))
        b = -marg + (k0 - 0.5 * (k1 + k2))
        return A, b

    def solve(self, X, T, marg, extra=True):
        A, b = self.constraint_matrix(X, T, marg)
        rows_A = [A]
        rows_b = [b]
        # sigma concave in u: slopes nonincreasing as u increases (i decreasing in u ...)
        # knots: i=0 at x=1 (largest u), i=N at x*. slope_i between i and i+1 (u decreasing with i).
        # concavity in u  <=>  slope(u) nonincreasing in u  <=> slope_{i} >= slope_{i-1} with slope in d sigma/du
        N = self.N
        du = self.u[1:] - self.u[:-1]   # negative (u decreases with i)
        rr, cc, vv = [], [], []
        # slope_i = (s_{i+1}-s_i)/du_i ; concavity in u <=> slope_{i-1} - slope_i <= 0
        for i in range(1, N):
            r = i - 1
            rr += [r, r, r]
            cc += [i + 1, i, i - 1]
            vv += [-1 / du[i], 1 / du[i - 1] + 1 / du[i], -1 / du[i - 1]]
        # kink at x*: slope_{N-1} <= C
        rr += [N - 1, N - 1, N - 1]
        cc += [N, N - 1, N + 1]
        vv += [1 / du[N - 1], -1 / du[N - 1], -1.0]
        Ccv = sp.csr_matrix((vv, (rr, cc)), shape=(N, self.nv))
        rows_A.append(Ccv)
        rows_b.append(np.zeros(N))
        Aub = sp.vstack(rows_A).tocsr()
        bub = np.concatenate(rows_b)
        # equality: sigma_0 = 1/2 ; sigma_N = C * Phi(x*)
        Aeq = sp.csr_matrix(([1.0, 1.0, -Phi(self.xs)], ([0, 1, 1], [0, N, N + 1])), shape=(2, self.nv))
        beq = np.array([0.5, 0.0])
        cost = np.zeros(self.nv)
        cost[-1] = 1.0
        bounds = [(0, 1)] * (N + 1) + [(1.0, 3.0)]
        res = linprog(cost, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method="highs")
        return res

    def S(self, y, z):
        y = np.asarray(y, dtype=float)
        c, v, k = self.rows(y)
        return k + (v * z[c]).sum(axis=1)


def violations(D, z, X, T, marg):
    sq = np.sqrt(1 - T ** 2)
    F = D.S(X, z) - 0.5 * (D.S((X - T) / sq, z) + D.S((X + T) / sq, z)) - marg
    return F


def run(N=200, m0=0.0, nx=1200, nt=1500, xstar=S3, iters=30, verbose=True):
    D = Design(N=N, xstar=xstar)
    # fine sample
    xf = np.linspace(1.0, xstar, nx + 1)[1:-1]
    tf = np.concatenate([np.linspace(0, 0.05, nt // 3 + 1)[1:], np.linspace(0.05, 0.999, 2 * nt // 3)])
    XX, TT = np.meshgrid(xf, tf, indexing="ij")
    XX = XX.ravel(); TT = TT.ravel()
    margf = m0 * np.minimum(1.0, (TT / 0.05) ** 2)
    # initial coarse sample
    idx = np.random.default_rng(0).choice(len(XX), 20000, replace=False)
    active = set(idx.tolist())
    for it in range(iters):
        ii = np.array(sorted(active))
        res = D.solve(XX[ii], TT[ii], margf[ii])
        if res.status != 0:
            print("LP status", res.status, res.message)
            return None
        z = res.x
        F = violations(D, z, XX, TT, margf)
        bad = np.where(F < -1e-11)[0]
        if verbose:
            print(f"it {it}: C={z[-1]:.10f}  active={len(ii)}  violated={len(bad)}  minF={F.min():.3e}", flush=True)
        if len(bad) == 0:
            break
        # add worst violations per x
        order = bad[np.argsort(F[bad])]
        add = order[:20000]
        active.update(add.tolist())
    return D, z


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    m0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    out = run(N=N, m0=m0)
    if out is not None:
        D, z = out
        np.savez(f"/tmp/lp_N{N}_m{m0:g}.npz", xi=D.xi, z=z)
        print("C_LP =", z[-1])
