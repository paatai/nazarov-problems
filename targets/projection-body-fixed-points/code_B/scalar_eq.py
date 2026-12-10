"""Scalar form of Pi K = c K for zonoids of revolution (constructor B).

Generating density g(v) = psi(v_3^2) w.r.t. surface measure on S^2, h(u) = int |<u,v>| g(v) dsigma(v).
For u at polar angle theta, sigma = sin^2 theta:
    M_22(u) = pi * W(sigma),  W(s) = int_0^1 (2/pi) sqrt((1-x)/x) psi(s x) dx      (rotational radius / 2pi)
    M_11(u) = pi * U(sigma),  U(s) = int_0^1 (2/pi) sqrt(x/(1-x)) psi(s x) dx      (meridional radius / 2pi)
    nabla^2 h + h I = 2 M_g(u),  generating density of Pi K = 2 det M_g = 2 pi^2 U W.
Pi K = 2 pi^2 K  <=>  psi(1 - sigma) = U(sigma) W(sigma)  (the ball is psi = 1).

Checks performed here:
  (1) ball, (2) ellipsoids of revolution against closed-form principal radii,
  (3) a non-ellipsoidal density against the independent discretisation RevGrid of code_A,
  (4) U = W + 2 sigma W'  and  sigma W^2 = int_{1-sigma}^1 psi  identities.
"""
import json
import os
import sys

import numpy as np
from scipy.special import roots_jacobi

HERE = os.path.dirname(os.path.abspath(__file__))

_NQ = 200
_xw, _ww = roots_jacobi(_NQ, 0.5, -0.5)   # weight (1-xi)^{1/2} (1+xi)^{-1/2}
_xu, _wu = roots_jacobi(_NQ, -0.5, 0.5)   # weight (1-xi)^{-1/2} (1+xi)^{1/2}
XW = 0.5 * (1 + _xw); WW = _ww * 0.5 * (2 / np.pi)   # int_0^1 sqrt((1-x)/x) f(x) dx  (Jacobian 1/2)
XU = 0.5 * (1 + _xu); WU = _wu * 0.5 * (2 / np.pi)


def W_of(psi, s):
    s = np.atleast_1d(s)
    return np.array([np.dot(WW, psi(si * XW)) for si in s])


def U_of(psi, s):
    s = np.atleast_1d(s)
    return np.array([np.dot(WU, psi(si * XU)) for si in s])


def residual(psi, s):
    return psi(1 - s) - U_of(psi, s) * W_of(psi, s)


def check_ball():
    s = np.linspace(0, 1, 11)
    one = lambda t: np.ones_like(t)
    return {"W": W_of(one, s).tolist(), "U": U_of(one, s).tolist(),
            "max_residual": float(np.max(np.abs(residual(one, s))))}


def check_ellipsoid(al, be):
    """psi_E(t) = ((1-t)/al^2 + t/be^2)^-2 is the generating density of 2 pi al^2 be * diag(al,al,be) B."""
    psi = lambda t: ((1 - t) / al ** 2 + t / be ** 2) ** -2
    s = np.linspace(0.0, 1.0, 21)
    q = al ** 2 * s + be ** 2 * (1 - s)
    W_exact = al ** 4 * be / np.sqrt(q)
    U_exact = al ** 4 * be ** 3 / q ** 1.5
    return {"alpha": al, "beta": be,
            "max_err_W": float(np.max(np.abs(W_of(psi, s) - W_exact))),
            "max_err_U": float(np.max(np.abs(U_of(psi, s) - U_exact)))}


def check_identities(psi, name):
    s = np.linspace(0.02, 0.98, 25)
    h = 1e-5
    W = W_of(psi, s); U = U_of(psi, s)
    dW = (W_of(psi, s + h) - W_of(psi, s - h)) / (2 * h)
    # sigma W^2 versus int_{1-sigma}^1 of U W(1-t)... the identity (sigma W^2)' = U W
    d_sW2 = ((s + h) * W_of(psi, s + h) ** 2 - (s - h) * W_of(psi, s - h) ** 2) / (2 * h)
    return {"name": name,
            "max_|U-(W+2sW')|": float(np.max(np.abs(U - (W + 2 * s * dW)))),
            "max_|(sW^2)'-UW|": float(np.max(np.abs(d_sW2 - U * W)))}


def check_against_revgrid(psi, N=120, Nphi=512, sub=3):
    sys.path.insert(0, os.path.join(HERE, "..", "code_A"))
    from rev_zonoid import RevGrid
    G = RevGrid(N=N, Nphi=Nphi, sub=sub)
    # cell masses of mu (folded to the upper hemisphere): int_cell psi(cos^2 th) * 4 pi sin th dth
    edges = G.edges
    m = np.zeros(N)
    xg, wg = np.polynomial.legendre.leggauss(12)
    for k in range(N):
        a, b = edges[k], edges[k + 1]
        th = 0.5 * (a + b) + 0.5 * (b - a) * xg
        m[k] = np.sum(0.5 * (b - a) * wg * psi(np.cos(th) ** 2) * 4 * np.pi * np.sin(th))
    A2, B2, md = G.pi_step(0.0, 0.0, m)
    pred = np.zeros(N)
    for k in range(N):
        a, b = edges[k], edges[k + 1]
        th = 0.5 * (a + b) + 0.5 * (b - a) * xg
        sig = np.sin(th) ** 2
        dens = 2 * np.pi ** 2 * U_of(psi, sig) * W_of(psi, sig)
        pred[k] = np.sum(0.5 * (b - a) * wg * dens * 4 * np.pi * np.sin(th))
    rel = np.abs(md - pred) / np.max(pred)
    # cumulative comparison (binning noise of RevGrid averages out)
    cum_rel = np.max(np.abs(np.cumsum(md) - np.cumsum(pred))) / np.sum(pred)
    return {"N": N, "Nphi": Nphi, "sub": sub, "singular_parts": [A2, B2],
            "max_rel_cell_err": float(np.max(rel)), "median_rel_cell_err": float(np.median(rel)),
            "max_rel_cumulative_err": float(cum_rel),
            "total_mass_revgrid": float(np.sum(md)), "total_mass_scalar": float(np.sum(pred))}


if __name__ == "__main__":
    out = {"ball": check_ball(),
           "ellipsoids": [check_ellipsoid(1.0, 0.5), check_ellipsoid(0.7, 1.6), check_ellipsoid(1.3, 1.0)],
           "identities": [check_identities(lambda t: 1 + 0.5 * t - 0.3 * t ** 2, "1+t/2-0.3t^2"),
                          check_identities(lambda t: np.exp(np.sin(3 * t)), "exp(sin 3t)")],
           "revgrid": [check_against_revgrid(lambda t: 1 + 0.5 * t - 0.3 * t ** 2),
                       check_against_revgrid(lambda t: np.exp(np.sin(3 * t)))]}
    with open(os.path.join(HERE, "scalar_eq.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))
