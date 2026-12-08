r"""Single-window discrete Remez constants for exponential sums (constructor_B.md, section 3.6 and Remark B9a).

Window {0,...,Q-1}, gap G = a block of g = ceil(rho*Q) consecutive integers, either centred ("interior") or at the
start ("endpoint"). For frequencies theta_1..theta_n in [0,1) compute by LP (circumscribed 32-gon, as in remez_ep.py)
    V(theta) ~ max { |p(N0)| : p(N) = sum_k c_k exp(2 pi i theta_k N), |p(N)| <= 1 for N in window \ G },
N0 = the gap point farthest from the good set. Reference: the same problem for real polynomials of degree n-1
(exact LP in a Chebyshev basis). Single-threaded, runtime about two minutes.
"""
import sys
import numpy as np
from scipy.optimize import linprog, minimize

NANG = 32
Q = 64


def gap_setup(rho, kind):
    g = int(np.ceil(rho * Q))
    if kind == "interior":
        a = (Q - g) // 2
    else:
        a = 0
    gap = np.arange(a, a + g)
    good = np.setdiff1d(np.arange(Q), gap)
    n0 = gap[len(gap) // 2] if kind == "interior" else 0
    return good, n0


def lp_exp(theta, good, n0):
    theta = np.asarray(theta, float)
    n = len(theta)
    phis = 2 * np.pi * np.arange(NANG) / NANG
    arg = 2 * np.pi * theta[None, None, :] * (good[:, None, None] - n0) - phis[None, :, None]
    A = np.concatenate([np.cos(arg), -np.sin(arg)], axis=2).reshape(-1, 2 * n)
    res = linprog(np.concatenate([-np.ones(n), np.zeros(n)]), A_ub=A, b_ub=np.ones(len(A)),
                  bounds=[(None, None)] * (2 * n), method="highs")
    return -res.fun if res.status == 0 else np.nan


def lp_poly(n, good, n0):
    y = lambda N: (2.0 * N / (Q - 1)) - 1.0
    B = np.polynomial.chebyshev.chebvander(y(good.astype(float)), n - 1)
    b0 = np.polynomial.chebyshev.chebvander(np.array([y(float(n0))]), n - 1)[0]
    A = np.vstack([B, -B])
    res = linprog(-b0, A_ub=A, b_ub=np.ones(len(A)), bounds=[(None, None)] * n, method="highs")
    return -res.fun


def search(n, good, n0, rng, nrand=150):
    best, bt = 0.0, None
    for _ in range(nrand):
        th = rng.uniform(0, 1, n)
        if n > 1 and np.min(np.diff(np.sort(th))) < 1e-3:
            continue
        v = lp_exp(th, good, n0)
        if v > best:
            best, bt = v, th
    for scale in (0.02, 0.005):
        th = scale * np.arange(n)
        v = lp_exp(th, good, n0)
        if v > best:
            best, bt = v, th
    f = lambda t: -lp_exp(np.mod(t, 1.0), good, n0)
    r = minimize(f, bt, method="Nelder-Mead", options={"maxiter": 150, "xatol": 1e-4, "fatol": 1e-4})
    if -r.fun > best:
        best, bt = -r.fun, np.mod(r.x, 1.0)
    return best, bt


def main():
    rng = np.random.default_rng(2026)
    print(f"Q={Q}, 1/cos(pi/{NANG})={1/np.cos(np.pi/NANG):.4f}")
    print(" kind      n   rho     poly(exact)   best exp-sum LP   ratio   e^{n rho}   e^{2(n-1)sqrt(rho/(1-rho))}")
    for kind in ("interior", "endpoint"):
        for n in (2, 3, 4, 5, 6):
            rho = 1.0 / (n + 1)
            good, n0 = gap_setup(rho, kind)
            vp = lp_poly(n, good, n0)
            best, bt = search(n, good, n0, rng)
            print(f"{kind:9s} {n:2d}  {rho:5.3f}  {vp:12.4f}  {best:14.4f}  {best/vp:8.4f}  {np.exp(n*rho):8.4f}"
                  f"  {np.exp(2*(n-1)*np.sqrt(rho/(1-rho))):10.4f}   theta*={np.round(np.sort(bt),3)}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
