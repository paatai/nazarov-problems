"""Fourier-coefficient check for the general construction (evidence only).

N >= 3, 1 <= s <= N-2, gcd(s,N)=1, alpha=(N-s-1)/N, lambda=e^{i pi (N+1)/N},
f = a + conj(lambda) e^{i(s-N)t} conj(a),  a=(1+e^{iNt})^{-alpha},  g = 1/conj(f).

Arc formula (checked below against the definition): on the arc m, i.e.
|theta| < pi with theta = N t - 2 pi m,
    f(t) = (2 cos(theta/2))^(-alpha) e^{-i alpha theta/2} (1 + mu_m e^{-it}),
    mu_m = conj(lambda) e^{-2 pi i alpha m}.
Each half-arc is parametrised by the distance eps to its endpoint,
eps = (pi/N) u^k, so all endpoint singularities become bounded and nothing
is computed with cancellation.  Quadrature: tanh-sinh in u, at two step
sizes (the difference estimates the quadrature error).
"""
from math import gcd, ceil
from multiprocessing import Pool
import random
import mpmath as mp

mp.mp.dps = 30
I = mp.mpc(0, 1)


def ts_rule(eta, T=mp.mpf(4.2)):
    """tanh-sinh nodes on (0,1): returns list of (u, w)."""
    out = []
    j = -int(T / eta)
    while j * eta <= T:
        tau = j * eta
        e = mp.exp(-mp.pi * mp.sinh(tau))
        u = 1 / (1 + e)
        w = eta * mp.pi * mp.cosh(tau) * u * (e / (1 + e))
        out.append((u, w))
        j += 1
    return out


def case(args):
    N, s, nmax = args
    alpha = mp.mpf(N - s - 1) / N
    lam = mp.expjpi(mp.mpf(N + 1) / N)
    lamc = mp.conj(lam)
    h = mp.pi / N
    k = max(ceil(1 / alpha), ceil(1 / (1 - alpha))) + 1

    def f_def(t):
        a = (1 + mp.expj(N * t)) ** (-alpha)
        return a + lamc * mp.expj((s - N) * t) * mp.conj(a)

    def mu(m):
        return lamc * mp.expj(-2 * mp.pi * alpha * m)

    def f_arc(t):
        m = int(mp.nint(N * t / (2 * mp.pi)))
        th = N * t - 2 * mp.pi * m
        return (2 * mp.cos(th / 2)) ** (-alpha) * mp.expj(-alpha * th / 2) * (1 + mu(m) * mp.expj(-t))

    random.seed(1)
    arc_err = max(abs(f_def(t) - f_arc(t)) / abs(f_def(t))
                  for t in [mp.mpf(random.uniform(-3.1, 3.1)) for _ in range(30)])

    def half_arc_values(m, side, eps):
        """(t, f(t)) at distance eps from the endpoint c_m + side*h, inside arc m."""
        c = 2 * mp.pi * m / N
        endpoint = c + side * h
        t = endpoint - side * eps
        th = side * (mp.pi - N * eps)
        amp = (2 * mp.sin(N * eps / 2)) ** (-alpha) * mp.expj(-alpha * th / 2)
        kappa = mu(m) * mp.expj(-endpoint)
        if abs(1 + kappa) < mp.mpf(10) ** (-20):
            B = 1 - mp.expj(side * eps)  # kappa == -1 exactly (zero at endpoint)
        else:
            B = 1 + kappa * mp.expj(side * eps)
        return t, amp * B

    def coeffs(rule):
        ns = list(range(-nmax, nmax + 1))
        F = {n: mp.mpc(0) for n in ns}
        G = {n: mp.mpc(0) for n in ns}
        for m in range(N):
            for side in (1, -1):
                for u, w in rule:
                    eps = h * u ** k
                    jac = h * k * u ** (k - 1) * w
                    t, fv = half_arc_values(m, side, eps)
                    gv = 1 / mp.conj(fv)
                    for n in ns:
                        e = mp.expj(-n * t) * jac
                        F[n] += fv * e
                        G[n] += gv * e
        return ({n: F[n] / (2 * mp.pi) for n in ns}, {n: G[n] / (2 * mp.pi) for n in ns})

    F1, G1 = coeffs(ts_rule(mp.mpf(1) / 16))
    F2, G2 = coeffs(ts_rule(mp.mpf(1) / 32))
    qerr = max(max(abs(F1[n] - F2[n]), abs(G1[n] - G2[n])) for n in F1)

    def in_specf(n):
        return (n % N == 0 and n >= 0) or ((n - s) % N == 0 and n < 0)

    def fhat_exact(n):
        if n % N == 0 and n >= 0:
            return mp.binomial(-alpha, n // N)
        if (n - s) % N == 0 and n < 0:
            return lamc * mp.binomial(-alpha, (s - n) // N - 1)
        return mp.mpc(0)

    g_on = max(abs(G2[n]) for n in G2 if in_specf(n))
    g_off = max(abs(G2[n]) for n in G2 if not in_specf(n))
    f_off = max(abs(F2[n]) for n in F2 if not in_specf(n))
    f_err = max(abs(F2[n] - fhat_exact(n)) for n in F2)
    return (f"=== N={N}, s={s}, alpha={mp.nstr(alpha, 6)}, k={k}, |n|<={nmax}\n"
            f"  arc formula vs definition (rel.):        {mp.nstr(arc_err, 3)}\n"
            f"  quadrature error estimate (step halving): {mp.nstr(qerr, 3)}\n"
            f"  max |ghat(n)|, n in spec-set of f:        {mp.nstr(g_on, 3)}\n"
            f"  max |ghat(n)|, n off spec-set (scale):    {mp.nstr(g_off, 3)}\n"
            f"  max |fhat(n)|, n off spec-set:            {mp.nstr(f_off, 3)}\n"
            f"  max |fhat(n) - binomial formula|:         {mp.nstr(f_err, 3)}")


if __name__ == "__main__":
    cases = [(3, 1), (4, 1), (5, 1), (5, 2), (5, 3), (6, 1), (7, 3), (7, 5)]
    for (N, s) in cases:
        assert gcd(N, s) == 1 and 1 <= s <= N - 2
    with Pool(len(cases)) as p:
        for out in p.map(case, [(N, s, 2 * N + 2) for (N, s) in cases]):
            print(out, flush=True)
