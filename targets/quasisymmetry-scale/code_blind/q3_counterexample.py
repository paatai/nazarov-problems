"""Counterexample to Q3 as written (evidence; the proof in the reconstruction is a compactness argument).

f = -P_n(cos dist(., N)) (zonal, N = north pole).  For theta_{n,1} < s <= theta_{n,2}:
    eps(s) := ratio(f, B(N, s)) = (cos theta_{n,1} - cos s) / (1 - cos s)  -> 0  as s -> theta_{n,1}.
Zeros of f = nodal circles {theta = theta_{n,k}}; by rotation symmetry ratio(f, B(x, 2s)) depends on k only.
Q3 would need a zero x with ratio(f, B(x, 2s)) <= 4 eps(s).  We compute m(s) = min_k ratio(f, B(x_k, 2s)).

Area of {f>0} cap B(x0, R): polar coordinates (rho, alpha) about x0, cos theta = A + B cos alpha,
A = cos t0 cos rho, B = sin t0 sin rho; the alpha-measure of {A + B cos alpha in (a,b)} is
2(arccos p - arccos q), p,q the clipped values of (a-A)/B, (b-A)/B.  1-D adaptive quadrature in rho.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad


def neg_intervals(n):
    """intervals (a,b) of x=cos(theta) in [-1,1] where P_n(x) < 0 (i.e. f > 0)."""
    z = np.sort(roots_legendre(n)[0])[::-1]          # x_1 > x_2 > ... > x_n
    pts = list(z) + [-1.0]
    iv = []
    for k in range(0, n, 2):                           # (x_{k+2}, x_{k+1}) in 1-based labels
        hi = pts[k]
        lo = pts[k + 1]
        iv.append((lo, hi))
    return iv, z


def pos_area_in_disc(iv, t0, R):
    def integrand(rho):
        A = np.cos(t0) * np.cos(rho)
        B = np.sin(t0) * np.sin(rho)
        tot = 0.0
        for a, b in iv:
            if B < 1e-300:
                tot += 2 * np.pi if a < A < b else 0.0
                continue
            p = np.clip((a - A) / B, -1, 1)
            q = np.clip((b - A) / B, -1, 1)
            tot += 2 * (np.arccos(p) - np.arccos(q))
        return tot * np.sin(rho)
    val, err = quad(integrand, 0, min(R, np.pi), limit=2000, epsabs=1e-12, epsrel=1e-10)
    return val


def disc_area(R):
    return 4 * np.pi if R >= np.pi else 2 * np.pi * (1 - np.cos(R))


def run(n, taus):
    iv, z = neg_intervals(n)
    th = np.arccos(z)                                  # nodal colatitudes theta_{n,1} < theta_{n,2} < ...
    th1 = th[0]
    print("n=%d  theta_{n,1}=%.6f" % (n, th1))
    for tau in taus:
        s = th1 * (1 + tau)
        assert n == 1 or s <= th[1]
        eps = (np.cos(th1) - np.cos(s)) / (1 - np.cos(s))
        ratios = [pos_area_in_disc(iv, tk, 2 * s) / disc_area(2 * s) for tk in th]
        m = min(ratios)
        kmin = int(np.argmin(ratios)) + 1
        print("   tau=%.3f s=%.6f  eps=%.5f  4eps=%.5f   min_k ratio(f,B(x_k,2s))=%.5f (k=%d)  %s"
              % (tau, s, eps, 4 * eps, m, kmin, "Q3 FAILS" if m > 4 * eps else "no contradiction"))


if __name__ == "__main__":
    run(1, [0.05])
    for n in (2, 5, 10, 20, 50, 100):
        run(n, [0.01, 0.05])
