"""Hostile-audit numerics (evidence only) for constructor_A.md, target kostlan-upper-tail: Lemma K with ADVERSARIAL w, w'.

Lemma K (constructor_A.md, section 4): charts (c,O), (c',O'), delta = projective angle of c, c', w, w' in C^m, |w|,|w'| <= rho,
z = c + O w/sqrt(n), z' = c' + O' w'/sqrt(n).  Claims
  (K1) |z . conj(z')|, |z . z'| <= q := cos(delta) + 2 rho sin(delta)/sqrt(n) + rho^2/n          (all n),
  (K2) max(|z . conj(z')|^n, |z . z'|^n) <= exp(6 rho^2) exp(-n delta^2/8)                    (n >= 100 rho^2).

The constructor's own check used random w, w'.  Here w, w' are chosen to MAXIMISE the left side.  By the maximum principle
(the left side is the modulus of a function affine in w and affine in w' or conj(w')) the maximum is on |w| = |w'| = rho.
Coordinates: c = e_0, c' = cos(delta) e_0 + sin(delta) e_1, O = coordinate embedding onto span(e_1..e_m),
O' e_1 = -sin(delta) e_0 + cos(delta) e_1, O' e_l = e_l (l >= 2).  Any other isometry O' changes w' by a unitary map of C^m,
which does not change the maximum over the ball.  Then, with w_perp = (w_2..w_m),
  z . conj(z') = cos d + sin d (w_1 - conj(w'_1))/sqrt n + (cos d w_1 conj(w'_1) + w_perp . conj(w'_perp))/n,
  z . z'       = cos d + sin d (w_1 - w'_1)/sqrt n       + (cos d w_1 w'_1       + w_perp . w'_perp)/n.
Only |w_perp|, |w'_perp| and one relative phase matter, so m = 2 already realises every value for m >= 2.

Run:  OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 lemma_k_adversarial.py > lemma_k_adversarial.out
"""
import math
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261221)


def unpack(x, rho, m):
    """x: 4m reals -> w, w' on the sphere of radius rho in C^m."""
    v = x[:m] + 1j * x[m:2 * m]
    vp = x[2 * m:3 * m] + 1j * x[3 * m:]
    nv, nvp = np.linalg.norm(v), np.linalg.norm(vp)
    if nv == 0 or nvp == 0:
        return None, None
    return rho * v / nv, rho * vp / nvp


def products(w, wp, d, n):
    cd, sd = math.cos(d), math.sin(d)
    sq = math.sqrt(n)
    herm = cd + sd * (w[0] - np.conj(wp[0])) / sq + (cd * w[0] * np.conj(wp[0]) + np.dot(w[1:], np.conj(wp[1:]))) / n
    bil = cd + sd * (w[0] - wp[0]) / sq + (cd * w[0] * wp[0] + np.dot(w[1:], wp[1:])) / n
    return abs(herm), abs(bil)


def worst_modulus(d, n, rho, m, restarts=12):
    best = 0.0
    for kind in (0, 1):
        def obj(x):
            w, wp = unpack(x, rho, m)
            if w is None:
                return 0.0
            return -products(w, wp, d, n)[kind]
        for _ in range(restarts):
            x0 = rng.standard_normal(4 * m)
            r = minimize(obj, x0, method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-14, "maxiter": 4000})
            best = max(best, -r.fun)
    return best


def main():
    print("Lemma K, adversarial w, w' (maximised over |w| = |w'| = rho); n = ceil(100 rho^2) (the threshold) and larger n.")
    print("columns: m rho n sqrt(n)*delta  max|.|  q  ratio1=max|.|/q (<=1 claimed)  log-ratio2 = n log max|.| - 6rho^2 + n delta^2/8 (<=0 claimed)")
    worst1 = (-1.0, None)
    worst2 = (-1e9, None)
    for m in (1, 2, 3):
        for rho in (0.5, 1.0, 2.0, 3.0, 5.0):
            for nmult in (1.0, 4.0):
                n = int(math.ceil(100 * rho ** 2 * nmult))
                sq = math.sqrt(n)
                tgrid = list(np.linspace(0.0, 12.0, 25)) + [sq * x for x in (math.pi / 3 - 0.02, math.pi / 3, math.pi / 3 + 0.02, 1.3, 1.5, math.pi / 2)]
                for t in tgrid:
                    d = min(t / sq, math.pi / 2)
                    mx = worst_modulus(d, n, rho, m, restarts=6 if m > 1 else 4)
                    q = math.cos(d) + 2 * rho * math.sin(d) / sq + rho ** 2 / n
                    r1 = mx / q
                    lr2 = n * math.log(mx) - 6 * rho ** 2 + n * d * d / 8
                    if r1 > worst1[0]:
                        worst1 = (r1, (m, rho, n, sq * d))
                    if lr2 > worst2[0]:
                        worst2 = (lr2, (m, rho, n, sq * d))
                    if t in (0.0, 1.0, 2.0, 4.0, 8.0) or abs(d - math.pi / 3) < 0.03 or d == math.pi / 2:
                        print(f"{m} {rho:4.1f} {n:6d} {sq * d:8.3f}  {mx:.6f}  {q:.6f}  {r1:.6f}  {lr2:10.3f}")
    print()
    print(f"WORST ratio1 (K1) = {worst1[0]:.8f} at (m, rho, n, sqrt(n) delta) = {worst1[1]}")
    print(f"WORST log-ratio2 (K2) = {worst2[0]:.4f} at (m, rho, n, sqrt(n) delta) = {worst2[1]}  (ratio2 = {math.exp(worst2[0]):.3e})")
    print()
    print("Where the slack of (K2) is: largest log-ratio2 per rho over all delta, m = 2, n = ceil(100 rho^2):")
    for rho in (0.5, 1.0, 2.0, 3.0, 5.0):
        n = int(math.ceil(100 * rho ** 2))
        sq = math.sqrt(n)
        best = (-1e9, None)
        for t in np.linspace(0.0, sq * math.pi / 2, 120):
            d = t / sq
            mx = worst_modulus(d, n, rho, 2, restarts=4)
            lr2 = n * math.log(mx) - 6 * rho ** 2 + n * d * d / 8
            if lr2 > best[0]:
                best = (lr2, t)
        print(f"  rho={rho:4.1f} n={n:5d}: max log-ratio2 = {best[0]:9.3f} at sqrt(n) delta = {best[1]:.3f}")


if __name__ == "__main__":
    main()
