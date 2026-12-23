# Curated by Paata Ivanisvili
"""Third reading of part A2 (recorder): random tests of item (13) of the sheet N134 as printed, and of two remarks in AUDIT.md.  Floating point, evidence only.
(a) |Q(a)|^2<=n|Q|_a^2, |Q|_a<=|T_n(b-a)||Q|_b<=L_{n-1}(a-b)|Q|_b;  remark R1: |Q(a)|^2 <= sum_{l<n} L_l(a-b)^2 |Q|_b^2, equality for {0..n-1}.
(b) cost_mu(K)=cost_{mu'}(K'), mu = mass M spread equally over zeta^N=w, mu'=M at w, K'={k/N: k in K, N|k}.
(c) cost <= (1+2/eps)^n exp((1+eps)P-M) for all eps>0 (no factor (n+1)^{1/2}), P by dynamic programming.
(d) cost^2 = 1+max |(T_M(zg))(0)|^2/|T_M g|^2;  remark R2: |g| <= n^{1/2} max_j cost(K_j) |T_M g| and cost(K) <= max |g|/|T_M g| over g with frequencies in {0} u K."""
import numpy as np, mpmath as mp
rng = np.random.default_rng(20); mp.mp.dps = 40


def ser(c, N):                                         # coefficients of exp(sum_{q>=1} c_q z^q)
    d = np.zeros(N+1, complex); d[0] = 1; q = np.arange(1, N+1); qc = q*c[1:N+1]
    for j in range(1, N+1): d[j] = np.dot(qc[:j], d[j-1::-1][:j])/j
    return d


def Tm(d, N): return np.array([[np.conj(d[k-i]) if k >= i else 0 for k in range(N+1)] for i in range(N+1)])
def cost(d, K):
    if not K: return 1.
    R = np.linalg.qr(Tm(d, max(K))[:, [0]+list(K)], mode='r'); return np.linalg.norm(np.linalg.inv(R)[0])


# (a)
w1 = w2 = w3 = 0; eq = 0
for _ in range(80):
    n = int(rng.integers(1, 6)); full = rng.random() < .2; K = list(range(n)) if full else sorted(rng.choice(16, n, replace=False).tolist()); a = mp.mpf(rng.uniform(0, 4)); b = a+mp.mpf(rng.uniform(.05, 5))
    lag1 = lambda x: [mp.mpf(1)]+[mp.laguerre(j, -1, x) for j in range(1, 17)]
    def gram(x): d = lag1(x); return mp.matrix([[mp.fsum(d[m-q]*d[l-q] for q in range(min(m, l)+1)) for l in K] for m in K])
    v = mp.matrix([mp.laguerre(k, 0, a) for k in K]); Ga, Gb = gram(a), gram(b); e = lag1(-(b-a)); r1 = (v.T*(Ga**-1)*v)[0]/n; r2 = (v.T*(Gb**-1)*v)[0]/mp.fsum(mp.laguerre(l, 0, a-b)**2 for l in range(n))
    Li = mp.cholesky(Gb)**-1; q = mp.sqrt(max(mp.eigsy(Li*Ga*Li.T, eigvals_only=True))); T = mp.matrix(n, n)
    for i in range(n):
        for m in range(i+1): T[i, m] = e[i-m]
    nT = mp.sqrt(max(mp.eigsy(T.T*T, eigvals_only=True))); assert nT <= mp.laguerre(n-1, 0, a-b)*(1+mp.mpf(10)**-30)
    if full: eq += 1; assert max(abs(r1-1), abs(r2-1), abs(q/nT-1)) < mp.mpf(10)**-20
    else: w1, w2, w3 = max(w1, r1), max(w2, r2), max(w3, q/nT)
