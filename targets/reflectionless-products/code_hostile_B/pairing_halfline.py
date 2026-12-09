"""Hostile audit B: direct evaluation of the pairing ell_nu(g) from the localization formula (local1),
NOT through the pointwise criterion, for nu = t_+^gamma dt.

ell_nu(g) = 1/2 iint_{JxJ} k(t-tau)[g(tau)-g(t)] dnu dnu + int_{R\\J} k(g nu) dnu,  J = (-2, 3), supp g in [-1, 2].

Near part: by symmetry = int_0^3 rho(tau) int_0^{3-tau} u^{-beta} [g(tau) - g(tau+u)] rho(tau+u) du dtau.
Far part (t >= 3, mean-zero g): k(g nu)(t) = sum_{n>=1} c_n M_n t^{-beta-n}, c_n = (beta)_n/n!, M_n = int tau^n g dnu,
so int_3^inf k(g nu) t^gamma dt = sum_n c_n M_n 3^{1+gamma-beta-n}/(n+beta-1-gamma)   (gamma < beta).

Expected: gamma = beta/2       -> 0                                   (Theorem B1)
          gamma = beta/2 - 1   -> Theta g(0), Theta = pi cot(pi b/2) B(b/2, 1-b)   (paper, Prop. G)
          gamma = beta/2 + 0.1 -> -N(gamma) int g(t) t^{1-beta+2 gamma} dt      ((H1) holds; Lemma pointwise)
"""
import mpmath as mp
import sys

mp.mp.dps = 18


def bump(x):
    # C^1 bump on [-1, 2], equal to (1 - y^2)^2 with y = (x - 0.5)/1.5
    y = (x - mp.mpf("0.5")) / mp.mpf("1.5")
    return (1 - y * y) ** 2 if abs(y) < 1 else mp.mpf(0)


def run(b, gam):
    rho = lambda x: x ** gam if x > 0 else mp.mpf(0)
    # mean-zero g = bump * (x - m) on [0, inf)
    I0 = mp.quad(lambda x: bump(x) * rho(x), [0, 1, 2])
    I1 = mp.quad(lambda x: bump(x) * x * rho(x), [0, 1, 2])
    m = I1 / I0
    g = lambda x: bump(x) * (x - m)

    def inner(tau):
        f = lambda u: u ** (-b) * (g(tau) - g(tau + u)) * rho(tau + u)
        pts = [0, 3 - tau] if tau >= 2 else [0, 2 - tau, 3 - tau]
        return mp.quad(f, pts)

    near = mp.quad(lambda tau: rho(tau) * inner(tau), [0, mp.mpf("0.5"), 1, 2, 3])
    far = mp.mpf(0)
    for n in range(1, 120):
        cn = mp.rf(b, n) / mp.factorial(n)
        Mn = mp.quad(lambda x: x ** n * g(x) * rho(x), [0, 1, 2])
        term = cn * Mn * mp.mpf(3) ** (1 + gam - b - n) / (n + b - 1 - gam)
        far += term
        if abs(term) < mp.mpf(10) ** (-mp.mp.dps):
            break
    return near + far, g(0), g


if __name__ == "__main__":
    for b in [mp.mpf("0.5"), mp.mpf("0.8"), mp.mpf("0.3")]:
        print(f"=== beta = {b}")
        ell, g0, g = run(b, b / 2)
        print(f"  gamma = b/2      : ell(g) = {mp.nstr(ell, 8)}   (g(0) = {mp.nstr(g0, 6)}; B1 predicts 0)")
        ell, g0, g = run(b, b / 2 - 1)
        Theta = mp.pi * mp.cot(mp.pi * b / 2) * mp.beta(b / 2, 1 - b)
        print(f"  gamma = b/2 - 1  : ell(g) = {mp.nstr(ell, 10)}  Theta g(0) = {mp.nstr(Theta * g0, 10)}  (Prop. G)")
        gam = b / 2 + mp.mpf("0.1")
        ell, g0, g = run(b, gam)
        N = mp.beta(gam + 1, 1 - b) - mp.beta(b - gam - 1, 1 - b)
        pred = -N * mp.quad(lambda t: g(t) * t ** (1 - b + 2 * gam), [0, 1, 2])
        print(f"  gamma = b/2 + .1 : ell(g) = {mp.nstr(ell, 10)}  -N int g t^(1-b+2g) = {mp.nstr(pred, 10)}")
        sys.stdout.flush()
