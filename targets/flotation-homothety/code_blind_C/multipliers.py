"""Multiplier constants for Proposition C' (blind reconstruction C).

m_k(lam) = cos b + (-1)^(k/2) sin(k b)/(k sin b),  sin b = lam  (paper, Lemma lem:multipliers(a)).
Claims (proved analytically in blind_reconstruction_C.md, Lemma M; the numbers below are the interval evaluations):
  (M1) m_k >= mu * lam^2 for every even |k| >= 4 and 0 < lam <= lam_max, with
       mu = min{ 32/6 - (1280/120) b_max^2 ,  m_*(b_max)/lam_max^2 },  m_*(b) = cos b - b/(pi sin b).
  (M2) 2 lam |sin(k b)| <= kappa_D * m_k for every even |k| >= 4, with
       kappa_D = max{ 9/4 , 2 lam_max/m_*(b_max) , 2 tan b_max }.
       The value 9/4 comes from D(x) = (27/4)(sinc(x/3) - sinc(x)) - x sin x >= x^4 (|c2| - |c3| x^2) > 0 on (0, pi].
Part 2 (numerical, evidence only): the true inf of m_k/lam^2 and sup of 2 lam |sin kb|/m_k on a grid.
"""
import numpy as np
from mpmath import iv, mpf
from ia import I, asin_bracket, hi, lo

print("=== Rigorous constants (interval arithmetic, prec 100 bits) ===")
# exact series coefficients for D(x)
c2 = I(1) / 9                      # |c_2| = 1/6 - (27/4)(80/81)/120 = 1/9
c3 = I(1) / 120 - (I(27) / 4) * (I(728) / 729) / 5040
pi = iv.pi
# decreasing-terms condition: |c_{n+1}| x^2 <= |c_n| for n>=2, x<=pi  (bracket in [1-27/80, 1])
ratio_bound = pi**2 / ((1 - I(27) / 80) * 20)
print("D-series: |c2| =", c2, " |c3| =", c3)
print("  term ratio bound pi^2/(0.6625*20) =", hi(ratio_bound), "< 1 :", ratio_bound.b < 1)
print("  |c2| - |c3| pi^2 =", lo(c2 - c3 * pi**2), "> 0 :", (c2 - c3 * pi**2).a > 0)

for lam_max in ["0.4", "0.5"]:
    L = I(lam_max)
    B = asin_bracket(lam_max)
    bmax = iv.mpf(B.b)                      # upper bound for arcsin(lam_max)
    mstar = iv.cos(B) - B / (pi * iv.sin(B))  # m_*(b_max), enclosure (m_* decreasing in b)
    mstar_lo = iv.mpf(mstar.a)
    mu1 = I(32) / 6 - (I(1280) / 120) * bmax**2
    mu2 = mstar_lo / L**2
    mu = min(mu1.a, mu2.a)
    # k = 0 mod 4 with k b <= pi:  m_k >= cos b >= cos b_max  must be >= mu lam^2 (check at lam_max; cos b_max / lam^2 grows as lam decreases)
    ok0 = (iv.cos(bmax) / L**2).a >= mu
    k2 = 2 * L / mstar_lo
    k3 = 2 * iv.tan(bmax) if hasattr(iv, "tan") else 2 * iv.sin(bmax) / iv.cos(bmax)
    kappa = max(mpf(9) / 4, k2.b, k3.b)
    # 6 b_max <= pi needed for m_k >= m_6 when k = 2 mod 4, k b <= pi
    ok6 = (6 * bmax).b <= pi.a
    print(f"lam_max = {lam_max}: b_max in [{lo(B):.12f}, {hi(B):.12f}]")
    print(f"   mu1 = 32/6 - (1280/120) b_max^2 >= {lo(mu1):.6f};  m_*(b_max)/lam_max^2 >= {lo(mu2):.6f};  mu = {float(mu):.6f}")
    print(f"   cos(b_max)/lam_max^2 >= {lo(iv.cos(bmax)/L**2):.4f} >= mu: {ok0};   6 b_max <= pi: {ok6}")
    print(f"   kappa_D = max(9/4, 2lam/m_* <= {hi(k2):.6f}, 2 tan b_max <= {hi(k3):.6f}) = {float(kappa):.6f}")

print()
print("=== Numerical evidence (double precision grid; not used in proofs) ===")
for lam_max in [0.4, 0.5]:
    bs = np.linspace(1e-4, np.arcsin(lam_max), 4000)
    ks = np.arange(4, 20001, 2)
    infm, supR = np.inf, 0.0
    for b in bs:
        m = np.cos(b) + (-1.0) ** (ks // 2) * np.sin(ks * b) / (ks * np.sin(b))
        infm = min(infm, np.min(m) / np.sin(b) ** 2)
        supR = max(supR, np.max(2 * np.sin(b) * np.abs(np.sin(ks * b)) / m))
    print(f"lam <= {lam_max}: inf_k m_k/lam^2 ~ {infm:.4f};  sup_k 2 lam |sin kb|/m_k ~ {supR:.4f}")
x = np.linspace(1e-3, np.pi, 100000)
sinc = lambda y: np.sin(y) / y
g = x * np.sin(x) / (sinc(x / 3) - sinc(x))
print("sup_{(0,pi]} x sin x/(sinc(x/3)-sinc(x)) ~", g.max(), " (27/4 = 6.75)")
