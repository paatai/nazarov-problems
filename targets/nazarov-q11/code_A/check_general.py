"""Numerical check of the general construction (evidence only).

N >= 3, 1 <= s <= N-2, gcd(s,N)=1, alpha=(N-s-1)/N, lambda^N = (-1)^{N+1},
zeta=e^{iNt}, a=(1+zeta)^{-alpha},
f = a + conj(lambda) e^{i(s-N)t} conj(a),   g = 1/conj(f)   (so f*conj(g) == 1).
Claim: ghat(n)=0 for n in NZ_{>=0} u (s+NZ_{<0}); fhat(n)=0 outside that set.
Also checks the closed forms  conj(G_0)=zeta(1+zeta)^{alpha-1},
G_s=(-1)^{N-1} lambda^{N-1}(1+zeta)^{alpha-1},  |G_rho|=|1+zeta|^{alpha-1}.
"""
import sys
from math import gcd
import mpmath as mp

mp.mp.dps = 25
I = mp.mpc(0, 1)


def make(N, s):
    alpha = mp.mpf(N - s - 1) / N
    lam = mp.e ** (I * mp.pi * (N + 1) / N)
    lamc = mp.conj(lam)

    def a_of(t):
        z = mp.e ** (I * N * t)
        return z, (1 + z) ** (-alpha)

    def f(t):
        z, a = a_of(t)
        return a + lamc * mp.e ** (I * (s - N) * t) * mp.conj(a)

    def g(t):
        return 1 / mp.conj(f(t))

    def comp(t, rho):
        # polyphase component e^{i rho t} G_rho(zeta) of g
        w = mp.e ** (2 * I * mp.pi / N)
        return sum(w ** (-rho * j) * g(t + 2 * mp.pi * j / N) for j in range(N)) / N

    return alpha, lam, f, g, comp


def coeff(h, n, N):
    pts = [(2 * j - 1) * mp.pi / N for j in range(N + 1)]  # singular points of a(zeta)
    return mp.quad(lambda t: h(t) * mp.e ** (-I * n * t), pts) / (2 * mp.pi)


def run(N, s, nmax):
    alpha, lam, f, g, comp = make(N, s)
    print(f"=== N={N}, s={s}, alpha={mp.nstr(alpha, 6)}, lambda^N={mp.nstr(lam ** N, 6)}")
    # closed forms of the components at random points
    import random
    random.seed(N * 100 + s)
    err0 = errs = errmod = 0
    for _ in range(40):
        t = mp.mpf(random.uniform(-3.1, 3.1))
        z = mp.e ** (I * N * t)
        G0 = comp(t, 0)  # = G_0(zeta)
        Gs = comp(t, s) * mp.e ** (-I * s * t)
        err0 = max(err0, abs(mp.conj(G0) - z * (1 + z) ** (alpha - 1)))
        errs = max(errs, abs(Gs - (-1) ** (N - 1) * lam ** (N - 1) * (1 + z) ** (alpha - 1)))
        for rho in range(N):
            errmod = max(errmod, abs(abs(comp(t, rho)) - abs(1 + z) ** (alpha - 1)))
    print("  closed-form errors: G0", mp.nstr(err0, 3), " Gs", mp.nstr(errs, 3), " |G_rho|", mp.nstr(errmod, 3))
    Fset = lambda n: (n % N == 0 and n >= 0) or (n % N == s and n < 0)
    worst_g_on_F = 0
    worst_f_off_F = 0
    big_g = 0
    for n in range(-nmax, nmax + 1):
        gn = abs(coeff(g, n, N))
        fn = abs(coeff(f, n, N))
        if Fset(n):
            worst_g_on_F = max(worst_g_on_F, gn)
        else:
            worst_f_off_F = max(worst_f_off_F, fn)
            big_g = max(big_g, gn)
    print(f"  max |ghat| on spec-set of f (|n|<={nmax}): {mp.nstr(worst_g_on_F, 3)}")
    print(f"  max |fhat| off spec-set of f:            {mp.nstr(worst_f_off_F, 3)}")
    print(f"  (scale) max |ghat| off spec-set of f:     {mp.nstr(big_g, 3)}")


if __name__ == "__main__":
    cases = [(3, 1), (4, 1), (5, 1), (5, 2), (5, 3), (6, 1), (7, 3), (7, 5)]
    for N, s in cases:
        assert gcd(s, N) == 1 and 1 <= s <= N - 2
        run(N, s, 3 * N)
        sys.stdout.flush()
