"""Independent solver for (E): psi(1-s) = U(s) W(s) on [0,1] (paper audit 1, version 2).

    W(s) = (2/pi) int_0^1 sqrt((1-x)/x) psi(s x) dx,   U(s) = (2/pi) int_0^1 sqrt(x/(1-x)) psi(s x) dx.

The discretization differs from the three passes of the record:
  * psi is a polynomial of degree N, represented by its values at the N+1 Gauss-Legendre nodes of [0,1]
    (Legendre interpolation; collocation of (E) at the same nodes, so psi(1 - tau_i) is a permutation);
  * W and U are computed with the tanh-sinh (double exponential) rule in x, with the singular weights evaluated
    in complementary form near both endpoints;
  * the off-grid residuals use adaptive quadrature with algebraic endpoint weights (modified Clenshaw-Curtis
    moments), at random points, in double precision.
Starts are the stored solutions of ../code, interpolated to the new nodes and then perturbed, so that Newton has to
find the solution of the new discrete system. Output: indep_E_solver.json in this directory.

Run: OMP_NUM_THREADS=2 nice -n 10 python3 -B indep_E_solver.py
"""
import json
import os
import sys
import time

import numpy as np
from numpy.polynomial import chebyshev as C
from numpy.polynomial import legendre as L
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "..", "code")


def tanh_sinh(h, tmax=4.6):
    """Nodes x in (0,1), 1-x, and weights dx for int_0^1 f(x) dx.

    With the weight x^(-1/2) the transformed integrand decays only like exp(-(pi/2) sinh(tau)), so the window
    must reach sinh(tau) ~ 50 (tau ~ 4.6) for double precision; tau_max = 3.3 leaves an error near 1e-9.
    """
    k = np.arange(-int(tmax / h), int(tmax / h) + 1)
    tau = k * h
    a = 0.5 * np.pi * np.sinh(tau)
    x = 1.0 / (1.0 + np.exp(-2 * a))  # (1 + tanh a)/2
    xc = 1.0 / (1.0 + np.exp(2 * a))  # 1 - x, computed without cancellation
    dx = h * 0.5 * np.pi * np.cosh(tau) / (2 * np.cosh(a) ** 2)
    keep = (x > 0) & (xc > 0) & (dx > 0)
    return x[keep], xc[keep], dx[keep]


class Disc:
    def __init__(self, N, h=None):
        self.N = N
        xi, wi = L.leggauss(N + 1)
        self.tau = (xi + 1) / 2  # nodes on [0,1], symmetric: tau[N-i] = 1 - tau[i]
        self.wtau = wi / 2
        # discrete Legendre transform: values at tau -> Legendre coefficients (exact for degree <= N)
        V = L.legvander(xi, N)  # V[i,k] = P_k(xi_i)
        self.T = (V * wi[:, None]).T * ((2 * np.arange(N + 1) + 1) / 2)[:, None]
        h = h or min(0.02, 2.0 / N)
        x, xc, dx = tanh_sinh(h)
        wW = (2 / np.pi) * np.sqrt(xc / x) * dx
        wU = (2 / np.pi) * np.sqrt(x / xc) * dx
        self.nq = x.size
        # A[i,k] = sum_q w_q P_k(2 tau_i x_q - 1), by the three-term recurrence on the (i,q) grid
        y = 2 * self.tau[:, None] * x[None, :] - 1
        AW = np.empty((N + 1, N + 1))
        AU = np.empty((N + 1, N + 1))
        p0, p1 = np.ones_like(y), y.copy()
        AW[:, 0], AU[:, 0] = p0 @ wW, p0 @ wU
        if N >= 1:
            AW[:, 1], AU[:, 1] = p1 @ wW, p1 @ wU
        for k in range(1, N):
            p0, p1 = p1, ((2 * k + 1) * y * p1 - k * p0) / (k + 1)
            AW[:, k + 1], AU[:, k + 1] = p1 @ wW, p1 @ wU
        self.MW, self.MU = AW @ self.T, AU @ self.T

    def coef(self, v):
        return self.T @ v

    def ev(self, v, t):
        return L.legval(2 * np.asarray(t) - 1, self.coef(v))

    def F(self, v):
        return v[::-1] - (self.MW @ v) * (self.MU @ v)

    def J(self, v):
        P = np.eye(self.N + 1)[::-1]
        return P - (self.MU @ v)[:, None] * self.MW - (self.MW @ v)[:, None] * self.MU


def newton(D, v, maxit=60, tol=1e-13):
    hist = []
    for it in range(maxit):
        r = D.F(v)
        nr = np.max(np.abs(r)) / max(1.0, np.max(np.abs(v)) ** 2)
        hist.append(nr)
        if nr < tol:
            return v, True, it, hist
        dv = np.linalg.solve(D.J(v), -r)
        lam = 1.0
        while lam > 1e-4:  # damping on the relative max-residual
            vn = v + lam * dv
            rn = np.max(np.abs(D.F(vn))) / max(1.0, np.max(np.abs(vn)) ** 2)
            if rn < nr or lam < 1e-3:
                break
            lam /= 2
        v = vn
    return v, False, maxit, hist


def W_U_adaptive(psi, s):
    """W(s), U(s) by adaptive quadrature with algebraic endpoint weights."""
    w = quad(lambda x: psi(s * x), 0, 1, weight="alg", wvar=(-0.5, 0.5), limit=400, epsabs=1e-14, epsrel=1e-13)[0]
    u = quad(lambda x: psi(s * x), 0, 1, weight="alg", wvar=(0.5, -0.5), limit=400, epsabs=1e-14, epsrel=1e-13)[0]
    return 2 / np.pi * w, 2 / np.pi * u


