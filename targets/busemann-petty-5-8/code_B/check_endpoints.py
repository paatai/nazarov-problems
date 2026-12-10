"""Endpoint formulas of constructor_B.md Sec. 2 as identities for the section function A of ANY body of revolution
(no (BP5) used), tested on smooth non-ellipsoidal meridians  x^2/R^2 + y^2/Z^2 + eps x^2 y^2 = 1.
  (a) equator (Lemma 2.0 / Prop 2.1), n >= 5:  A'(1)/A(1) = (3-n) + (n-4) mu'/mu,
      mu = int_0^1 g (1-z^2)^{(n-4)/2},  mu' = int_0^1 g (1-z^2)^{(n-6)/2};   A'(1) by one-sided numerical differentiation.
  (b) pole (Prop 2.2), n >= 3:  (A(s)/A(0) - 1)/s^2 -> (1 - R kappa_e)/2,  kappa_e = R/Z^2 + eps R^3.
  (c) Radon bound b >= -R^-2 (Lemma 5.3) for the same meridians.
Run: nice -n 10 python3 check_endpoints.py > check_endpoints.txt
"""
import mpmath as mp

mp.mp.dps = 30


def rho_of(R, Z, eps):
    """radial function of the meridian at elevation phi"""
    def rho(phi):
        c, s = mp.cos(phi), mp.sin(phi)
        a = eps * c ** 2 * s ** 2
        b = c ** 2 / R ** 2 + s ** 2 / Z ** 2
        r2 = 2 / (b + mp.sqrt(b ** 2 + 4 * a))
        return mp.sqrt(r2)
    return rho


def section(n, g, s):
    w = lambda x: (1 - x ** 2) ** (mp.mpf(n - 4) / 2)
    return mp.quad(lambda x: g(s * x) * w(x), [0, 1])


for (R, Z, eps) in [(1, mp.mpf('0.6'), mp.mpf('0.3')), (2, mp.mpf('2.3'), mp.mpf('0.05')), (1, mp.mpf('1.7'), mp.mpf('-0.1'))]:
    rho = rho_of(R, Z, eps)
    kap = R / Z ** 2 + eps * R ** 3
    print(f"meridian x^2/R^2+y^2/Z^2+eps x^2y^2=1, R={R}, Z={mp.nstr(Z,4)}, eps={mp.nstr(eps,3)}; kappa_e={mp.nstr(kap,8)}")
    for n in [3, 4, 5, 6, 7]:
        g = lambda z: rho(mp.asin(z)) ** (n - 1)
        line = f"  n={n}:"
        if n >= 5:
            A = lambda s: section(n, g, s)
            dA = mp.diff(A, 1, direction=-1)
            mu = mp.quad(lambda z: g(z) * (1 - z ** 2) ** (mp.mpf(n - 4) / 2), [0, 1])
            mup = mp.quad(lambda z: g(z) * (1 - z ** 2) ** (mp.mpf(n - 6) / 2), [0, 1])
            line += f" (a) A'(1)/A(1) - [(3-n)+(n-4)mu'/mu] = {mp.nstr(dA / A(1) - ((3 - n) + (n - 4) * mup / mu), 3)};"
        A0 = section(n, g, 0)
        vals = []
        for s in [mp.mpf('1e-2'), mp.mpf('1e-3')]:
            vals.append((section(n, g, s) / A0 - 1) / s ** 2)
        line += f" (b) (A(s)/A(0)-1)/s^2 at s=1e-2,1e-3: {mp.nstr(vals[0],8)}, {mp.nstr(vals[1],8)} vs (1-R kappa_e)/2 = {mp.nstr((1-R*kap)/2,8)}"
        print(line, flush=True)
    bmin = min((rho(mp.asin(s)) ** -2 - mp.mpf(R) ** -2) / s ** 2 for s in [mp.mpf(i) / 50 for i in range(1, 51)])
    print(f"  (c) min_s b(s) = {mp.nstr(bmin,8)} >= -R^-2 = {mp.nstr(-mp.mpf(R)**-2,8)}: {bmin >= -mp.mpf(R)**-2}", flush=True)
