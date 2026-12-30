# Curated by Paata Ivanisvili
"""Lemma 6 (i), (ii) and (5.1) for random sums with S <= 4m (40 digits, no proof): smallest slack divided by m*sqrt(R)."""
import mpmath as mp, numpy as np
mp.mp.dps = 40; rng = np.random.default_rng(5); lo = {}
for _ in range(160):
    m = int(rng.integers(1, 7)); S = 4*m*rng.choice([1, .3, .02]); l = np.sort(np.r_[-S/2, S/2, rng.uniform(-S/2, S/2, m-1)]); l = [mp.mpf(float(v)) for v in l]; z = [mp.mpc(float(a), float(b)) for a, b in zip(rng.normal(size=m)*rng.choice([1e-4, 1e-2, .3]), rng.normal(size=m)*rng.choice([0, 1e-3, .2]))]
    A = mp.matrix(m, m); B = mp.matrix(m, 1)
    for i in range(m):
        for j in range(m): A[i, j] = mp.expj(l[j]*z[i])
        B[i] = -mp.expj(l[m]*z[i])
    c = list(mp.lu_solve(A, B))+[mp.mpf(1)]; p = lambda w: abs(sum(a*mp.expj(b*w) for a, b in zip(c, l))); M = lambda R: max(p(R*mp.expj(2*mp.pi*k/48)) for k in range(48))
    R = mp.mpf(10)**(-float(rng.uniform(3.31, 5))); R2 = R*(mp.mpf(1)/2000/R)**float(rng.random()); M1 = M(R); u = m*mp.sqrt(R); u2 = m*mp.sqrt(R2)
    lo["(i)"] = min(lo.get("(i)", 9e9), float((m*mp.log(R2/R)+9*u2-mp.log(M(R2)/M1))/u2)); T = max(p(mp.mpf(k)/60) for k in range(-60, 61)); lo["(ii)"] = min(lo.get("(ii)", 9e9), float((-m*mp.log(R)+9*u-mp.log(T/M1))/u))
print("Lemma 6: smallest slack/(m sqrt R), 160 sums:", {k: round(v, 3) for k, v in lo.items()})
