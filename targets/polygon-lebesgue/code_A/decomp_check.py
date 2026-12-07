"""Numerical check of the decompositions of Lemma 8 (triangle W_alpha) and Lemma 10 (general polygon).

R = D - Dtilde + sum_Gamma eps(Gamma) e(lam nu s) f_Gamma(t + alpha s) should satisfy iint|R| = O(log lam),
while iint|D| = L_lam grows like log^2 lam. Midpoint Riemann sums on an (R*lam)^2 grid of [-1/2,1/2]^2.
Usage: OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 python3 decomp_check.py > decomp_check.txt
"""
import math
import numpy as np


def e(x):
    return np.exp(2j * np.pi * x)


def frac(x):
    return x - math.floor(x)


def dtilde_gauss_green(verts, lam, T, S):
    """lam^2 * hat(chi_W)(lam t, lam s) for a polygon with counterclockwise vertices."""
    z1, z2 = lam * T, lam * S
    nz = z1 * z1 + z2 * z2
    out = np.zeros(T.shape, dtype=complex)
    k = len(verts)
    for i in range(k):
        P, Q = verts[i], verts[(i + 1) % k]
        dx, dy = Q[0] - P[0], Q[1] - P[1]
        num = z1 * dy - z2 * dx
        den = z1 * dx + z2 * dy
        out += num / (2j * np.pi * den) * (e(Q[0] * z1 + Q[1] * z2) - e(P[0] * z1 + P[1] * z2))
    return lam * lam * out / (2j * np.pi * nz)


def run_polygon(name, verts, sides, lo_hi, lam, R=4):
    """sides: list of (eps, alpha, nu, a, b); lo_hi(m) -> (lo, hi) lattice range in column m (empty if lo > hi)."""
    M = R * lam
    u = (np.arange(M) + 0.5) / M - 0.5
    T, S = np.meshgrid(u, u, indexing="ij")
    ms = np.arange(-2 * lam, 2 * lam + 1)
    cols = [(m, *lo_hi(m)) for m in ms]
    cols = [(m, lo, hi) for (m, lo, hi) in cols if lo <= hi]
    mm = np.array([c[0] for c in cols])
    A = e(np.outer(u, mm))
    es1 = e(u) - 1
    B = np.array([(e((hi + 1) * u) - e(lo * u)) / es1 for (_, lo, hi) in cols])
    D = A @ B
    Dt = dtilde_gauss_green(verts, lam, T, S)
    corr = np.zeros_like(D)
    fnorms = []
    for (eps, al, nu, a, b) in sides:
        m1, m2 = math.ceil(a * lam), math.floor(b * lam)
        mr = np.arange(m1, m2 + 1)
        coef = np.array([frac(al * m + lam * nu) for m in mr])
        Af = e(np.outer(u, mr))
        Bf = coef[:, None] * e(np.outer(al * mr + lam * nu, u))
        corr += eps * (Af @ Bf)
        fn = np.abs(Af @ coef).mean()
        fnorms.append(fn)
    Rr = D - Dt + corr
    dA = 1.0 / M ** 2
    LR = np.abs(Rr).sum() * dA
    LD = np.abs(D).sum() * dA
    LDt = np.abs(Dt).sum() * dA
    print(f"{name} lam={lam:5d} log={math.log(lam):6.3f} L_lam={LD:9.4f} iint|Dt|={LDt:9.4f} "
          f"sum||f||={sum(fnorms):8.4f} iint|R|={LR:7.4f} L-Dt-sum||f||={LD - LDt - sum(fnorms):8.4f}",
          flush=True)


def main():
    phi = (math.sqrt(5) - 1) / 2
    # Triangle W_alpha = {0 <= y <= alpha x <= alpha}: vertices (0,0),(1,0),(1,alpha); sides: bottom y=0 (rational),
    # top y = alpha x (eps=+1); the vertical side has no term.
    al = phi
    verts = [(0.0, 0.0), (1.0, 0.0), (1.0, al)]
    sides = [(-1, 0.0, 0.0, 0.0, 1.0), (+1, al, 0.0, 0.0, 1.0)]

    def lohi_tri(m, lam):
        if m < 0 or m > lam:
            return (1, 0)
        return (0, math.floor(al * m))

    for lam in (25, 50, 100, 200, 400):
        run_polygon("W_golden", verts, sides, lambda m, lam=lam: lohi_tri(m, lam), lam)

    # Triangle with three irrational slopes: O=(0,0), A=(1,a1), B on y=a2 x and on y=a1+a3(x-1).
    a1, a2, a3 = phi, math.sqrt(2), -(math.sqrt(3) - 1)
    xB = (a1 - a3) / (a2 - a3)
    yB = a2 * xB
    verts3 = [(0.0, 0.0), (1.0, a1), (xB, yB)]
    nu3 = a1 - a3
    sides3 = [(-1, a1, 0.0, 0.0, 1.0), (+1, a2, 0.0, 0.0, xB), (+1, a3, nu3, xB, 1.0)]

    def lohi_3(m, lam):
        if m < 0 or m > lam:
            return (1, 0)
        lo = math.ceil(a1 * m)
        top = a2 * m if m <= xB * lam else a1 * lam + a3 * (m - lam)
        return (lo, math.floor(top))

    for lam in (25, 50, 100, 200, 400):
        run_polygon("T_3irr ", verts3, sides3, lambda m, lam=lam: lohi_3(m, lam), lam)


if __name__ == "__main__":
    main()
