"""Independent checks of Lemma 3.1, Theorem 1.2, Corollary 1.3, Lemma 4.5 (numerical evidence, not used in proofs).

(1) m_l(zeta) computed from the kernel j(t, u) by quadrature (no Gamma function), compared with -c0 * zeta * K_l(zeta).
(2) sign of b_l(tau) on grids for good pairs and for pairs that are not good.
(3) the numbers s_d, the list of integer pairs in Corollary 1.3(d), the closed forms in the proof.
(4) limits in Lemma 4.5, also for a pair with equality in (1.6).
"""
import numpy as np
from scipy.special import loggamma, digamma, gamma, eval_gegenbauer
from scipy.optimize import brentq

GLx, GLw = np.polynomial.legendre.leggauss(40)


def panels(edges):
    """composite Gauss-Legendre nodes and weights"""
    e = np.asarray(edges, float)
    h = np.diff(e) / 2
    m = (e[1:] + e[:-1]) / 2
    return (m[:, None] + h[:, None] * GLx[None, :]).ravel(), (h[:, None] * GLw[None, :]).ravel()


def c0(s, d):
    return np.pi ** (d / 2) * gamma((d + 1 - s) / 2) / gamma((s - 1) / 2)


def K(l, z, s, d):
    """quotient of Gamma functions; loggamma for the factors with positive real part, functional equation for the other"""
    a = (l - 1 - z) / 2
    pref = 1.0
    while np.min(np.real(a)) <= 0.25:
        pref = pref / a
        a = a + 1
    return pref * np.exp(loggamma((l + s + z) / 2) + loggamma(a) - loggamma((l + d - s - z) / 2) - loggamma((l + d + 1 + z) / 2))


def b_norm(l, tau, s, d):
    """b_l(tau) * pi / c0 = tau Im k_l(tau)"""
    return tau * np.imag(K(l, 1j * tau, s, d))


def J(rho, u, s):
    r2 = (rho - 1) ** 2 + 2 * rho * (1 - u)
    # J = |y|^{-s-1} [ (1 - y.grad)|y-z|^{1-s} - |z|^{1-s} ],  y.grad |y-z|^{1-s} = (1-s)|y-z|^{-s-1}(rho^2 - rho u)
    return rho ** (-s - 1) * (r2 ** ((1 - s) / 2) - (1 - s) * r2 ** (-(s + 1) / 2) * (rho * rho - rho * u) - 1)


def jl(l, t, s, d):
    lam = (d - 2) / 2
    rho = np.exp(t)
    area = 2 * np.pi ** ((d - 1) / 2) / gamma((d - 1) / 2)
    # geometric panels in theta towards 0 (the singularity is at theta = 0, t = 0)
    a = max(abs(t), 1e-12)
    ed = [0.0]
    x = a / 4
    while x < np.pi:
        ed.append(x)
        x *= 2
    ed.append(np.pi)
    th, w = panels(ed)
    u = np.cos(th)
    one_minus_u = 2 * np.sin(th / 2) ** 2
    r2 = (rho - 1) ** 2 + 2 * rho * one_minus_u
    rr = rho * rho - rho * u
    val = rho ** (-s - 1) * (r2 ** ((1 - s) / 2) - (1 - s) * r2 ** (-(s + 1) / 2) * rr - 1)
    P = eval_gegenbauer(l, lam, u) / eval_gegenbauer(l, lam, 1.0)
    return np.exp(s * t) * area * np.sum(w * val * P * np.sin(th) ** (d - 2))


def ml(l, zetas, s, d):
    ed = [0.0] + [2.0 ** k for k in range(-40, 1)] + [2, 4, 6, 9, 13, 18, 24, 30]
    tp, w = panels(ed)
    jp = np.array([jl(l, t, s, d) for t in tp])
    # for t << 0 the bracket is a difference of nearly equal numbers; use only |t| <= 14 there and the known decay e^{t}
    keep = tp <= 13
    jm = np.array([jl(l, -t, s, d) if k else 0.0 for t, k in zip(tp, keep)])
    return [np.sum(w * jp * np.exp(-z * tp)) + np.sum(w * jm * np.exp(z * tp)) for z in zetas]


def G(s, d):
    return digamma(s / 2) + digamma((d - s) / 2) - digamma(1.5) - digamma((d + 1) / 2)


