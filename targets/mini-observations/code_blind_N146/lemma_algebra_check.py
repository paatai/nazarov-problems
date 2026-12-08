"""Check (evidence only) of the parameter algebra in the sharp spreading lemma:
k <= e^-2, Lam = log(1/k), R = Lam^-2, M = 2 sqrt(R), kappa1 = 4^-c e^(-2/delta0) / 2,
l = kappa1 k^c Lam^(-2(1-c)).  Claim: l <= R/2 and, for every delta >= delta0,
M - (M + delta) * theta <= -c delta,  theta = log((R-l)/l) / log(4 (R-l)/k)."""
import numpy as np

rng = np.random.default_rng(7)
worst = -np.inf
bad = 0
for _ in range(200000):
    c = rng.uniform(0.001, 0.999)
    d0 = 10 ** rng.uniform(-3, 2)
    logk = -rng.uniform(2, 700)
    Lam = -logk
    R = Lam ** -2
    M = 2 * np.sqrt(R)
    kap1 = 4 ** -c * np.exp(-2 / d0) / 2
    logl = np.log(kap1) + c * logk - 2 * (1 - c) * np.log(Lam)
    l = np.exp(logl)
    if not l <= R / 2:
        bad += 1
    theta = np.log((R - l)) - logl
    theta /= (np.log(4 * (R - l)) - logk)
    for delta in [d0, 3 * d0, 100 * d0]:
        worst = max(worst, (M - (M + delta) * theta) / delta + c)
print("violations of l <= R/2:", bad)
print("max over samples of [ (M-(M+delta)theta)/delta + c ]  (must be <= 0):", worst)
