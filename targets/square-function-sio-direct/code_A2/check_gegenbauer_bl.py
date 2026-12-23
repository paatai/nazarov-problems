# Curated by Paata Ivanisvili
# (1) gamma_l(s,d) = int_0^pi P_l(cos t) sin^{s-2}t dt >= 0 (Theorem B), against the closed form
#     sqrt(pi) Gamma(mu+1/2) (lam)_k (lam-mu)_k / (Gamma(mu+1) (mu+1)_k k! C^lam_{2k}(1)),  l=2k, lam=(d-2)/2, mu=(s-2)/2.
# (2) the multipliers b_l(tau) = tau Im k_l(tau) of the Riesz form (targets/riesz-square-function, Theorem 2(b)):
#     b_l(tau)/tau^2 for small tau grows/decays polynomially in l (exponent s-d-3 expected).
import mpmath as mp
mp.mp.dps = 30
def P(l, d, x):
    lam = mp.mpf(d - 2) / 2
    if d == 2: return mp.chebyt(l, x)
    return mp.gegenbauer(l, lam, x) / mp.gegenbauer(l, lam, 1)
def gam(l, s, d):
    return mp.quad(lambda t: P(l, d, mp.cos(t)) * mp.sin(t) ** (s - 2), [0, mp.pi / 2, mp.pi])
def closed(l, s, d):
    if l % 2: return mp.mpf(0)
    k = l // 2; lam = mp.mpf(d - 2) / 2; mu = mp.mpf(s - 2) / 2
    norm = mp.gegenbauer(l, lam, 1) if d > 2 else mp.mpf(1)
    if d == 2:  # Chebyshev limit: C^lam_n / C^lam_n(1) -> T_n ; use lam -> 0 limit of the formula
        lam = mp.mpf('1e-12'); norm = mp.gegenbauer(l, lam, 1)
    return mp.sqrt(mp.pi) * mp.gamma(mu + mp.mpf(1) / 2) * mp.rf(lam, k) * mp.rf(lam - mu, k) / (
        mp.gamma(mu + 1) * mp.rf(mu + 1, k) * mp.factorial(k) * norm)
print("gamma_l: numerical vs closed form")
for s, d in ((1.3, 2), (1.5, 3), (2.5, 3), (2, 4), (3.7, 6)):
    row = []
    for l in (0, 1, 2, 3, 4, 6, 10):
        g = gam(l, s, d); c = closed(l, s, d)
        row.append(f"{l}:{mp.nstr(g, 6)}({mp.nstr(abs(g - c), 2)})")
    print(f"  s={s}, d={d}: " + "  ".join(row))
def kl(l, tau, s, d):
    i = mp.mpc(0, 1)
    return (mp.gamma((l + s + i * tau) / 2) * mp.gamma((l - 1 - i * tau) / 2) /
            (mp.gamma((l + d - s - i * tau) / 2) * mp.gamma((l + d + 1 + i * tau) / 2)))
print("b_l(tau)/tau^2 at tau = 1e-3 (up to the factor c(s,d)), and the ratio to l^(s-d-3):")
for s, d in ((1.5, 3), (2, 3), (2.5, 4), (3, 7), (1.2, 2)):
    out = []
    for l in (0, 2, 3, 5, 10, 20, 40, 80, 160):
        tau = mp.mpf('1e-3')
        b = tau * mp.im(kl(l, tau, s, d)) / tau**2
        out.append(f"{l}:{mp.nstr(b * mp.mpf(max(l,1)) ** (d + 3 - s), 4)}")
    print(f"  s={s}, d={d}: " + "  ".join(out))
