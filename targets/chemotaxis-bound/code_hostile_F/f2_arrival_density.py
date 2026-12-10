"""Hostile audit F: the arrival density in the window of Lemma F2, by numerical Laplace inversion.

tau_1 under P_{r0} is T_{1/2} for a BESQ of dimension 2-2mu (mu = gamma/8) from y0 = r0^2/2, and
E e^{-lam T_{1/2}} = phi(y0)/phi(1/2),  phi(y) = y^{mu/2} K_mu(sqrt(2 lam y))   (paper, proof of lem:flux).
With y0 = 2 mu T (F1's start), Lemma F2's window is [T - sqrt2 T gamma^{-1/2}, T].  We compute
s f(s)/gamma^{1/2} on that window (F2 proves window averages >= 0.023 gamma^{1/2}/s minus 1/Gamma(mu+1),
for windows of length >= 2.6e4/gamma, i.e. only for gamma >~ 4e7; here we test the pointwise density for moderate
gamma) and the upper bound C_F = 0.655 of Theorem J.  Also the pre-arrival clock E A_{tau_1} = 2 log(s0)/gamma.
"""
import mpmath as mp

mp.mp.dps = 40


def density(gamma, T, s):
    mu = mp.mpf(gamma) / 8
    y0 = 2 * mu * T
    def F(lam):
        a = mp.sqrt(2 * lam * y0)
        b = mp.sqrt(lam)  # sqrt(2 lam * 1/2)
        return mp.exp(mu / 2 * mp.log(2 * y0)) * mp.besselk(mu, a) / mp.besselk(mu, b)
    return mp.invertlaplace(F, s, method='talbot')


for gamma in [100, 400, 1600]:
    T = 1
    g12 = mp.sqrt(gamma)
    lo = T - mp.sqrt(2) * T / g12
    pts = [lo + (T - lo) * k / 4 for k in range(5)]
    vals = []
    for s in pts:
        f = density(gamma, T, s)
        vals.append(float(s * f / g12))
    # global max of s f(s) on a coarse grid around T
    grid = [T * (1 + x / g12) for x in (-6, -4, -3, -2, -1.5, -1, -0.5, 0, 0.5, 1, 2, 3)]
    mx = max(float(s * density(gamma, T, s) / g12) for s in grid)
    print(f"gamma={gamma:5d} T=1: s f(s)/gamma^(1/2) on [T - sqrt2 T g^(-1/2), T] at 5 points: "
          + ", ".join(f"{v:.4f}" for v in vals) + f"  | max over grid {mx:.4f} (Thm J: <= 0.655)")
