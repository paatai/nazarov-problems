"""Paper audit 2: independent numerical spot checks (evidence only).

(1) Theorem C, ring values: residue formula with closed-form residues 1/(G'(a)(a - z0)^2) at 40 digits,
    N up to 400, against 1 - H_N and 1/N - 1/(N-1).
(2) Theorem C, direct p.v. quadrature: nested adaptive quadrature in polar coordinates about z0
    (full circles, then arcs of the circle |w - z0| = r inside D(c, R)), against the residue formula;
    includes z0 a double zero of G, a G with a double zero away from z0 (residue by sympy), and the
    control disc D(1, 0.9) for N = 5 quoted in Section 9(b).
(3) Remark 5.2 with exact sympy arithmetic (Gaussian rational a).
(4) (S6): the left Mori inequality (1/16)|z1 - z2|^K <= |h(z1) - h(z2)| for the radial stretch
    h(z) = z |z|^(K-1), which is K-quasiconformal, maps D onto D and fixes 0.
(5) Lemma 7.2 bounds for E_j.
(6) Theorem D(iii) and Remark 3.3(b): random checks of the c <-> kappa formula and of condition (a).
(7) Proposition E(a): angle-map derivative and bi-Lipschitz ratios for n = 200, |b| = 0.95.
Run:  python3 spot_checks.py > spot_checks_output.txt
"""
import cmath
import math
import time

import mpmath as mp
import numpy as np
import sympy as sp
from scipy import integrate

rng = np.random.default_rng(20261208)


def H(N):
    return sum(mp.mpf(1) / j for j in range(1, N + 1))


# ---------- (1) ring values with closed-form residues ----------
def ring_values(N):
    mp.mp.dps = 40
    roots = [mp.exp(2j * mp.pi * k / N) for k in range(1, N)]
    P = lambda w: sum(w ** l / l for l in range(1, N + 1))
    Gp = lambda w: sum((j * w ** (j - 1)) for j in range(1, N))
    one, zero = mp.mpf(1), mp.mpf(0)
    B1 = sum(mp.conj(P(a) - P(one)) / (Gp(a) * (a - 1) ** 2) for a in roots)
    B0 = sum(mp.conj(P(a) - P(zero)) / (Gp(a) * a ** 2) for a in roots)
    return B1, B0


# ---------- (2) direct principal-value quadrature ----------
def pv_quadrature(Gfun, zeros, z0, c, R, eps=1e-10):
    """-(1/pi) p.v. int_{D(c,R)} nu(w) (w - z0)^-2 dA with nu = conj(G)/G, in polar coordinates about z0."""
    d = z0 - c
    dd = abs(d)
    r_in = R - dd
    r_out = R + dd
    if r_in <= 0:
        raise ValueError("z0 must lie in D")

    def nu(w):
        g = Gfun(w)
        return g.conjugate() / g if g != 0 else 0.0

    def ang_integrand(t, r):
        return nu(z0 + r * cmath.exp(1j * t)) * cmath.exp(-2j * t)

    breaks_r = sorted({abs(a - z0) for a in zeros if 0 < abs(a - z0) < r_out} | {r_in})

    def I_of_r(r):
        if r < r_in:
            lo, hi = 0.0, 2 * math.pi
            pts = sorted({(cmath.phase(a - z0)) % (2 * math.pi) for a in zeros if abs(abs(a - z0) - r) < 1e-3})
        else:
            kap = (R * R - dd * dd - r * r) / (2 * r * dd)
            if kap <= -1:
                return 0.0
            al = math.acos(min(1.0, kap))
            ph = cmath.phase(d)
            lo, hi = ph + al, ph + 2 * math.pi - al
            pts = []
        val, _ = integrate.quad(ang_integrand, lo, hi, args=(r,), complex_func=True, limit=400,
                                epsabs=1e-13, epsrel=1e-12, points=pts if pts else None)
        return val

    def radial(r):
        if r < eps:
            return 0.0
        return I_of_r(r) / r

    total = 0
    edges = [0.0] + breaks_r + [r_out]
    for a_, b_ in zip(edges[:-1], edges[1:]):
        if b_ - a_ < 1e-14:
            continue
        val, _ = integrate.quad(radial, a_, b_, complex_func=True, limit=400, epsabs=1e-11, epsrel=1e-10)
        total += val
    return -total / math.pi


