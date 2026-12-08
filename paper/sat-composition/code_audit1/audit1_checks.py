"""Independent numerical checks for paper audit 1 (evidence only; single-threaded; writes only to stdout).

1. Example 8.11: the closed form g(x) of (8.12) against direct quadrature of the integral for beta; g < pi; g(pi/2) = 4 - pi.
2. Example 8.9 and Corollary 8.6(b): the measures of {beta > 1} for S_c, b_r^2 and automorphisms against a fine grid.
3. Corollary 8.6 and (8.7): tail sums sum_{k>=n} |hat{phi^n}(k)|^2 by FFT for phi = b_r^2 and for the automorphism tau
   with tau(0) = r^2; the inequality (8.7) and the limits m(O_>) and arccos|a|/pi.
4. The counterexample to the arc criterion as worded in the abstract: phi(z) = (z - 1/2)/(1 - z/2) has |phi'| < 1 on
   V = {cos t < 1/2}, but its tail sums tend to arccos(1/2)/pi = 1/3 > 0, so C_phi is not SAT.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
from scipy.integrate import quad


def g_closed(x):
    return 4 * np.sin(x) + np.pi * np.cos(2 * x) + 2 * np.sin(2 * x) * np.log(np.tan(x / 2))


def g_quad(x):
    # (w/2pi) g(x) = (w/2pi) int_{-pi/2}^{pi/2} cos^2 tau / (1 - sin(tau - x)) dtau
    val, _ = quad(lambda t: np.cos(t) ** 2 / (1 - np.sin(t - x)), -np.pi / 2, np.pi / 2, limit=400, epsabs=1e-13, epsrel=1e-13)
    return val


def check_closed_form():
    xs = np.linspace(0.01, np.pi - 0.01, 199)
    err = max(abs(g_closed(x) - g_quad(x)) for x in xs)
    grid = np.linspace(1e-6, np.pi - 1e-6, 200001)
    gv = g_closed(grid)
    print("1. Example 8.11")
    print(f"   max |g_closed - g_quad| on 199 points of (0.01, pi-0.01): {err:.2e}")
    print(f"   max g on a grid of (0, pi): {gv.max():.12f}  (pi = {np.pi:.12f}); g < pi everywhere: {bool((gv < np.pi).all())}")
    print(f"   min g = {gv.min():.12f} at x = {grid[gv.argmin()]:.6f}; 4 - pi = {4 - np.pi:.12f}; pi/2 = {np.pi / 2:.6f}")
    print(f"   2 pi / (4 - pi) = {2 * np.pi / (4 - np.pi):.6f}")


def measure(mask):
    return mask.mean()


def check_measures():
    t = (np.arange(2_000_000) + 0.5) * 2 * np.pi / 2_000_000
    print("2. Measures of {beta > 1} on a grid of 2e6 points")
    for c in [0.3, 1.0, 1.7, 2.5]:
        beta = 2 * c / (2 - 2 * np.cos(t))
        pred = np.arccos(1 - c) / np.pi if c < 2 else 1.0
        print(f"   S_c, c = {c}: grid {measure(beta > 1):.6f}, paper {pred:.6f}, bound arccos(e^-c)/pi = {np.arccos(np.exp(-c)) / np.pi:.6f}")
    for r in [0.2, 0.5, 0.8]:
        beta = 2 * (1 - r * r) / (1 - 2 * r * np.cos(t) + r * r)
        pred = np.arccos(max(-1.0, (3 * r * r - 1) / (2 * r))) / np.pi
        print(f"   b_r^2, r = {r}: grid {measure(beta > 1):.6f}, paper {pred:.6f}, bound arccos(r^2)/pi = {np.arccos(r * r) / np.pi:.6f}")
    for a in [0.1, 0.5, 0.9]:
        beta = (1 - a * a) / (1 - 2 * a * np.cos(t) + a * a)
        print(f"   automorphism, |a| = {a}: grid {measure(beta > 1):.6f}, paper arccos|a|/pi = {np.arccos(a) / np.pi:.6f}")


def tail_sums(phi_samples, ns):
    out = []
    N = phi_samples.size
    for n in ns:
        c = np.fft.fft(phi_samples ** n) / N
        out.append(1.0 - np.sum(np.abs(c[:n]) ** 2))
    return out


def check_tails():
    N = 1 << 18
    z = np.exp(2j * np.pi * np.arange(N) / N)
    ns = [16, 64, 256, 1024, 4096]
    print("3. Tail sums sum_{k>=n} |hat{phi^n}(k)|^2 (FFT, N = 2^18)")
    for r in [0.5, 0.8]:
        a = r * r
        b = (z - r) / (1 - r * z)
        phi = b * b
        tau = (a - z) / (1 - a * z)
        tp = tail_sums(phi, ns)
        tt = tail_sums(tau, ns)
        lim_phi = np.arccos(max(-1.0, (3 * r * r - 1) / (2 * r))) / np.pi
        lim_tau = np.arccos(a) / np.pi
        print(f"   r = {r}, a = phi(0) = {a}: limits m(O_>) = {lim_phi:.6f} for b_r^2, arccos(a)/pi = {lim_tau:.6f} for tau")
        for n, x, y in zip(ns, tp, tt):
            print(f"     n = {n:5d}: b_r^2 {x:.6f}   tau {y:.6f}   (8.7) holds: {y <= x + 1e-12}")
    phi = (z - 0.5) / (1 - 0.5 * z)
    t = np.angle(z)
    dphi = 0.75 / np.abs(1 - 0.5 * z) ** 2
    V = np.cos(t) < 0.5
    print("4. phi(z) = (z - 1/2)/(1 - z/2), V = {cos t < 1/2}")
    print(f"   max of |phi'| over V: {dphi[V].max():.6f} (< 1); tail sums:", ", ".join(f"n={n}: {v:.6f}" for n, v in zip(ns, tail_sums(phi, ns))))
    print(f"   predicted limit arccos(1/2)/pi = {np.arccos(0.5) / np.pi:.6f} > 0, so C_phi is not SAT")


if __name__ == "__main__":
    check_closed_form()
    check_measures()
    check_tails()