def stored(fn):
    p = np.load(os.path.join(CODE, fn))
    N = p.size - 1
    t = (1 - np.cos(np.arange(N + 1) * np.pi / N)) / 2
    t = (t + (1 - t[::-1])) / 2
    c = C.chebfit(2 * t - 1, p, N)
    return lambda y: C.chebval(2 * np.asarray(y) - 1, c)


def features(D, v, rng):
    c = D.coef(v)
    f = lambda t: L.legval(2 * np.asarray(t) - 1, c)  # noqa: E731
    r = L.legroots(c)
    z = np.sort(((r[(np.abs(r.imag) < 1e-9) & (np.abs(r.real) <= 1)].real) + 1) / 2)
    tt = np.linspace(0, 1, 200001)
    vals = f(tt)
    j = int(np.argmin(vals))
    lo, hi = max(0, j - 2), min(tt.size - 1, j + 2)
    tf = np.linspace(tt[lo], tt[hi], 20001)
    vf = f(tf)
    integ = L.legval(1.0, L.legint(c, lbnd=-1)) / 2  # int_0^1 psi dt
    # signs of W and U on a grid of s, with the tanh-sinh rule
    x, xc, dx = tanh_sinh(min(0.02, 2.0 / D.N))
    wW = (2 / np.pi) * np.sqrt(xc / x) * dx
    wU = (2 / np.pi) * np.sqrt(x / xc) * dx
    ss = np.linspace(0, 1, 4001)
    Wg = np.array([f(s * x) @ wW for s in ss])
    Ug = np.array([f(s * x) @ wU for s in ss])
    sc = lambda g: [float(ss[i] - g[i] * (ss[i + 1] - ss[i]) / (g[i + 1] - g[i]))  # noqa: E731
                    for i in np.nonzero(np.sign(g[1:]) != np.sign(g[:-1]))[0]]
    # off-grid residuals with adaptive quadrature
    pts = np.concatenate([[0.0, 1.0], rng.random(38)])
    res = []
    for s in pts:
        w_, u_ = W_U_adaptive(f, s)
        res.append(abs(f(1 - s) - w_ * u_))
    sv = np.linalg.svd(D.J(v), compute_uv=False)
    return dict(psi0=float(f(0.0)), psi1=float(f(1.0)), psi1_minus_psi0sq=float(f(1.0) - f(0.0) ** 2),
                zeros=[float(a) for a in z], min=float(vf.min()), argmin=float(tf[np.argmin(vf)]),
                integral=float(integ), W_range=[float(Wg.min()), float(Wg.max())], sign_changes_W=sc(Wg),
                sign_changes_U=sc(Ug), max_abs_psi=float(np.abs(vals).max()),
                offgrid_res_E_adaptive=float(max(res)),
                offgrid_res_E_rel=float(max(res) / np.abs(vals).max() ** 2), sigma_min_J=float(sv[-1]),
                cheb_tail=float(np.max(np.abs(C.chebfit(2 * tt[::50] - 1, vals[::50], D.N)[-6:]))))


def main():
    rng = np.random.default_rng(20261210)
    cases = [("S1", "r8_search_N32_seed0_sol2_N256.npy", [64, 96, 128]),
             ("S2", "r8_search_N32_seed0_sol3_N256.npy", [48, 64, 96]),
             ("S3", "r8_search_N32_seed0_sol1_N256.npy", [96, 128, 160]),
             ("S4", "r8_search_osc_N96_seed22_sol1_N320.npy", [256, 288, 320])]
    out = {"description": __doc__.strip().splitlines()[0]}
    # quadrature sanity: W[t^k] = b_k s^k, U[t^k] = (2k+1) b_k s^k, b_k = C_k / 4^k
    from math import comb
    D = Disc(40)
    worst = 0.0
    for k in range(0, 21):
        v = D.tau ** k
        bk = comb(2 * k, k) / (k + 1) / 4 ** k
        worst = max(worst, np.max(np.abs(D.MW @ v - bk * D.tau ** k)), np.max(np.abs(D.MU @ v - (2 * k + 1) * bk * D.tau ** k)))
    out["quadrature_check_monomials_k<=20_maxerr"] = float(worst)
    out["ball_residual"] = float(np.max(np.abs(D.F(np.ones(41)))))
    for name, fn, Ns in cases:
        f0 = stored(fn)
        rec = {}
        prev = None
        for N in Ns:
            t0 = time.time()
            D = Disc(N)
            v0 = f0(D.tau) * (1 + 0.03 * np.sin(5 * D.tau + 1)) if prev is None else prev(D.tau)
            v, ok, it, hist = newton(D, v0)
            r = {"N": N, "quad_nodes": int(D.nq), "converged": ok, "iterations": it,
                 "residual_history": [float(x) for x in hist[:12]], "seconds": round(time.time() - t0, 1)}
            r.update(features(D, v, rng))
            r["diff_psi0_vs_stored"] = float(r["psi0"] - f0(0.0))
            rec[f"N={N}"] = r
            c = D.coef(v)
            prev = lambda y, c=c: L.legval(2 * np.asarray(y) - 1, c)  # noqa: E731
            print(name, N, ok, it, "psi0=%.15f" % r["psi0"], "int=%.10f" % r["integral"],
                  "min=%.10f at %.6f" % (r["min"], r["argmin"]), "zeros", np.round(r["zeros"], 9),
                  "res_adapt=%.1e (rel %.1e)" % (r["offgrid_res_E_adaptive"], r["offgrid_res_E_rel"]),
                  "sigma_min=%.2e" % r["sigma_min_J"], "Wrange", np.round(r["W_range"], 4),
                  "U changes", np.round(r["sign_changes_U"], 6), "W changes", r["sign_changes_W"], flush=True)
        out[name] = rec
    with open(os.path.join(HERE, "indep_E_solver.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()
