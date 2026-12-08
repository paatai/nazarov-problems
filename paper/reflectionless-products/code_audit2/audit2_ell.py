"""Paper audit 2: direct evaluation of ell_nu(g) for nu = t_+^lam dt from the localized formula (2.7)
(no use of Lemma 3.2, of the scaling argument or of the closed form), for
g = tent_0 - c tent_2 (tents of half-width 1, c chosen so that int g dnu = 0, g(0) = 1), J = (-2, 4).
ell = (1/2) iint_{JxJ} k(t-tau)[g(tau)-g(t)] dnu dnu + int_{R\\J} k(g nu) dnu
    = iint_{0<tau<t<4} (t-tau)^{-beta}[g(tau)-g(t)] tau^lam t^lam + int_4^inf k(g nu)(t) t^lam dt.
Expected (Proposition G(ii)): Theta * g(0) = Theta.  Evidence only.
"""
import mpmath as mp

mp.mp.dps = 15


def run(beta):
    lam = beta / 2 - 1
    q = 1 / (1 + lam)
    Theta = mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta)
    m0 = 1 / ((lam + 1) * (lam + 2))
    m2 = mp.quad(lambda t: (1 - abs(t - 2)) * t ** lam, [1, 2, 3])
    c = m0 / m2

    def g(t):
        return max(mp.mpf(0), 1 - abs(t)) - c * max(mp.mpf(0), 1 - abs(t - 2))

    def pow_left(f, a):
        # int_0^a f(tau) tau^lam dtau
        return a ** (1 + lam) / (1 + lam) * mp.quad(lambda v: f(a * v ** q), [0, 1])

    def inner(t):
        # int_0^t (t-tau)^-beta [g(tau)-g(t)] tau^lam dtau, split at kinks
        f = lambda tau: mp.mpf(0) if tau >= t else (t - tau) ** (-beta) * (g(tau) - g(t))
        a = min(t / 2, mp.mpf(1) / 2)
        s = pow_left(f, a)
        pts = [a] + [p for p in [1, 2, 3] if a < p < t] + [t]
        s += mp.quad(lambda tau: f(tau) * tau ** lam, pts)
        return s

    near = pow_left(inner, mp.mpf(1)) + mp.quad(lambda t: inner(t) * t ** lam, [1, 2, 3, 4])

    def kg(t):
        f = lambda tau: (t - tau) ** (-beta) * g(tau)
        return pow_left(f, mp.mpf(1) / 2) + mp.quad(lambda tau: f(tau) * tau ** lam, [mp.mpf(1) / 2, 1, 2, 3])

    far = mp.quad(lambda t: kg(t) * t ** lam, [4, 8, 30, mp.inf])
    print(f"beta={float(beta)}: c={mp.nstr(c,8)}; ell_nu(g) = {mp.nstr(near+far,12)} "
          f"(near {mp.nstr(near,12)}, far {mp.nstr(far,8)}); Theta*g(0) = {mp.nstr(Theta,12)}", flush=True)


for beta in [mp.mpf("0.5"), mp.mpf("0.8"), mp.mpf("0.3")]:
    run(beta)
