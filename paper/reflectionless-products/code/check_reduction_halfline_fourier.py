"""Numerical checks of constants in Theorem A, Proposition G and Proposition H, Section 8.3(d).

(1) Theorem A: the constant c_{d,s} = pi^((d-1)/2) Gamma((beta+1)/2) / Gamma((s+1)/2) of (2.2), by direct integration
    of the vertical component of K(x', t) = (x', t)/|(x', t)|^(s+1) over x' in R^(d-1).
(2) Proposition H: the Fourier coefficients of Phi_1,
    hat Phi_1(m) = -2i sign(m) Gamma(1-beta) cos(pi beta/2) (2 pi |m|)^(beta-1).
(3) Proposition G(i): V(t) = int_0^inf k(t - tau) tau^gamma dtau at t = 1.7 vanishes for gamma = lambda = beta/2 - 1
    and changes sign at gamma = lambda -+ 0.05 (direct quadrature with singularity-removing substitutions).
(4) Proposition G(ii): Theta = int_0^inf e(x) x^lambda dx against B(beta/2, 1-beta) pi cot(pi beta/2), where
    e(x) = int_{y>0, |x-y|<1} k(x-y) y^lambda dy; the inner integrals are written with Gauss hypergeometric functions.
(5) Proposition G(ii), independently of the scaling argument: ell_nu(g) for nu = t_+^lambda dt and a function g with
    g(0) = 1, int g dnu = 0, directly from (2.7) with J = (-2, 5) (the field outside J is integrated numerically).
"""
import numpy as np
import mpmath as mp
from scipy import integrate

mp.mp.dps = 30


def c_ds(d, s):
    beta = s - d + 1
    return mp.pi ** (mp.mpf(d - 1) / 2) * mp.gamma((beta + 1) / 2) / mp.gamma((s + 1) / 2)


def check_cds():
    print("(1) c_{d,s}: integral of the vertical component over R^(d-1) vs c_{d,s} k(t)")
    for d, s, t in [(2, 1.3, 0.7), (2, 1.8, -2.0), (3, 2.4, 1.5), (3, 2.9, -0.4)]:
        s, t = mp.mpf(s), mp.mpf(t)
        beta = s - d + 1
        if d == 2:
            val = mp.quad(lambda x: t / (x * x + t * t) ** ((s + 1) / 2), [-mp.inf, 0, mp.inf])
        else:
            val = mp.quad(lambda x, y: t / (x * x + y * y + t * t) ** ((s + 1) / 2),
                          [-mp.inf, 0, mp.inf], [-mp.inf, 0, mp.inf])
        pred = c_ds(d, s) * mp.sign(t) * abs(t) ** (-beta)
        print(f"   d={d} s={float(s)} t={float(t)}: integral={float(val):.12f}  c_ds*k(t)={float(pred):.12f}")


def check_fourier():
    print("(2) Fourier coefficients of Phi_1")
    for beta in [mp.mpf('0.3'), mp.mpf('0.7')]:
        Phi = lambda x: mp.zeta(beta, x) - mp.zeta(beta, 1 - x)
        for m in [1, 2, 5]:
            val = mp.quad(lambda x: Phi(x) * mp.exp(-2j * mp.pi * m * x), mp.linspace(0, 1, 2 * m + 1))
            pred = -2j * mp.gamma(1 - beta) * mp.cos(mp.pi * beta / 2) * (2 * mp.pi * m) ** (beta - 1)
            print(f"   beta={float(beta)} m={m}: numeric={complex(val):.12f}  formula={complex(pred):.12f}")


def V(t, gamma, beta):
    """int_0^inf k(t - tau) tau^gamma dtau, -1 < gamma < beta - 1, by quadrature."""
    a = beta - gamma - 1
    p, q = 1 / (1 + gamma), 1 / (1 - beta)
    left1 = mp.quad(lambda r: (t - r ** p) ** (-beta), [0, (t / 2) ** (1 + gamma)]) * p
    left2 = mp.quad(lambda r: (t - r ** q) ** gamma, [0, (t / 2) ** (1 - beta)]) * q
    right1 = mp.quad(lambda r: (t + r ** q) ** gamma, [0, t ** (1 - beta)]) * q
    right2 = (2 * t) ** (1 + gamma - beta) / a * mp.quad(lambda z: (1 - z ** (1 / a) / 2) ** (-beta), [0, 1])
    return left1 + left2 - right1 - right2


def e_small(x, beta):
    """e(x) for 0 < x < 1 via (i): int_1^inf w^-beta (x+w)^lambda dw."""
    lam = beta / 2 - 1
    return 2 / beta * mp.hyp2f1(-lam, beta / 2, 1 + beta / 2, -x)


def e_def_small(x, beta):
    """e(x) for 0 < x < 1 from the definition: int_0^x (x-y)^-beta y^lam dy - int_0^1 v^-beta (x+v)^lam dv."""
    lam = beta / 2 - 1
    return (x ** (lam + 1 - beta) * mp.beta(lam + 1, 1 - beta)
            - x ** lam / (1 - beta) * mp.hyp2f1(-lam, 1 - beta, 2 - beta, -1 / x))