print("(a) 80 random (K,a,b): full blocks (%d) give equality in all three; otherwise the quotients are at most %.4f (value), %.4f (R1), %.4f (norms)" % (eq, w1, w2, w3))
# (b)
er = 0
for _ in range(300):
    N = int(rng.integers(1, 6)); M = rng.uniform(.05, 4); w = np.exp(2j*np.pi*rng.uniform()); K = sorted((rng.choice(24, int(rng.integers(1, 6)), replace=False)+1).tolist()); c = np.zeros(25, complex); c1 = np.zeros(25, complex)
    for p in range(1, 25):
        c1[p] = -2*M*np.conj(w)**p
        if N*p < 25: c[N*p] = -2*M*np.conj(w)**p
    er = max(er, abs(cost(ser(c, 24), K)/cost(ser(c1, 24), [k//N for k in K if k % N == 0])-1))
print("(b) 300 random (N,w,M,K): relative difference of the two costs at most %.0e" % er)
# (c), (d)
ng = 2048; th = 2*np.pi*np.arange(ng)/ng; ez = np.exp(1j*th); best = -9; e1 = 0; rr = 0; back = 0; pmax = 0
for it in range(64):
    n = int(rng.integers(1, 5)); K = sorted((rng.choice(16, n, replace=False)+1).tolist()); N = K[-1]; M = rng.uniform(.3, 6)
    if it >= 40:                                       # two equal atoms, one missing index: here P>M
        k = int(rng.integers(5, 13)); K = [j for j in range(1, k+1) if j != k-int(rng.integers(1, k-1))]; n = len(K); N = k; M = rng.uniform(4, 11); pts = np.array([1, np.exp(2j*np.pi*rng.uniform(.05, .5))]); wt = np.array([.5, .5])
    elif it % 2: x = rng.uniform(0, 1, int(rng.integers(2, 6))); wt = rng.dirichlet(np.ones(len(x))); pts = np.exp(2j*np.pi*x)
    else:
        ch = np.zeros(ng); beta = rng.uniform(.1, .5)
        while ch.mean() < beta: i0 = int(rng.integers(ng)); ch[np.arange(i0, i0+int(rng.integers(20, 300))) % ng] = 1
        pts, wt = ez, ch/ch.sum()
    mu = np.array([np.dot(wt, pts**(-q)) for q in range(N+1)]); ts = np.linspace(0, M, 501); V = pts[:, None]**np.arange(N+1); G = []
    for t in ts:
        Q = np.linalg.qr(Tm(ser(-2*t*mu, N), N)[:, [0]+K])[0]; G.append(np.einsum('p,pi->i', wt, np.abs(V@Q)**2))
    G = np.array(G); h = ts[1]; val = np.zeros(n+1)
    for r in range(len(ts)-2, -1, -1):
        val = val+(G[r]+G[r+1])/2*h
        for i in range(n-1, -1, -1): val[i] = max(val[i], val[i+1])
    P = val[0]; pmax = max(pmax, P-M); d = ser(-2*M*mu, N); T = Tm(d, N); c = cost(d, K); eps = np.logspace(-3, 3, 400); best = max(best, np.log(c)-(n*np.log(1+2/eps)+(1+eps)*P-M).min())
    if it >= 40: continue                              # (d) only where double precision is safe
    B = T[:, [k-1 for k in K]]; y = np.array([d[k] for k in K]); e1 = max(e1, abs(1+(y.conj()@np.linalg.inv(B.conj().T@B)@y).real-c*c)/c**2)          # (T_M(zg))(0) = sum g_k conj(d_k)
    F = [0]+K; A = T[:, F]; sm = 1/np.linalg.svd(A, compute_uv=False)[-1]; cj = max(cost(d, [k-F[j] for k in F[j+1:]]) for j in range(len(F))); rr = max(rr, sm/(np.sqrt(len(F))*cj)); back = max(back, c/sm)
print("(c) 64 measures (atoms, arcs; 24 times two equal atoms and one missing index): max of log cost - min_eps(bound) = %.3f (<=0); largest P-M %.3f" % (best, pmax))
print("(d) identity for cost^2: relative error %.0e; R2: |g|/(n^{1/2} max cost |T_M g|) at most %.3f, cost(K)/max(|g|/|T_M g|) at most %.3f" % (e1, rr, back))
