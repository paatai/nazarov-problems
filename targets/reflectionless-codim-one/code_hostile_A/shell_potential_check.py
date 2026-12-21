"""Hostile audit A, independent check of Lemmas C.2 / C.2' of constructor_A.md (evidence only, not proof).

J(r, rho) = E[(x - y) . y |x - y|^{-s-1}],  x uniform on S_r, y uniform on S_rho (normalized measures).

Routes used here (code_A integrates the field in the polar angle; nothing below reuses its code):
  (P) the shell POTENTIAL  u(rho) = E|rho e - x|^{1-s}  (s != 1),  E log|rho e - x|  (s = 1), in the
      variable t = x.e/r with weight c_d (1 - t^2)^{(d-3)/2};  grad_y |y - x|^{1-s} = (1-s) K_s(y - x),
      hence J(r, rho) = -rho u'(rho)/(1 - s)  (s != 1),  -rho u'(rho)  (s = 1);  u' by mpmath.diff;
  (T) the field integral in the variable t (not the angle);
  (F) the flux formula of Lemma C.2,  J = -(d-1-s) rho^{2-d} int_0^rho t^{d-1} F_r(t) dt;
  (M) Monte Carlo;
  (N) Newton's closed form J = -rho^{2-d} 1{rho > r} at s = d - 1  (Lemma C.2').
Dimensions d = 2..6 (code_A tests d = 3, 4, 5).
"""
import math
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 20


def cd(d):
    """Normalizing constant of the density of t = x.e on S^{d-1}: c_d (1-t^2)^{(d-3)/2}."""
    return 1 / mp.beta(mp.mpf(1) / 2, mp.mpf(d - 1) / 2)


def shell_avg(g, r, rho, d):
    """E g(|rho e - x|^2, t) for x uniform on S_r, as an integral over t = x.e/r in [-1, 1]."""
    a = mp.mpf(d - 3) / 2

    def f(t):
        if t * t >= 1:
            return mp.mpf(0)  # integrable endpoint singularity of the weight; tanh-sinh weight ~ 0 there
        q = (r - rho) ** 2 + 2 * r * rho * (1 - t)
        return g(q, t) * (1 - t * t) ** a

    gap = (r - rho) ** 2 / (2 * r * rho)
    pts = [-1, 1 - gap, 1] if mp.mpf("1e-15") < gap < 1 else [-1, 1]
    return cd(d) * mp.quad(f, pts)


def potential(r, rho, d, s):
    if s == 1:
        return shell_avg(lambda q, t: mp.log(q) / 2, r, rho, d)
    return shell_avg(lambda q, t: q ** ((1 - s) / 2), r, rho, d)


def J_potential(r, rho, d, s):
    du = mp.diff(lambda x: potential(r, x, d, s), rho)
    return -rho * du if s == 1 else -rho * du / (1 - s)


def J_field_t(r, rho, d, s):
    # (x - y).y with |x| = r, y = rho e, x.e = r t:  r rho t - rho^2
    return shell_avg(lambda q, t: (r * rho * t - rho * rho) * q ** (-(s + 1) / 2), r, rho, d)


def J_diag(rho, d, s):
    """J(rho, rho) = -(1/2) E|x - y|^{1-s} on S_rho x S_rho."""
    return -shell_avg(lambda q, t: q ** ((1 - s) / 2), rho, rho, d) / 2


def J_flux(r, rho, d, s, k=8):
    F = lambda t: shell_avg(lambda q, tt: q ** (-(s + 1) / 2), r, t, d)
    G = lambda t: t ** (d - 1) * F(t)

    def piece(sign, length):
        # t = r + sign * v^k removes the |t - r|^{d-2-s} singularity of F_r at t = r
        def h(v):
            w = v ** k
            if w < r * mp.mpf("1e-18"):
                return mp.mpf(0)
            return k * v ** (k - 1) * G(r + sign * w)
        return mp.quad(h, [0, length ** (mp.mpf(1) / k)])

    if rho < r:
        integral = mp.quad(G, [0, rho])
    elif rho == r:
        integral = piece(-1, r)
    else:
        integral = piece(-1, r) + piece(+1, rho - r)
    return -(d - 1 - s) * rho ** (2 - d) * integral


def J_mc(r, rho, d, s, n=4_000_000, seed=1):
    rng = np.random.default_rng(seed)
    x = rng.standard_normal((n, d))
    x *= r / np.linalg.norm(x, axis=1, keepdims=True)
    y = np.zeros(d)
    y[0] = rho  # by rotation invariance y can be fixed
    diff = x - y
    dist = np.linalg.norm(diff, axis=1)
    vals = (diff @ y) * dist ** (-s - 1)
    return vals.mean(), vals.std() / math.sqrt(n)


