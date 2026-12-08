"""Log-space re-check (evidence only) of the parameter algebra in Lemma 1.2, also for tiny delta0 where
kappa1 = 4^-c e^(-2/delta0)/2 underflows in double precision (the blind's check was vacuous there).
Claim: with k <= e^-2, Lam = log(1/k), R = Lam^-2, M = 2/Lam, l = kappa1 k^c Lam^(-2(1-c)):
  l <= R/2  and  M - (M+delta) theta <= -c delta for all delta >= delta0,  theta = log((R-l)/l) / log(4(R-l)/k)."""
import mpmath as mp
import random

mp.mp.dps = 40
random.seed(11)
worst = -mp.inf
bad = 0
N = 40000
for _ in range(N):
    c = mp.mpf(random.uniform(0.0005, 0.9995))
    d0 = mp.mpf(10) ** random.uniform(-4, 3)
    Lam = mp.mpf(2) + mp.mpf(10) ** random.uniform(-6, 5)
    logk = -Lam
    R = Lam ** -2
    M = 2 / Lam
    logkap1 = -c * mp.log(4) - 2 / d0 - mp.log(2)
    logl = logkap1 + c * logk - 2 * (1 - c) * mp.log(Lam)
    l = mp.e ** logl
    if not l <= R / 2:
        bad += 1
    theta = (mp.log(R - l) - logl) / (mp.log(4 * (R - l)) - logk)
    for f in [1, 1.0001, 3, 100, 10 ** 6]:
        delta = d0 * f
        worst = max(worst, (M - (M + delta) * theta) / delta + c)
print(f"{N} samples, c in (0,1), delta0 in [1e-4, 1e3], Lam in [2, 1e5]")
print("violations of l <= R/2:", bad)
print("max of [(M-(M+delta)theta)/delta + c] (must be <= 0):", mp.nstr(worst, 8))
