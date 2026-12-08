"""Blind reconstruction B: numerical sanity checks (evidence only, not proof).

1. Exact identity  q(t) q(psi(t)) (1 + e1(t)) = F(t)^4,  q = r h^3,
   e1 = (2 h F'^2 - h F F'' - 2 h' F F') / (F^2 r), for a non-Radon smooth body.
2. Q := F^3 / q(psi) equals -6 Psi_2 and Q * Q(psi) = F^3 (1 + e1(psi)) / F(psi).
3. Derivative formula  d/dt Phi_lam(K_t) = (1/2) l(t, lam h) v + (1/(2 lam)) int_a^b v r dbeta.
4. Multipliers m_k(lam) = cos b + (-1)^(k/2) sin(k b)/(k sin b), lam = sin b:
   min_{k>=4 even} |m_k| / lam^2 on b in (0, 0.5].
"""
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(1)
KMAX = 8
coef = {}
for k in range(2, KMAX + 1, 2):
    coef[k] = (rng.normal() * 0.03 / k**2, rng.normal() * 0.03 / k**2)


def hder(t, j=0, c=coef, base=1.0):
    t = np.asarray(t, dtype=float)
    out = np.full_like(t, base if j == 0 else 0.0)
    for k, (a, b) in c.items():
        # derivative of a cos(k t) + b sin(k t)
        ph = j * np.pi / 2
        out = out + k**j * (a * np.cos(k * t + ph) + b * np.sin(k * t + ph))
    return out


def body(c=coef):
    h = lambda t, j=0: hder(t, j, c)
    r = lambda t: h(t) + h(t, 2)

    def x(t):
        return np.stack([h(t) * np.cos(t) - h(t, 1) * np.sin(t),
                         h(t) * np.sin(t) + h(t, 1) * np.cos(t)], -1)

    phi = lambda t: t + np.arctan(h(t, 1) / h(t))

    def psi(t):
        g = lambda b: phi(b) - t - np.pi / 2
        return brentq(g, t, t + np.pi, xtol=1e-15)

    return h, r, x, phi, psi


def spec_deriv(f, n):
    N = len(f)
    k = np.fft.fftfreq(N, d=1.0 / N)
    return np.real(np.fft.ifft((1j * k) ** n * np.fft.fft(f)))


def check_identity():
    h, r, x, phi, psi = body()
    N = 512
    th = 2 * np.pi * np.arange(N) / N
    ps = np.array([psi(t) for t in th])
    X = x(th)
    Y = x(ps)
    F = X[:, 0] * Y[:, 1] - X[:, 1] * Y[:, 0]
    F1 = spec_deriv(F, 1)
    F2 = spec_deriv(F, 2)
    hh, h1, rr = h(th), h(th, 1), r(th)
    e1 = (2 * hh * F1**2 - hh * F * F2 - 2 * h1 * F * F1) / (F**2 * rr)
    q = rr * hh**3
    qpsi = r(ps) * h(ps) ** 3
    err = np.max(np.abs(q * qpsi * (1 + e1) - F**4))
    print("identity max|q q(psi)(1+e1) - F^4| =", err, "  osc F =", F.max() - F.min(),
          " max|e1| =", np.abs(e1).max())
    # Q = F^3/q(psi) ; check Q*Q(psi) = F^3 (1+e1(psi))/F(psi)
    Q = F**3 / qpsi
    # values at psi(theta): interpolate periodic functions spectrally via Fourier sum
    def at(f, s):
        fh = np.fft.fft(f) / N
        k = np.fft.fftfreq(N, d=1.0 / N)
        return np.real(np.exp(1j * np.outer(s, k)) @ fh)
    Qp, Fp, e1p = at(Q, ps), at(F, ps), at(e1, ps)
    err2 = np.max(np.abs(Q * Qp - F**3 * (1 + e1p) / Fp))
    print("max|Q Q(psi) - F^3(1+e1(psi))/F(psi)| =", err2)
    return th, ps, F


def chord_beta(x, t, u):
    """normal angle beta in (t, t+pi) of the chord endpoint at level u (larger e'-coordinate)."""
    g = lambda b: x(np.array([b]))[0] @ np.array([np.cos(t), np.sin(t)]) - u
    return brentq(g, t + 1e-12, t + np.pi - 1e-12, xtol=1e-15)


def Phi_lam(c, lam, t, nq=64):
    h, r, x, phi, psi = body(c)
    e = np.array([np.cos(t), np.sin(t)])
    ep = np.array([-np.sin(t), np.cos(t)])
    H = h(np.array([t]))[0]

    def ell(u):
        bp = chord_beta(x, t, u)
        bm = chord_beta(x, t, -u)
        return x(np.array([bp]))[0] @ ep + x(np.array([bm]))[0] @ ep

    s, w = np.polynomial.legendre.leggauss(nq)
    s = 0.5 * H * (s + 1)
    w = 0.5 * H * w
    return 0.5 * sum(wi * ell(lam * si) for si, wi in zip(s, w))


def check_derivative():
    lam = 0.2
    vco = {4: (0.01, 0.0), 6: (0.0, 0.008), 10: (0.004, 0.003)}
    def comb(tt):
        c = {k: (coef[k][0], coef[k][1]) for k in coef}
        for k, (a, b) in vco.items():
            a0, b0 = c.get(k, (0.0, 0.0))
            c[k] = (a0 + tt * a, b0 + tt * b)
        return c
    v = lambda s: hder(s, 0, vco, base=0.0)
    for t in [0.3, 1.1, 2.0]:
        dt = 1e-5
        fd = (Phi_lam(comb(dt), lam, t) - Phi_lam(comb(-dt), lam, t)) / (2 * dt)
        h, r, x, phi, psi = body(coef)
        H = h(np.array([t]))[0]
        a = chord_beta(x, t, lam * H)
        b = chord_beta(x, t, -lam * H)
        ep = np.array([-np.sin(t), np.cos(t)])
        ell = x(np.array([a]))[0] @ ep + x(np.array([chord_beta(x, t, -lam * H)]))[0] @ ep
        ss, ww = np.polynomial.legendre.leggauss(64)
        bb = 0.5 * (b - a) * (ss + 1) + a
        integ = 0.5 * (b - a) * np.sum(ww * v(bb) * r(bb))
        formula = 0.5 * ell * v(np.array([t]))[0] + integ / (2 * lam)
        print(f"theta={t}: finite diff {fd:.10f}  formula {formula:.10f}  diff {fd-formula:.2e}")


def check_multipliers():
    bs = np.linspace(1e-4, 0.5, 5000)
    ks = np.arange(4, 4001, 2)
    worst = np.inf
    worst0 = np.inf
    for b in bs:
        m = np.cos(b) + (-1.0) ** (ks // 2) * np.sin(ks * b) / (ks * np.sin(b))
        worst = min(worst, np.min(np.abs(m)) / np.sin(b) ** 2)
        worst0 = min(worst0, np.min(m[ks % 4 == 0]))
    print("min_{b<=0.5} min_{k>=4 even} |m_k|/lam^2 =", worst, " (claimed >= 1.4)")
    print("min over k = 0 mod 4 of m_k =", worst0, " (claimed >= 0.4)")


if __name__ == "__main__":
    check_identity()
    check_derivative()
    check_multipliers()