def main():
    one = mp.mpf(1)
    ratios = [mp.mpf(v) for v in ("0.02", "0.3", "0.8", "0.97", "1.03", "1.25", "2", "5", "50")]

    print("[C.2] grid: potential route (P) vs field integral in t (T); sign of J; d = 2..6")
    worst = mp.mpf(0)
    n_neg = n_tot = 0
    for d in (2, 3, 4, 5, 6):
        svals = sorted({mp.mpf(v) for v in ("0.3", "0.9")} | {mp.mpf(d - 1) * j / 8 for j in (1, 3, 5, 7)})
        svals = [v for v in svals if 0 < v < d - 1]
        for s in svals:
            row = []
            for q in ratios:
                jp = J_potential(q, one, d, s)
                jt = J_field_t(q, one, d, s)
                worst = max(worst, abs(jp - jt) / abs(jt))
                n_tot += 1
                n_neg += int(jp < 0 and jt < 0)
                row.append(mp.nstr(jt, 5))
            jd = J_diag(one, d, s)
            n_tot += 1
            n_neg += int(jd < 0)
            print(f"  d={d} s={mp.nstr(s, 4)}: J(r,1), r in {[mp.nstr(q, 3) for q in ratios]}: {row}; J(1,1)={mp.nstr(jd, 6)}")
            sys.stdout.flush()
    print(f"[C.2] max rel |P - T| = {mp.nstr(worst, 3)};  J < 0 in {n_neg}/{n_tot} cases (s in (0, d-1))")

    # (F) drops |t - r| < 1e-18 r at working precision, an error ~ (1e-18)^{d-1-s}; keep d-1-s >= 1/2
    print("\n[C.2] flux formula (F) vs potential route (P), subset with d-1-s >= 1/2")
    worst = mp.mpf(0)
    for d, s in ((2, mp.mpf("0.3")), (2, mp.mpf("0.5")), (3, mp.mpf("1.5")), (4, mp.mpf("0.7")), (6, mp.mpf("4.2"))):
        for q in (mp.mpf("0.3"), mp.mpf("0.97"), mp.mpf("1.25"), mp.mpf("4")):
            jf = J_flux(q, one, d, s)
            jp = J_potential(q, one, d, s)
            worst = max(worst, abs(jf - jp) / abs(jp))
        jfd = J_flux(one, one, d, s)
        jd = J_diag(one, d, s)
        worst = max(worst, abs(jfd - jd) / abs(jd))
        print(f"  d={d} s={mp.nstr(s, 3)}: J(1,1) flux {mp.nstr(jfd, 12)}  closed form -(1/2)D_s {mp.nstr(jd, 12)}")
        sys.stdout.flush()
    print(f"[C.2] max rel |F - P| = {mp.nstr(worst, 3)}")

    print("\n[C.2'] s = d-1: (P) and (T) vs Newton -rho^{2-d} 1{rho>r} (rho = 1), r = 0.4, 0.9, 1.1, 3")
    worst = mp.mpf(0)
    for d in (2, 3, 4, 5, 6):
        s = mp.mpf(d - 1)
        for r in (mp.mpf("0.4"), mp.mpf("0.9"), mp.mpf("1.1"), mp.mpf(3)):
            exact = -1 if r < 1 else 0
            worst = max(worst, abs(J_potential(r, one, d, s) - exact), abs(J_field_t(r, one, d, s) - exact))
        print(f"  d={d}: J(1,1) = {mp.nstr(J_diag(one, d, s), 12)}  (Newton diagonal: -1/2)")
    print(f"[C.2'] max abs deviation from Newton = {mp.nstr(worst, 3)}")

    print("\n[MC] Monte Carlo (4e6 samples) vs (P)")
    for d, s, r in ((2, 0.5, 1.4), (3, 1.5, 0.6), (3, 1.5, 1.6), (4, 2.5, 0.8), (6, 4.5, 0.9),
                    (3, 2.0, 0.7), (3, 2.0, 1.3), (3, 2.5, 1.03), (3, 2.5, 0.8)):
        m, e = J_mc(r, 1.0, d, s)
        jp = J_potential(mp.mpf(r), one, d, mp.mpf(s))
        tag = "   [control: s in (d-1, d)]" if s > d - 1 else ""
        print(f"  d={d} s={s} r={r}: MC {m:+.5f} +- {e:.5f}   (P) {mp.nstr(jp, 8)}{tag}")


if __name__ == "__main__":
    main()
