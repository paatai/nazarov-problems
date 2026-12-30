# Curated by Paata Ivanisvili
# Audit of step (b): || T^o ||_HS^2 <= R(D_l) || H_phi ||_4^4, T(v',v) = sum_{u in D_j} phi^(u-v) conj phi^(u-v'), v != v' in D_l.
import numpy as np
rng = np.random.default_rng(1)
def Rmult(D):
    from collections import Counter
    c = Counter(a-b for a in D for b in D if a != b); return max(c.values()) if c else 0
worst = 0
for trial in range(400):
    n = 200
    k = rng.integers(4, 12)
    if trial % 2: Dl = sorted(set((3**i + int(rng.integers(0, 2))) % n for i in range(k)))
    else: Dl = sorted(rng.choice(n, k, replace=False).tolist())
    Dj = sorted(rng.choice(n, rng.integers(4, 40), replace=False).tolist())
    c = np.zeros(2*n+1, complex)               # phi^ on [-n, n]
    m = rng.integers(3, 60); idx = rng.integers(0, 2*n+1, m)
    c[idx] = rng.normal(size=m) + 1j*rng.normal(size=m)
    if trial % 3 == 0: c = np.abs(c)
    P = np.array([[c[u-v+n] for v in Dl] for u in Dj])
    T = P.conj().T @ P
    off = T - np.diag(np.diag(T))
    H = np.abs(c)
    hh = np.convolve(H, H); H4 = np.sum(hh**2)
    worst = max(worst, np.sum(np.abs(off)**2)/(Rmult(Dl)*H4))
print("max of ||T^o||_HS^2/(R ||H||_4^4) over 400 random trials:", worst)
