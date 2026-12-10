"""Checks written for version 2 of the paper (not part of either verification pass).

For the four sign-changing solutions S1-S4 of psi(1-s) = U(s) W(s) stored by the blind reconstruction
(Chebyshev-Lobatto values, see r8_refine.py), compute psi(0), psi(1) - psi(0)^2, int_0^1 psi, the zeros and
the minimum of psi, and the sign changes of W and U on [0,1].  W and U are evaluated with the exact
trapezoidal formulas of r8_check_trap.py:
    W(s) = (1/2pi) int (1 + cos phi) psi(s (1 - cos phi)/2) dphi,
    U(s) = (1/2pi) int (1 - cos phi) psi(s (1 - cos phi)/2) dphi.
Also checks the exact saddle coefficients and the Catalan values b_k = C_k / 4^k used in the paper.
Usage: python3 writer_checks_v2.py  (writes writer_checks_v2.json)
"""
import json
import os
from fractions import Fraction
from math import comb

import numpy as np
from numpy.polynomial import chebyshev as C
from r8_solver import lobatto01

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [("S1", "r8_search_N32_seed0_sol2_N256.npy"), ("S2", "r8_search_N32_seed0_sol3_N256.npy"),
         ("S3", "r8_search_N32_seed0_sol1_N256.npy"), ("S4", "r8_search_osc_N96_seed22_sol1_N320.npy")]


def sign_changes(x, y):
    idx = np.where(np.sign(y[:-1]) * np.sign(y[1:]) < 0)[0]
    out = []
    for i in idx:
        a, b = x[i], x[i + 1]
        out.append(float(a - y[i] * (b - a) / (y[i + 1] - y[i])))
    return out


def analyse(fn):
    p = np.load(os.path.join(HERE, fn))
    N = len(p) - 1
    t, _ = lobatto01(N)
    c = C.chebfit(2 * t - 1, p, N)
    f = lambda y: C.chebval(2 * np.asarray(y) - 1, c)
    ci = C.chebint(c)
    integral = float((C.chebval(1.0, ci) - C.chebval(-1.0, ci)) / 2)
    x = np.linspace(0, 1, 200001)
    fx = f(x)
    M = N + 16
    phi = 2 * np.pi * np.arange(M) / M
    s = np.linspace(0, 1, 20001)
    vals = f(np.outer(s, (1 - np.cos(phi)) / 2))
    W = (vals * (1 + np.cos(phi))).sum(1) / M
    U = (vals * (1 - np.cos(phi))).sum(1) / M
    i_min = int(np.argmin(fx))
    return {"N": N, "psi0": float(f(0.0)), "psi1": float(f(1.0)), "psi1_minus_psi0sq": float(f(1.0) - f(0.0) ** 2),
            "integral": integral, "zeros_psi": sign_changes(x, fx), "min_psi": float(fx[i_min]),
            "argmin_psi": float(x[i_min]), "sign_changes_W": sign_changes(s, W), "sign_changes_U": sign_changes(s, U),
            "W_range": [float(W.min()), float(W.max())], "U_range": [float(U.min()), float(U.max())],
            "max_residual_E": float(np.max(np.abs(f(1 - s) - U * W))), "max_abs_psi": float(np.abs(fx).max())}


def saddle_coefficients():
    # lambda_k = 2 pi int_{-1}^{1} |t| P_k(t) dt, in units of pi; coefficient (3 lam/(16 pi^3)) [lam (1 - k(k+1)/2) - pi] 4 pi/(2k+1)
    lam = {2: Fraction(1, 2), 4: Fraction(-1, 12), 6: Fraction(1, 32)}
    return {k: str(Fraction(3, 16) * l * (l * (1 - Fraction(k * (k + 1), 2)) - 1) * Fraction(4, 2 * k + 1))
            for k, l in lam.items()}


def catalan_b():
    return [str(Fraction(comb(2 * k, k), (k + 1) * 4 ** k)) for k in range(6)]


if __name__ == "__main__":
    res = {name: analyse(fn) for name, fn in FILES}
    res["saddle_coefficients"] = saddle_coefficients()
    res["b_k"] = catalan_b()
    with open(os.path.join(HERE, "writer_checks_v2.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    for name, _ in FILES:
        r = res[name]
        print(f"{name}: N={r['N']} psi(0)={r['psi0']:.13f} psi(1)={r['psi1']:.10f} psi(1)-psi(0)^2={r['psi1_minus_psi0sq']:.1e}"
              f" int={r['integral']:.8f} zeros={[round(z, 7) for z in r['zeros_psi']]} min={r['min_psi']:.8f}"
              f" at {r['argmin_psi']:.5f}")
        print(f"    W sign changes {[round(z, 4) for z in r['sign_changes_W']]} range {r['W_range']};"
              f" U sign changes {[round(z, 4) for z in r['sign_changes_U']]}; max|(E)| {r['max_residual_E']:.1e}")
    print("saddle coefficients (k: value):", res["saddle_coefficients"])
    print("b_k:", res["b_k"])
