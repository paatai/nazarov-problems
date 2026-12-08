"""Sanity checks of the explicit constants in constructor_A.md (evidence only).

1. BF: q*q = K for q = sqrt(2/pi) exp(-|x|^2), K = exp(-|x|^2/2).
2. BF: int_{|x|>=r} q^2 = exp(-2 r^2).
3. (|q|*|q~|)(y) <= 2^{beta+1} c_beta A^2 (1+|y|)^{-beta} for q = A (1+|x|)^{-beta}, c_beta = 2 pi/((beta-1)(beta-2)).
4. sigma_W^2 / (2^{beta+1} c_beta A^2) = 121 + sum_{t>=6} 8t (1+t/6)^{-beta} is finite for beta > 2.
"""
import numpy as np
from scipy import integrate


def bf_q(x, y):
    return np.sqrt(2 / np.pi) * np.exp(-(x**2 + y**2))


def check_bf_conv():
    out = []
    for y0 in [0.0, 0.7, 1.5, 3.0]:
        val, _ = integrate.dblquad(lambda b, a: bf_q(y0 - a, -b) * bf_q(a, b), -8, 8, -8, 8, epsabs=1e-12)
        out.append((y0, val, np.exp(-y0**2 / 2)))
    return out


def check_bf_tail():
    out = []
    for r in [0.5, 1.0, 2.0]:
        val, _ = integrate.quad(lambda rho: 2 * np.pi * rho * (2 / np.pi) * np.exp(-2 * rho**2), r, np.inf)
        out.append((r, val, np.exp(-2 * r**2)))
    return out


def conv_abs_power(beta, y, L=400.0):
    """(|q|*|q~|)(y) for q = (1+|x|)^{-beta}, computed in polar coordinates around 0 (A = 1)."""
    def integrand(theta, rho):
        x1, x2 = rho * np.cos(theta), rho * np.sin(theta)
        return rho * (1 + np.hypot(y + x1, x2)) ** (-beta) * (1 + rho) ** (-beta)
    val, _ = integrate.dblquad(integrand, 0, L, 0, 2 * np.pi, epsabs=1e-9, epsrel=1e-7)
    # tail beyond L: both factors ~ rho^{-beta}, integral <= 2 pi L^{2-2 beta}/(2 beta-2)
    return val


def check_conv_bound():
    out = []
    for beta in [2.2, 2.5, 3.0, 4.0]:
        cb = 2 * np.pi / ((beta - 1) * (beta - 2))
        worst = 0.0
        for y in [0.0, 1.0, 3.0, 10.0, 30.0, 100.0]:
            lhs = conv_abs_power(beta, y)
            rhs = 2 ** (beta + 1) * cb * (1 + y) ** (-beta)
            worst = max(worst, lhs / rhs)
        out.append((beta, worst))
    return out


def sigma_ratio(beta, T=10**6):
    t = np.arange(6, T, dtype=float)
    return 121 + np.sum(8 * t * (1 + t / 6) ** (-beta))


if __name__ == "__main__":
    print("1. BF q*q vs K:")
    for y0, v, k in check_bf_conv():
        print(f"   y={y0}: q*q={v:.12f}  K={k:.12f}  diff={v-k:.2e}")
    print("2. BF tail int_{|x|>=r} q^2 vs exp(-2r^2):")
    for r, v, e in check_bf_tail():
        print(f"   r={r}: {v:.12e} vs {e:.12e}")
    print("3. max over y of (|q|*|q~|)(y) / [2^{b+1} c_b (1+|y|)^{-b}] (must be <= 1):")
    for beta, w in check_conv_bound():
        print(f"   beta={beta}: worst ratio = {w:.4f}")
    print("4. sigma_W^2/(2^{b+1}c_b A^2) = 121 + sum_{t>=6} 8t(1+t/6)^{-b} (truncated at t=1e6):")
    for beta in [2.2, 2.5, 3.0, 4.0]:
        print(f"   beta={beta}: {sigma_ratio(beta):.4f}")