def residue_formula_sympy(Gexpr, w, z0):
    """Right-hand side of (1.5) with exact residues; z0 a sympy number."""
    P = sp.integrate(Gexpr, w)
    zeros = sp.roots(sp.Poly(Gexpr, w))
    total = 0
    for a in zeros:
        if sp.simplify(a - z0) == 0:
            continue
        res = sp.residue(1 / (Gexpr * (w - z0) ** 2), w, a)
        total += sp.conjugate(sp.expand(P.subs(w, a) - P.subs(w, z0))) * res
    return complex(sp.N(total, 30))


def main():
    t0 = time.time()
    print("(1) ring values, closed-form residues, 40 digits")
    worst1 = worst0 = 0
    for N in [2, 3, 7, 11, 25, 50, 100, 200, 400]:
        B1, B0 = ring_values(N)
        e1 = abs(B1 - (1 - H(N)))
        e0 = abs(B0 - (mp.mpf(1) / N - mp.mpf(1) / (N - 1)))
        worst1, worst0 = max(worst1, e1), max(worst0, e0)
        print(f"  N={N:3d}: B(1) = {mp.nstr(B1.real, 15):>20}  1-H_N = {mp.nstr(1 - H(N), 15):>20}  |diff| = {mp.nstr(e1, 3)}"
              f";  |B(0) - (1/N - 1/(N-1))| = {mp.nstr(e0, 3)}")
    print(f"  max deviations: {mp.nstr(worst1, 3)}, {mp.nstr(worst0, 3)}")
    print()

    print("(2) direct p.v. quadrature (nested adaptive, polar about z0) vs residue formula")
    for N, z0 in [(4, 1.0), (4, 0.0), (7, 1.0), (7, 0.0)]:
        zeros = [cmath.exp(2j * math.pi * k / N) for k in range(1, N)]
        Gf = lambda w, N=N: sum(w ** j for j in range(N))
        q = pv_quadrature(Gf, zeros, complex(z0), complex(0.25, -0.15), 2.3)
        exact = float(1 - H(N)) if z0 == 1.0 else 1.0 / N - 1.0 / (N - 1)
        print(f"  G_{N}, z0={z0}, D(0.25-0.15i, 2.3): quadrature {q.real:+.9f}{q.imag:+.1e}i  exact {exact:+.9f}  |diff| = {abs(q - exact):.1e}")
    zeros5 = [cmath.exp(2j * math.pi * k / 5) for k in range(1, 5)]
    q = pv_quadrature(lambda w: sum(w ** j for j in range(5)), zeros5, 1.0 + 0j, 1.0 + 0j, 0.9)
    print(f"  control G_5, z0=1, D(1, 0.9) (zeros e^(+-2pi i/5) inside, e^(+-4pi i/5) outside): {q.real:+.6f}{q.imag:+.1e}i"
          f"  (Section 9(b): -0.9708; 1-H_5 = {float(1 - H(5)):+.6f})")
    w = sp.symbols("w")
    cases = [
        ("z0 double zero", (w - sp.Rational(3, 10) - sp.I / 5) ** 2 * (w + sp.Rational(1, 2) - 2 * sp.I / 5) * (w - sp.Rational(3, 5) + 7 * sp.I / 10),
         sp.Rational(3, 10) + sp.I / 5, complex(0.1, 0.05), 2.0),
        ("double zero away from z0", (w - sp.Rational(1, 2)) ** 2 * (w + sp.I / 2) * (w + sp.Rational(7, 10) - sp.Rational(3, 10) * sp.I),
         sp.Rational(1, 5) + sp.I / 3, complex(-0.2, 0.1), 2.2),
        ("simple zeros, z0 near a zero", (w - 1) * (w - sp.I) * (w + sp.Rational(4, 5)), sp.Rational(9, 10) + sp.I / 20, complex(0.0, 0.0), 2.5),
    ]
    for name, Gexpr, z0s, c, R in cases:
        poly = sp.Poly(sp.expand(Gexpr), w)
        coeffs = [complex(sp.N(cf)) for cf in poly.all_coeffs()]
        Gf = lambda x, coeffs=coeffs: np.polyval(coeffs, x)
        zeros = [complex(sp.N(a)) for a in sp.roots(poly)]
        z0 = complex(sp.N(z0s))
        q = pv_quadrature(Gf, zeros, z0, c, R)
        ex = residue_formula_sympy(sp.expand(Gexpr), w, z0s)
        print(f"  {name:28s}: quadrature {q.real:+.9f}{q.imag:+.9f}i  formula {ex.real:+.9f}{ex.imag:+.9f}i  |diff| = {abs(q - ex):.1e}")
    print()

    print("(3) Remark 5.2 in exact arithmetic")
    for (N, M, a) in [(0, 2, sp.Rational(1, 2) + sp.I), (2, 3, -sp.Rational(3, 4) + sp.I / 3), (4, 1, 2 - sp.I), (1, 5, sp.I / 3 + sp.Rational(1, 7))]:
        G = w ** N * (w - a) ** M
        P = sp.integrate(sp.expand(G), w)
        res = sp.residue(1 / (G * w ** 2), w, a)
        lhs = sp.conjugate(sp.expand(P.subs(w, a) - P.subs(w, 0))) * res
        rhs = -(sp.conjugate(a) / a) ** (N + M + 1) * sp.Rational(M, (N + 1) * (N + M + 1))
        print(f"  N={N} M={M} a={a}: formula - closed form = {sp.simplify(sp.expand(lhs - rhs))}")
    print()

    print("(4) (S6), left Mori inequality, radial stretch h(z) = z|z|^(K-1), z1 = 1/2, z2 = -1/2")
    for K in [1.5, 2, 4, 5, 6, 8]:
        h = lambda z, K=K: z * abs(z) ** (K - 1)
        z1, z2 = 0.5, -0.5
        lhs_paper = abs(z1 - z2) ** K / 16
        lhs_mori = 16.0 ** (-K) * abs(z1 - z2) ** K
        val = abs(h(z1) - h(z2))
        print(f"  K={K}: |h(z1)-h(z2)| = {val:.6f};  (1/16)|z1-z2|^K = {lhs_paper:.6f} ({'holds' if lhs_paper <= val else 'FAILS'});"
              f"  16^(-K)|z1-z2|^K = {lhs_mori:.2e} ({'holds' if lhs_mori <= val else 'FAILS'})")
    K = 6
    zz = np.array([0.3 + 0.4j, -0.2 + 0.1j])
    hh = 1e-6
    for z in zz:
        f = lambda x: x * abs(x) ** (K - 1)
        fz = ((f(z + hh) - f(z - hh)) / (2 * hh) - 1j * (f(z + 1j * hh) - f(z - 1j * hh)) / (2 * hh)) / 2
        fzb = ((f(z + hh) - f(z - hh)) / (2 * hh) + 1j * (f(z + 1j * hh) - f(z - 1j * hh)) / (2 * hh)) / 2
        print(f"  K=6, z={z}: |mu| = {abs(fzb / fz):.6f}  ((K-1)/(K+1) = {(K - 1) / (K + 1):.6f})")
    print()

    print("(5) Lemma 7.2: max over t in [0,T] of |E_j(t)-1| / bound and |E_j'(t)| / bound")
    worst = 0
    for lam in [-30.0, -3.0, 0.5, 5.0, 40.0]:
        for j in [0, 1, 3, 10]:
            for T in [0.1, 1.0, 4.0]:
                ts = np.linspace(0, T, 401)
                k = np.arange(0, 80)
                lg = np.array([math.lgamma(j + 1) - math.lgamma(kk + 1) - math.lgamma(j + kk + 1) for kk in k])
                coef = np.exp(lg) * (-lam / 4) ** k
                E = np.array([np.sum(coef * t ** k) for t in ts])
                Ep = np.array([np.sum(coef[1:] * k[1:] * t ** (k[1:] - 1)) for t in ts])
                b1 = abs(lam) * T / 4 * math.exp(abs(lam) * T / 4)
                b2 = abs(lam) / 4 * math.exp(abs(lam) * T / 4)
                r = max(np.max(np.abs(E - 1)) / b1, np.max(np.abs(Ep)) / b2)
                worst = max(worst, r)
    print(f"  worst ratio (must be <= 1): {worst:.4f}")
    print()

    print("(6) Theorem D(iii) and Remark 3.3(b)")
    errs = []
    viol = 0
    for _ in range(20000):
        kap = (rng.random() ** 0.5) * 0.99 * cmath.exp(2j * math.pi * rng.random())
        c = (1 - 2 * kap + abs(kap) ** 2) / (1 - abs(kap) ** 2)
        errs.append(abs(kap * (1 + c.conjugate()) - (1 - c)))
        k = rng.random() * 0.99
        if (abs(1 - c) <= k * abs(1 + c)) != (abs(kap) <= k):
            viol += 1
    print(f"  max |kappa(1+conj c) - (1-c)| = {max(errs):.1e};  disagreements between (a) and |kappa| <= k: {viol}")
    worst = -1
    for _ in range(20000):
        phi = math.exp(rng.normal())
        kphi = abs(1 - phi ** 2) / (1 + phi ** 2) + rng.random() * 0.1
        kphi = min(kphi, 0.999)
        eps = rng.random() * 0.3
        delta = eps * rng.random() * cmath.exp(2j * math.pi * rng.random())
        c = phi ** 2 + delta
        k = (kphi + eps) / (1 - eps)
        worst = max(worst, abs(1 - c) - k * abs(1 + c))
    print(f"  max of |1-c| - k|1+c| with c = phi^2 + delta, |delta| <= eps, k = (k_phi+eps)/(1-eps): {worst:.3e} (must be <= 0)")
    print()

    print("(7) Proposition E(a), n = 200, |b| = 0.95")
    n = 200
    b = 0.95 * cmath.exp(0.7j)
    Lb = (1 + abs(b)) / (1 - abs(b))
    Theta = lambda t: t + np.angle(1 + b * np.exp(-2j * n * t)) / n
    th = rng.random(100000) * 2 * np.pi
    eta = 1e-8
    dTh = (Theta(th + eta) - Theta(th - eta)) / (2 * eta)
    wv = b * np.exp(-2j * n * th)
    pred = (1 - np.abs(wv) ** 2) / np.abs(1 + wv) ** 2
    print(f"  angle map at 1e5 random angles: min Theta' = {dTh.min():.4f} > 0;"
          f" max relative |Theta' - (1-|w|^2)/|1+w|^2| / Theta' = {np.max(np.abs(dTh - pred) / pred):.1e}")
    hfun = lambda z: z * (1 + b * (np.conj(z) / z) ** n) ** (1.0 / n)
    z1 = (rng.random(200000) * 2 - 1) + 1j * (rng.random(200000) * 2 - 1)
    z2 = z1 + 10 ** rng.uniform(-6, 0, 200000) * np.exp(2j * np.pi * rng.random(200000))
    ratio = np.abs(hfun(z1) - hfun(z2)) / np.abs(z1 - z2)
    print(f"  ratios on 2e5 random pairs in [{ratio.min():.4f}, {ratio.max():.4f}]  vs [1/L_b, L_b] = [{1 / Lb:.4f}, {Lb:.4f}]")
    print()
    print(f"runtime {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
