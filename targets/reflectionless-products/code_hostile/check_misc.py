"""Hostile checks: c_{d,s}; Lemma 6.4 (and the Getoor constant); Prop 6.3 Fourier coefficient;
Prop 5.1 (field zero on (0,inf), uniqueness of lambda, Theta), and an independent brute-force evaluation of
ell_nu(g) for nu = t_+^{beta/2-1} dt directly from Lemma 1.1' (no use of Lemma 2.1 / the scaling argument).
"""
import numpy as np
import mpmath as mp
from scipy import integrate

mp.mp.dps = 20


def c_ds(d, s):
    beta = s - d + 1
    return mp.pi ** ((d - 1) / 2) * mp.gamma((beta + 1) / 2) / mp.gamma((s + 1) / 2)


def check_cds():
    print("c_{d,s}: direct integral of K_d over R^{d-1} (Cartesian) vs closed form")
    for d, s, t in [(2, 1.3, 0.7), (2, 1.8, -2.0), (3, 2.4, 1.5), (3, 2.9, -0.4)]:
        beta = s - d + 1
        if d == 2:
            val = mp.quad(lambda x: t / (x * x + t * t) ** ((s + 1) / 2), [-mp.inf, 0, mp.inf])
            horiz = mp.quad(lambda x: x / (x * x + t * t) ** ((s + 1) / 2), [-50, 0, 50])
        else:
            val = mp.quad(lambda x, y: t / (x * x + y * y + t * t) ** ((s + 1) / 2), [-mp.inf, 0, mp.inf], [-mp.inf, 0, mp.inf])
            horiz = 0
        pred = c_ds(d, s) * mp.sign(t) * abs(t) ** (-beta)
        print(f"   d={d} s={s} t={t}: integral={float(val):.12f}  c_ds*k(t)={float(pred):.12f}  (horizontal comp on [-50,50]: {float(horiz):.1e})")


def check_lemma64():
    print("Lemma 6.4: int_{-1}^1 k(x-v)(1-v^2)^{beta/2} dv = C_beta x, C_beta = pi beta / sin(pi beta/2)")
    for beta in [0.2, 0.5, 0.8, 0.95]:
        C = mp.pi * beta / mp.sin(mp.pi * beta / 2)
        errs = []
        for x in [-0.9, -0.3, 0.1, 0.55, 0.97]:
            f = lambda v: mp.sign(x - v) * abs(x - v) ** (-beta) * (1 - v * v) ** (beta / 2)
            val = mp.quad(f, [-1, x, 1])
            errs.append(abs(val - C * x))
        # Getoor constant: int (rho(y)-rho(v))|y-v|^{-1-beta} dv = pi/sin(pi beta/2), at y=0.3
        y = mp.mpf('0.3')
        rho = lambda v: (1 - v * v) ** (beta / 2) if abs(v) < 1 else mp.mpf(0)
        g = lambda v: (rho(y) - rho(v)) * abs(y - v) ** (-1 - beta)
        G = mp.quad(g, [-mp.inf, -1, y, 1, mp.inf])
        print(f"   beta={beta}: max|F(x)-C x| over 5 points = {float(max(errs)):.1e};  Getoor integral at y=0.3: "
              f"{float(G):.12f} vs pi/sin(pi b/2) = {float(mp.pi / mp.sin(mp.pi * beta / 2)):.12f}")


def check_prop63():
    print("Prop 6.3: hat Phi(m) = -2i sign(m) Gamma(1-beta) cos(pi beta/2) (2 pi |m|)^{beta-1}")
    for beta in [0.3, 0.7]:
        Phi = lambda x: mp.zeta(beta, x) - mp.zeta(beta, 1 - x)
        for m in [1, 2, 5]:
            val = mp.quad(lambda x: Phi(x) * mp.exp(-2j * mp.pi * m * x), [0, 0.5, 1])
            pred = -2j * mp.gamma(1 - beta) * mp.cos(mp.pi * beta / 2) * (2 * mp.pi * m) ** (beta - 1)
            print(f"   beta={beta} m={m}: numeric={complex(val):.10f}  formula={complex(pred):.10f}")


def check_prop51():
    print("Prop 5.1")
    for beta in [0.3, 0.5, 0.8]:
        lam = beta / 2 - 1
        # (a) V(t) = int k(t-tau) tau^lam dtau at t=1.7 for lam and for lam +- 0.05
        for l2 in [lam - 0.05, lam, lam + 0.05]:
            t = mp.mpf('1.7')
            V = mp.quad(lambda u: (t - u) ** (-beta) * u ** l2, [0, t]) - mp.quad(lambda u: (u - t) ** (-beta) * u ** l2, [t, 2 * t, mp.inf])
            print(f"   beta={beta} lambda={float(l2):+.3f}: V(1.7) = {float(V):+.3e}")
        Th_closed = mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta)
        Th_log = mp.quad(lambda u: (1 - u) ** (-beta) * u ** lam * mp.log(1 / u), [0, 0.5, 1])

        def e(x):
            if x < 1:
                return mp.quad(lambda w: w ** (-beta) * (x + w) ** lam, [1, mp.inf])
            return mp.quad(lambda v: v ** (-beta) * ((x - v) ** lam - (x + v) ** lam), [0, 1])
        Th_e = mp.quad(lambda x: e(x) * x ** lam, [0, 1, 2, 10, mp.inf])
        print(f"   beta={beta}: Theta closed={float(Th_closed):.8f}  log-integral={float(Th_log):.8f}  int e(x)x^lam={float(Th_e):.8f}")


def brute_ell_halfline(beta):
    """ell_nu(g) for nu = t_+^lam dt, lam = beta/2-1, g = tent_0 - c*tent_3, from Lemma 1.1' with J=(-2,5):
    ell = 1/2 iint_{J x J} k(t-tau)[g(tau)-g(t)] dnu dnu + int_{J^c} k(g nu) dnu.  Predicted: Theta * g(0) = Theta."""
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
        # int_0^5 k(t-tau)[g(tau)-g(t)] tau^lam dtau
        f = lambda tau: kk(t - tau) * (g(tau) - g(t))
        brk = sorted(set([p for p in pts + [t] if 0 < p < 5]))
        # first piece [0, b0] with algebraic weight at 0
        b0 = min(brk[0], 0.5)
        val = integrate.quad(f, 0, b0, weight='alg', wvar=(lam, 0), limit=200)[0]
        grid = [b0] + [p for p in brk if p > b0] + [5.0]
        for a_, b_ in zip(grid[:-1], grid[1:]):
            if b_ > a_:
                val += integrate.quad(lambda tau: f(tau) * tau ** lam, a_, b_, limit=200)[0]
        return val

    # outer integral over t in (0,5) with weight t^lam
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
    check_lemma64()
    check_prop63()
    check_prop51()
    print("Prop 5.1(b) brute force from the definition (Lemma 1.1'), g = tent_0 - c tent_3, g(0)=1:")
    for beta in [0.5, 0.8]:
        ell, Th, I1, I2 = brute_ell_halfline(beta)
        print(f"   beta={beta}: ell_nu(g) = {ell:.6f}  (local {I1:.6f} + far {I2:.6f});  Theta = {Th:.6f}")
