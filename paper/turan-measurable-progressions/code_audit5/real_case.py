# Curated by Paata Ivanisvili
# Test of the sentence after Theorem 12.4: real polynomials A, B with deg A = N1-1, deg B = N2-1 (N1+N2 = n, N1-N2 = 0 or 1), 0 < sigma < 1:
# A(u)+u^sigma B(u) has at most n-1 zeros in the plane without (-oo,0]. sigma = a/b, u = v^b: zeros v of a polynomial with |arg v| < pi/b.
import numpy as np, mpmath as mp
mp.mp.dps = 40; rng = np.random.default_rng(5); best = {}; bad = 0; cnt = 0
for t in range(4000):
    n = int(rng.integers(2, 10)); N1 = (n+1)//2; N2 = n//2; b = int(rng.integers(2, 8)); a = int(rng.integers(1, b))
    A = rng.normal(size=N1)*np.exp(rng.normal(0, 2, N1)); B = rng.normal(size=N2)*np.exp(rng.normal(0, 2, N2))
    if rng.random() < .5: A = np.abs(A)*(-1)**np.arange(N1); B = -np.abs(B)*(-1)**np.arange(N2)*rng.choice([-1, 1])
    c = np.zeros(b*max(N1, N2+1)+1)
    for j in range(N1): c[b*j] += A[j]
    for j in range(N2): c[b*j+a] += B[j]
    c = np.trim_zeros(c, 'b'); z = np.roots(c[::-1]); k = int(np.sum((np.abs(np.angle(z)) < np.pi/b-1e-7) & (np.abs(z) > 1e-12))); cnt += 1
    best[n] = max(best.get(n, 0), k); bad += k > n-1
print(cnt, 'functions; more than n-1 zeros:', bad, '; largest number of zeros for n = 2..9:', [best[k] for k in sorted(best)])
