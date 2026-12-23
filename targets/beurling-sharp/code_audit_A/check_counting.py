# Curated by Paata Ivanisvili
# Hostile audit A: Lemma 4.1 on random and special sequences (jumps, lambda_n > n, bounded, infinite values), the constants of Section 5, and
# Theorem 2 tested against cos^{2 n0}(x/2) for the sequences beta n, n/log n, K sqrt n, infinity.
import numpy as np, math
rng = np.random.default_rng(149)
INF = float('inf')
def data(lam, n0, Lam):
    """lam: array of lambda_n for n0 <= n < n0+len, constant continuation (tail summed exactly)"""
    n = np.arange(n0, n0+len(lam), dtype=float)
    S = np.sum(np.minimum(np.minimum(lam, Lam), n)/n**2)
    M = n0+len(lam)
    last = min(lam[-1], Lam)
    # tail n >= M with constant value `last` (truncated by n)
    if last > M:
        if last == INF: return INF, None
        S += math.log(last/M)+1.0        # upper estimate up to O(1/M)
    else: S += last/(M-0.5)
    def N(s):
        i = np.searchsorted(lam, s, side='left')
        return n0+int(i) if i < len(lam) else INF
    H = 0.0; k = 0
    while 5*16**(k+1) <= Lam and k < 200:
        Nk = N(5*16**(k+1))
        if Nk < INF: H += min(1.0, 5*16**k/(4*Nk))
        elif Lam == INF: break
        k += 1
    return S, H
worst = 0
for t in range(3000):
    n0 = int(rng.integers(1, 200)); L = int(rng.integers(200, 20000))
    n = np.arange(n0, n0+L, dtype=float)
    kind = t % 5
    if kind == 0: lam = 5+np.cumsum(rng.exponential(1, L)*(rng.random(L) < 10**rng.uniform(-3, 0)))*10**rng.uniform(-3, 2)
    elif kind == 1: lam = np.maximum(5, rng.uniform(0.01, 3)*n**rng.uniform(0.1, 1.6))
    elif kind == 2: lam = np.full(L, 5+rng.exponential(1000))
    elif kind == 3:
        lam = np.maximum(5, 0.1*n**0.8); j = int(rng.integers(1, L)); lam[j:] = INF
    else:
        lam = np.maximum.accumulate(np.maximum(5, np.where(rng.random(L) < 0.002, 10**rng.uniform(0, 6, L), 5)))
    Lam = 5*10**rng.uniform(0, 6)
    S, H = data(lam, n0, Lam)
    worst = max(worst, S/(42+2048*H))
print("Lemma 4.1: largest S/(42+2048 sum h_k) over 3000 sequences: %.4f (must be <= 1)" % worst)
p = 1.0
for i in range(60): p *= (1-1/(80*16.0**(i+1)))/((1+2.0**-i)*(1+2/(80*16.0**i)))
print("c_2 (t_0 = 80): %.4f; q_0 >= %.3f" % (p, 79/14))
for A in (2, 3, 4, 10):
    A1 = A**4; L = math.log(4*A1); c1 = 1/(8*math.e*A1**2)
    assert c1 < 1/32 and abs(2*A1*c1-math.exp(-L-1)) < 1e-15 and L+1-L/4 >= 1
print("constants of Section 5: ok")
# Theorem 2 against the function cos^{2n0}(x/2), admissible for every sequence with the given n0: |E_L| = 4 arcsin(e^{-L/2n0})
def Sfun(lamf, n0, Lam, nmax=2_000_000):
    n = np.arange(n0, nmax, dtype=float); l = np.minimum(np.minimum(lamf(n), Lam), n)
    return float(np.sum(l/n**2)+min(Lam, lamf(np.array([float(nmax)]))[0])/nmax)
c = p/16
for name, lamf, n0 in [("beta n, beta=.5", lambda x: .5*x, 10), ("n/log n", lambda x: x/np.log(x), 40),
                       ("30 sqrt n", lambda x: 30*np.sqrt(x), 5), ("infinity (polynomials)", lambda x: np.full_like(x, 1e300), 10)]:
    row = []
    for Lam in (1e2, 1e3, 1e4, 1e5): row.append("S(%g)=%.2f" % (Lam, Sfun(lamf, n0, Lam)))
    # necessary for Theorem 2 with this f: c L/L0 <= log 1/|E_L| = L/(2n0) - log 4, i.e. L0 >= 2 c n0 (1+o(1)) - no contradiction as soon as S(L0) >= C
    print("%-24s n0=%d:" % (name, n0), ", ".join(row), "; Theorem 2 needs L0 >= about %.2f for cos^{2n0}" % (2*c*n0))