def e_large(x, beta):
    """e(x) for x >= 1 from the definition: int_0^1 v^-beta [(x-v)^lam - (x+v)^lam] dv."""
    lam = beta / 2 - 1
    return x ** lam / (1 - beta) * (mp.hyp2f1(-lam, 1 - beta, 2 - beta, 1 / x)
                                    - mp.hyp2f1(-lam, 1 - beta, 2 - beta, -1 / x))


def check_halfline():
    print("(3) Proposition G(i): V(1.7) for gamma = lambda - 0.05, lambda, lambda + 0.05")
    t = mp.mpf('1.7')
    for beta in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        lam = beta / 2 - 1
        vals = [V(t, g, beta) for g in (lam - mp.mpf('0.05'), lam, lam + mp.mpf('0.05'))]
        print(f"   beta={float(beta)}: V = {float(vals[0]):+.6e}, {float(vals[1]):+.1e}, {float(vals[2]):+.6e}")
    print("(4) Proposition G(ii): Theta = int e(x) x^lambda dx vs the closed form")
    for beta in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        lam = beta / 2 - 1
        consist = max(abs(e_small(x, beta) - e_def_small(x, beta)) for x in (mp.mpf('0.2'), mp.mpf('0.5'), mp.mpf('0.9')))
        cont = abs(e_small(mp.mpf(1) - mp.mpf('1e-25'), beta) - e_large(mp.mpf(1), beta))
        q = 1 / (1 + lam)  # x = z^q on (0,1): x^lam dx = q dz
        part1 = mp.quad(lambda z: e_small(z ** q, beta), [0, 1]) * q
        part2 = mp.quad(lambda x: e_large(x, beta) * x ** lam, [1, 2, 10, mp.inf])
        closed = mp.beta(beta / 2, 1 - beta) * mp.pi * mp.cot(mp.pi * beta / 2)
        print(f"   beta={float(beta)}: Theta numeric={float(part1 + part2):.14f}  closed form={float(closed):.14f}  "
              f"difference={float(part1 + part2 - closed):.1e}  "
              f"(two formulas for e on (0,1): {float(consist):.1e}; continuity at 1: {float(cont):.1e})")


def brute_ell_halfline(beta):
    """ell_nu(g) from (2.7) with J = (-2,5), g = tent_0 - c tent_3, g(0) = 1; prediction Theta g(0) = Theta."""
    lam = beta / 2 - 1
    tent0 = lambda t: max(0.0, 1 - abs(t))
    tent3 = lambda t: max(0.0, 1 - abs(t - 3))
    m0 = integrate.quad(lambda t: (1 - t), 0, 1, weight='alg', wvar=(lam, 0))[0]
    m3 = integrate.quad(lambda t: tent3(t) * t ** lam, 2, 4, points=[3])[0]
    c = m0 / m3
    g = lambda t: tent0(t) - c * tent3(t)
    kk = lambda u: np.sign(u) * abs(u) ** (-beta) if u != 0 else 0.0
    pts = [1.0, 2.0, 3.0, 4.0]

    def inner(t):
        # int_0^5 k(t-tau) [g(tau) - g(t)] tau^lam dtau
        f = lambda tau: kk(t - tau) * (g(tau) - g(t))
        brk = sorted(set([p for p in pts + [t] if 0 < p < 5]))
        b0 = min(brk[0], 0.5)
        val = integrate.quad(f, 0, b0, weight='alg', wvar=(lam, 0), limit=200)[0]
        grid = [b0] + [p for p in brk if p > b0] + [5.0]
        for a_, b_ in zip(grid[:-1], grid[1:]):
            if b_ > a_:
                val += integrate.quad(lambda tau: f(tau) * tau ** lam, a_, b_, limit=200)[0]
        return val

    I1 = integrate.quad(inner, 0, 0.5, weight='alg', wvar=(lam, 0), limit=200, epsabs=1e-10)[0]
    for a_, b_ in [(0.5, 1), (1, 2), (2, 3), (3, 4), (4, 5)]:
        I1 += integrate.quad(lambda t: inner(t) * t ** lam, a_, b_, limit=200, epsabs=1e-10)[0]
    I1 *= 0.5

    def kg(t):  # k(g nu)(t) for t >= 5
        v = integrate.quad(lambda tau: kk(t - tau) * tent0(tau), 0, 1, weight='alg', wvar=(lam, 0))[0]
        v -= c * integrate.quad(lambda tau: kk(t - tau) * tent3(tau) * tau ** lam, 2, 4, points=[3])[0]
        return v
    I2 = integrate.quad(lambda t: kg(t) * t ** lam, 5, np.inf, limit=200)[0]
    Th = float(mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta))
    return I1 + I2, Th, I1, I2


if __name__ == "__main__":
    check_cds()
    check_fourier()
    check_halfline()
    print("(5) Proposition G(ii) from (2.7), g = tent_0 - c tent_3, g(0) = 1:")
    for beta in [0.5, 0.8]:
        ell, Th, I1, I2 = brute_ell_halfline(beta)
        print(f"   beta={beta}: ell_nu(g) = {ell:.6f}  (part in J x J: {I1:.6f}, part outside J: {I2:.6f});  Theta = {Th:.6f}")
