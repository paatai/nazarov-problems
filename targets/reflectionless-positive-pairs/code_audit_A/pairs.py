# Curated by Paata Ivanisvili
# New pairs in Theorem 2: (n,d) not good, (n-1,d-1) good, by the criterion psi(n/2)+psi((d-n)/2) <= psi(3/2)+psi((d+1)/2).
from mpmath import psi, mp
mp.dps = 30
def good(n, d): return 2 <= n < d and psi(0, mp.mpf(n)/2) + psi(0, mp.mpf(d - n)/2) <= psi(0, mp.mpf(3)/2) + psi(0, mp.mpf(d + 1)/2)
new = [(n, d) for d in range(4, 121) for n in range(3, d) if not good(n, d) and good(n - 1, d - 1)]
print("n = 4:", [d for n, d in new if n == 4][:3], "...", [d for n, d in new if n == 4][-1], " all d from 16 on:", [d for n, d in new if n == 4] == list(range(16, 121)))
print("other new pairs (d <= 120):", [p for p in new if p[0] != 4])
gap = min(abs(psi(0, mp.mpf(n)/2) + psi(0, mp.mpf(d - n)/2) - psi(0, mp.mpf(3)/2) - psi(0, mp.mpf(d + 1)/2)) for d in range(3, 121) for n in range(2, d))
print("smallest distance from equality over integer pairs, d <= 120:", mp.nstr(gap, 6))
