#!/usr/bin/env python3
"""Hostile audit A2: independent checks of h and of its Cameron-Martin norm (step (1) of Proposition 6.1).

h = T c_n int_{S^m} sigma(y) (y.x)^n dy, sigma = sgn(y.e), c_n = 1 / int |y.e|^n dy, n odd.
Closed forms from audit_hostile_A2.md, Section 2:
    h(x)/T = W_n(phi)/W_n(pi/2),  x.e = sin(phi);       ||h||_H^2 = T c_n int |h| = T^2 E_unif|h/T| / E_unif|y.e|^n.

(1) m = 1 and m = 2: coefficients a_alpha = <h, b_alpha>_H = T c_n int sigma b_alpha (reproducing property),
    b_alpha = (n!/alpha!)^{1/2} x^alpha, computed by tensor quadrature on the sphere. Checks:
    sum_alpha a_alpha b_alpha(x) = closed form at several x, and sum a_alpha^2 = closed-form norm.
(2) ||h||_H^2 / T^2 versus the proof's bound 1/E_unif|y_{m+1}|^n and n^{m/2}, m = 1, 2, 3, odd n up to 10^5.
"""
import itertools
import math

import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import betainc

mp.mp.dps = 30


def W_ratio(n, phi):
    phi = np.asarray(phi, dtype=float)
    return np.sign(phi) * betainc(0.5, (n + 1) / 2, np.sin(np.abs(phi)) ** 2)


def sphere_rule(m, nb=100, ng=200):
    """Nodes/weights on S^m (m = 1 or 2) with e = last coordinate; latitude split at 0 (sigma jumps there)."""
    xb, wb = leggauss(nb)
    lat = np.concatenate([(xb - 1) * np.pi / 4, (xb + 1) * np.pi / 4])
    wlat = np.concatenate([wb, wb]) * np.pi / 4
    if m == 1:
        # S^1 = two meridians (u = +1, u = -1); arc length in latitude
        pts = np.concatenate([np.stack([np.cos(lat), np.sin(lat)], 1), np.stack([-np.cos(lat), np.sin(lat)], 1)])
        w = np.concatenate([wlat, wlat])
        return pts, w
    g = 2 * np.pi * np.arange(ng) / ng
    B, G = np.meshgrid(lat, g, indexing="ij")
    WB = np.repeat(wlat[:, None], ng, 1) * (2 * np.pi / ng)
    pts = np.stack([np.cos(B) * np.cos(G), np.cos(B) * np.sin(G), np.sin(B)], -1).reshape(-1, 3)
    w = (WB * np.cos(B)).reshape(-1)
    return pts, w


def basis(n, d):
    alphas = [a for a in itertools.product(range(n + 1), repeat=d) if sum(a) == n]
    logc = [0.5 * (math.lgamma(n + 1) - sum(math.lgamma(ai + 1) for ai in a)) for a in alphas]
    return alphas, np.array(logc)


def eval_basis(pts, alphas, logc):
    out = np.empty((pts.shape[0], len(alphas)))
    for j, a in enumerate(alphas):
        v = np.exp(logc[j]) * np.ones(pts.shape[0])
        for i, ai in enumerate(a):
            if ai:
                v = v * pts[:, i] ** ai
        out[:, j] = v
    return out


def check_coefficients():
    print("(1) coefficient-level checks (reproducing property), T = 1")
    for m in (1, 2):
        pts, w = sphere_rule(m)
        e = pts[:, -1]
        sigma = np.sign(e)
        for n in (3, 5, 7, 11, 15):
            alphas, logc = basis(n, m + 1)
            B = eval_basis(pts, alphas, logc)
            c_n = 1.0 / np.sum(w * np.abs(e) ** n)
            a = c_n * (B * (sigma * w)[:, None]).sum(0)
            norm_coef = float(np.sum(a**2))
            phis = np.arcsin(np.clip(e, -1, 1))
            hcl = W_ratio(n, phis)
            norm_closed = c_n * float(np.sum(w * np.abs(hcl)))
            ts = (-1.2, -0.4, 0.05, 0.3, 0.9, 1.5)
            test = np.array([[math.cos(t), 0.0, math.sin(t)] if m == 2 else [math.cos(t), math.sin(t)] for t in ts])
            h_coef = eval_basis(test, alphas, logc) @ a
            h_cl = W_ratio(n, np.arcsin(test[:, -1]))
            print(f"    m={m} n={n:>2}: max|h_coef - h_closed| = {np.max(np.abs(h_coef - h_cl)):.2e}, "
                  f"sum a^2 = {norm_coef:.10f}, T c_n int|h| = {norm_closed:.10f}, bound 1/E|y_e|^n = "
                  f"{float(np.sum(w) * c_n):.6f}")


def norm_closed_1d(n, m):
    """||h||^2/T^2 and the bound 1/E_unif|y_{m+1}|^n via 1-D latitude integrals with weight cos^{m-1}."""
    rn = math.sqrt(n)
    f_h = lambda p: mp.mpf(float(betainc(0.5, (n + 1) / 2.0, math.sin(float(p)) ** 2))) * mp.cos(p) ** (m - 1)
    num = 2 * mp.quad(f_h, [0, 1 / rn, 4 / rn, 16 / rn, mp.pi / 2] if 16 / rn < mp.pi / 2 else [0, mp.pi / 2])
    vol = 2 * mp.quad(lambda p: mp.cos(p) ** (m - 1), [0, mp.pi / 2])
    E = mp.gamma((n + 1) / 2.0) * mp.gamma((m + 1) / 2.0) / (mp.sqrt(mp.pi) * mp.gamma((n + m + 1) / 2.0))
    return num / (vol * E), 1 / E


def check_norm_growth():
    print("\n(2) ||h||_H^2 / T^2 versus the proof's bound and n^{m/2}")
    for m in (1, 2, 3):
        lim = math.sqrt(math.pi) / math.gamma((m + 1) / 2) / 2 ** (m / 2)
        for n in (3, 11, 71, 1001, 10001, 100001):
            v, b = norm_closed_1d(n, m)
            print(f"    m={m} n={n:>6}: ||h||^2/T^2 = {mp.nstr(v, 8):>12}  bound = {mp.nstr(b, 8):>12}  ratio = {mp.nstr(v / b, 6)}"
                  f"  bound/n^(m/2) = {mp.nstr(b / mp.mpf(n) ** (m / 2.0), 6)} (limit {lim:.6f})")


if __name__ == "__main__":
    check_coefficients()
    check_norm_growth()