if __name__ == "__main__":
    print("(1) Mellin transform of j_l by quadrature against Lemma 3.1", flush=True)
    worst = 0
    for (s, d) in [(1.5, 3), (2.0, 3), (1.3, 4), (2.6, 5), (4.4, 7), (6.0, 12)]:
        for l in [0, 1, 2, 3, 5]:
            zs = [0.3j, 2j, 0.4 + 1.1j, -0.5 + 0.7j]
            v = ml(l, zs, s, d)
            for z, a1 in zip(zs, v):
                a2 = -c0(s, d) * z * K(l, z, s, d)
                err = abs(a1 - a2) / abs(a2)
                worst = max(worst, err)
            print(f"  s={s} d={d} l={l}: at zeta=0.3i quadrature {v[0]:.7g}, formula {-c0(s,d)*zs[0]*K(l,zs[0],s,d):.7g}", flush=True)
    print(f"  largest relative error over all 120 values: {worst:.2e}", flush=True)

    print("(2) minimum of tau Im k_l(tau) (1+tau)^{d+1-s} / min(1,tau^2) over a grid (l<=40, 1e-3<=tau<=300)", flush=True)
    taus = 10 ** np.linspace(-3, 2.5, 111)
    for d in range(3, 12):
        w = (np.inf, None)
        for s in 1 + (d - 1) * np.arange(1, 80) / 80:
            for l in range(0, 41):
                v = b_norm(l, taus, s, d) * (1 + taus) ** (d + 1 - s) / np.minimum(1, taus ** 2)
                i = int(np.argmin(v))
                if v[i] < w[0]:
                    w = (v[i], (round(float(s), 4), l, float(f"{taus[i]:.3g}")))
        print(f"  d={d}: min = {w[0]:.5g} at (s,l,tau) = {w[1]}", flush=True)
    mism = 0
    rng = np.random.default_rng(1)
    for _ in range(4000):
        d = int(rng.integers(3, 41))
        s = float(1 + (d - 1) * rng.random())
        g = G(s, d)
        if abs(g) < 1e-3:
            continue
        neg = any(np.min(b_norm(l, taus, s, d)) < 0 for l in range(0, 6))
        mism += (neg != (g > 0))
    print("  random pairs (d<=40): mismatches between the sign of D_d(s) and the sign of min b_l:", mism, flush=True)

    print("(3) numbers")
    for d in [12, 13, 14, 15, 16, 17, 20, 50, 200, 1000]:
        print(f"  s_{d} = {brentq(lambda x: G(x, d), 3, d / 2):.6f}")

    def claimed(n, d):
        k = min(n, d - n)
        return d <= 11 or k <= 3 or (k == 4 and d <= 15) or (k == 5 and d == 12)
    print("  list of Corollary 1.3(d) agrees with D_d(n) <= 0 for all 2<=n<d<=300:",
          all((G(n, d) <= 0) == claimed(n, d) for d in range(3, 301) for n in range(2, d)))
    print(f"  -D_11(11/2) = {-G(5.5, 11):.10f};  4log2-pi+199/420 = {4*np.log(2)-np.pi+199/420:.10f}")
    print(f"  D_12(6) = {G(6, 12):.10f};  1+4log2-13016/3465 = {1+4*np.log(2)-13016/3465:.10f}")
    for d in (15, 16):
        print(f"  n=4, d={d}: left {2*np.log(2)-1:.6f}, right {digamma((d+1)/2)-digamma((d-4)/2):.6f}")
    for d in (12, 13):
        print(f"  n=5, d={d}: left {2/3:.6f}, right {digamma((d+1)/2)-digamma((d-5)/2):.6f}")

    print("(4) Lemma 4.5")
    for (s, d) in [(2.5, 5), (4.0, 9)]:
        for l in [0, 1, 2, 5]:
            M, Mp = (s + 1) / 2, (d - s + 1) / 2
            t = 2000.0
            # |k_l| eta^{d+1-s} -> 1, Theta_l ~ M M' / eta
            pred = M * Mp * 2 ** (d + 2 - s)
            small = b_norm(l, 1e-4, s, d) / (1 if l == 1 else 1e-8)
            print(f"  s={s} d={d} l={l}: tau Im k_l tau^(d+1-s) at 2000: {b_norm(l,t,s,d)*t**(d+1-s):.6g}, limit {pred:.6g}; small-tau quotient {small:.6g}")
        lim = 2 * gamma((1 + s) / 2) / gamma((d + 1 - s) / 2) / gamma((d + 2) / 2)
        print(f"    (3.7): b_1(0) pi/c0 = {lim:.8g}, computed at tau=1e-4: {b_norm(1, 1e-4, s, d):.8g}")
    sd = brentq(lambda x: G(x, 12), 3, 6, xtol=1e-15)
    from mpmath import mp, mpf, mpc, gamma as mg, psi, findroot, im
    mp.dps = 40
    S = findroot(lambda x: psi(0, x / 2) + psi(0, (12 - x) / 2) - psi(0, mpf(3) / 2) - psi(0, mpf(13) / 2), mpf(sd))
    for t in [mpf(10) ** -1, mpf(10) ** -2, mpf(10) ** -3]:
        z = mpc(0, t)
        k = mg((S + z) / 2) * mg((-1 - z) / 2) / (mg((12 - S - z) / 2) * mg((13 + z) / 2))
        print(f"  equality case s=s_12={float(S):.6f}: tau Im k_0 / tau^4 at tau={float(t)}: {float(t*im(k)/t**4):.8g}")
