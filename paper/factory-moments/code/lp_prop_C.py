"""Numerical check (evidence only, Section 8 of main.tex): the mechanism of Proposition C(b).

Relaxed LP. Unknowns: degree-2^i Bernstein coefficients of h_{2^i}, i = 0..J. Constraints (all used by the proof of
Prop. C(b), nothing else): coefficients in [0,1]; dyadic consistency h_{2^{i+1}} <=_{2^{i+1}} h_{2^i};
f0 <= h_{2^i} <= f0 + M 2^{-i alpha} on a fine grid. Objective: minimise h_{2^J}(1/2) - f0(1/2).
Prop. C(b) predicts min >= c_8(M) 2^{-J alpha} with c_8 independent of J, i.e. the column 'min*n^alpha' bounded below.
As a control, the same LP for a smooth f (no cusp) should give min*n^alpha -> 0.
"""
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix, vstack, hstack
from scipy.special import gammaln


def bern_matrix(m, y):
    k = np.arange(m + 1)
    lc = gammaln(m + 1) - gammaln(k + 1) - gammaln(m - k + 1)
    y = np.asarray(y, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        A = lc[None, :] + k[None, :] * np.log(y)[:, None] + (m - k)[None, :] * np.log1p(-y)[:, None]
    A = np.where(np.isnan(A), -np.inf, A)
    out = np.exp(A)
    out[y == 0, :] = 0.0
    out[y == 0, 0] = 1.0
    out[y == 1, :] = 0.0
    out[y == 1, m] = 1.0
    return out


def elev_matrix(n, m):
    """E[k, j] = H_{n,m}(k, j) = C(m,j) C(n-m,k-j) / C(n,k)  (degree m -> degree n)."""
    k = np.arange(n + 1)[:, None]
    j = np.arange(m + 1)[None, :]

    def lC(a, b):
        with np.errstate(invalid="ignore"):
            r = gammaln(a + 1) - gammaln(b + 1) - gammaln(a - b + 1)
        return np.where((b < 0) | (b > a), -np.inf, r)

    return np.exp(lC(m, j) + lC(n - m, k - j) - lC(n, k))


def solve(f, J, M, alpha, ngrid=1500):
    degs = [2 ** i for i in range(J + 1)]
    offs = np.cumsum([0] + [d + 1 for d in degs])
    nv = offs[-1]
    y = np.unique(np.concatenate([np.linspace(0, 1, ngrid), 0.5 + np.linspace(-0.02, 0.02, 801)]))
    fy = f(y)
    rows, rhs = [], []
    for i, d in enumerate(degs):
        B = bern_matrix(d, y)
        blk = lil_matrix((len(y), nv))
        blk[:, offs[i]:offs[i + 1]] = B
        blk = csr_matrix(blk)
        rows.append(-blk); rhs.append(-fy)                       # h >= f
        rows.append(blk); rhs.append(fy + M * 2.0 ** (-i * alpha))  # h <= f + M 2^{-i alpha}
    for i in range(J):
        d, d2 = degs[i], degs[i + 1]
        E = elev_matrix(d2, d)
        blk = lil_matrix((d2 + 1, nv))
        blk[:, offs[i]:offs[i + 1]] = -E      # -(elevated h_d) + h_{d2} <= 0
        blk[:, offs[i + 1]:offs[i + 2]] = np.eye(d2 + 1)
        rows.append(csr_matrix(blk)); rhs.append(np.zeros(d2 + 1))
    A = vstack(rows).tocsr()
    b = np.concatenate(rhs)
    c = np.zeros(nv)
    c[offs[J]:offs[J + 1]] = bern_matrix(degs[J], np.array([0.5]))[0]
    res = linprog(c, A_ub=A, b_ub=b, bounds=[(0, 1)] * nv, method="highs")
    if res.status != 0:
        return None
    return res.fun - f(np.array([0.5]))[0]


if __name__ == "__main__":
    alpha = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    Ms = [float(s) for s in sys.argv[2].split(",")] if len(sys.argv) > 2 else [1.0, 4.0]
    Js = range(int(sys.argv[3]), int(sys.argv[4]) + 1) if len(sys.argv) > 4 else range(1, 9)
    control = (sys.argv[5] == "1") if len(sys.argv) > 5 else True
    cc = 0.5 * 2 ** (2 * alpha - 1)
    f0 = lambda x: 0.5 + cc * np.abs(x - 0.5) ** (2 * alpha)
    fs = lambda x: 0.5 + 0.25 * (x - 0.5) ** 2 + 0.1 * np.sin(3 * x)  # smooth control
    print(f"Prop. C(b) LP: alpha={alpha}, f0 = 1/2 + {cc:.3f}|x-1/2|^(2 alpha); columns: J, n=2^J, min(h_n(1/2)-f(1/2)), min*n^alpha")
    fams = [("cusp f0", f0), ("smooth control", fs)] if control else [("cusp f0", f0)]
    for M in Ms:
        for name, f in fams:
            print(f"  M={M}  {name}")
            for J in Js:
                v = solve(f, J, M, alpha)
                if v is None:
                    print(f"    J={J:2d}  infeasible")
                else:
                    print(f"    J={J:2d}  n={2**J:4d}  min={v:.3e}  min*n^alpha={v * 2 ** (J * alpha):.4f}", flush=True)
