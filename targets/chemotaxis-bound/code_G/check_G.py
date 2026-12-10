# Sanity checks (evidence only) for constructor_G.md, Lemmas B1 and B2.
import numpy as np
from scipy import special, integrate

# Lemma B1: P(G_mu >= A) >= 0.13 exp(-A) for mu >= 1, A > 0  (G_mu ~ Gamma(mu,1)).
worst = np.inf
for mu in np.concatenate([np.linspace(1, 10, 91), np.geomspace(10, 1e5, 60)]):
    for A in np.concatenate([np.linspace(1e-3, 3 * mu, 300), np.geomspace(3 * mu, 50 * mu + 50, 100)]):
        tail = special.gammaincc(mu, A)          # regularized upper incomplete gamma = P(G >= A)
        if tail > 0:
            worst = min(worst, tail / np.exp(-A))
print("B1: min over grid of P(G_mu>=A)/exp(-A) =", worst, "(claim >= 0.13)")
print("B1: P(G_mu>=mu) at mu=1,2,10,1e4:", [special.gammaincc(m, m) for m in (1, 2, 10, 1e4)])

# Lemma B2: q = pi(B_{r1}) for the flat-top potential H; claim 1-q <= 2 sqrt(8 pi/(3 gamma)) + 16 (2/e)^{gamma/8}/(gamma-8).
r1 = 2 ** -0.5
for gamma in (100, 400, 1000, 1e4):
    H0 = gamma / 8 * (1 - np.log(2))
    f_ann = lambda r: r * np.exp(gamma / 4 * (np.log(r) + 1 - r * r) - H0)
    ann = 2 * np.pi * integrate.quad(f_ann, r1, 1, limit=200)[0]
    out = 2 * np.pi * np.exp(-H0) / (gamma / 4 - 2)
    flat = np.pi * r1 ** 2
    q = flat / (flat + ann + out)
    bound = 2 * np.sqrt(8 * np.pi / (3 * gamma)) + 16 * (2 / np.e) ** (gamma / 8) / (gamma - 8)
    print(f"B2: gamma={gamma:g}: 1-q={1-q:.4f}, bound={bound:.4f}, bracket 1.345q-1={1.345*q-1:.4f}")
