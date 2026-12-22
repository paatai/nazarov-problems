# Curated by Paata Ivanisvili
# Hostile audit A, N080.  Tests for the auditor's strengthening (section "Strengthening" of the report):
#   (A) the averaged comparison  W_t(d) = log^+( min(1,tau d) / (2|sin pi t d|) ),  mean over t in (tau/2,tau) <= 4 c_1;
#   (B) for sets Z of N = 2n+2 integers: for at least half of t in (tau/2,tau) at least n+1 points of Z are good,
#       and then 1 <= 4^n e^{8C_0(N-1)} (n+1) sum_{z in Z} |q(e(tz))|^2 / Theta_{Z\z}(z)^2 for every q of degree <= n
#       with coefficient norm 1 (tested with the worst q, the bottom eigenvector);
#   (C) the exact averaging identities and the size of min_Y F(Y)/eps^2 for adversarial weights w (small supports);
#   (D) the local approximation with the factor M^r/(r-1)!.
import numpy as np, math, itertools
import mpmath as mp
rng = np.random.default_rng(11)

c1 = float(mp.quad(lambda u: -mp.log(2*mp.sin(mp.pi*u)), [0, mp.mpf(1)/6]))*2      # 2 sin(pi u) < 1 iff u < 1/6
C0 = 4*c1
print(f'c_1 = {c1:.6f}, C_0 = 4 c_1 = {C0:.6f}')

def W(t, d, tau):
    s = np.abs(2*np.sin(np.pi*t*d))
    with np.errstate(divide='ignore'):
        return np.maximum(0.0, np.log(np.minimum(1.0, tau*d))-np.log(s))

# (A)
worst = 0
for taud in np.concatenate([np.linspace(0.01, 6, 600), np.linspace(6, 400, 400)]):
    u = (np.arange(200000)+0.5)/200000
    t = 0.5+0.5*u                    # tau = 1, d = taud (real)
    worst = max(worst, W(t, taud, 1.0).mean())
print(f'(A) largest mean of W over t in (tau/2,tau): {worst:.4f} <= C_0 = {C0:.4f}')

# (B)
minfrac = 1; worstB = -np.inf; ntest = 0
for trial in range(400):
    n = int(rng.integers(1, 7)); N = 2*n+2
    R = int(rng.choice([N, 2*N, 50, 1000, 10**6]))
    kind = rng.integers(3)
    if kind == 0:
        Z = rng.choice(np.arange(max(R, N)), N, replace=False)
    elif kind == 1:                   # arithmetic progression with a random step
        Z = np.arange(N)*int(rng.integers(1, 1000))
    else:                             # clusters
        cen = rng.integers(0, max(R, 100), size=max(1, N//3))*1000
        Z = np.unique(np.concatenate([cen+j for j in range(4)]))[:N]
        if len(Z) < N:
            continue
    Z = np.sort(Z).astype(float)
    span = Z[-1]-Z[0]
    tau = float(rng.choice([1/span, 5/span, 50/span, 0.5, 0.05, 0.003]))
    tau = min(tau, 0.9)
    D = np.abs(Z[:, None]-Z[None, :])
    th = np.minimum(1.0, tau*D); np.fill_diagonal(th, 1.0)
    logTh = np.log(th).sum(axis=1)                      # log Theta_{Z\z}(z)
    ts = tau*(0.5+0.5*(np.arange(400)+rng.random(400))/400)
    good = 0
    for t in ts:
        Wm = W(t, D+np.eye(N), tau); np.fill_diagonal(Wm, 0.0)
        nb = np.count_nonzero(Wm.sum(axis=1) > 4*C0*(N-1))
        if nb <= N/2:
            good += 1
            # worst q: minimise sum_z |q(e(tz))|^2/Theta^2 over unit coefficient vectors
            V = np.exp(2j*np.pi*np.outer((t*Z) % 1.0, np.arange(n+1)))*np.exp(-logTh)[:, None]
            s2 = np.linalg.svd(V, compute_uv=False)[-1]**2
            # claim: 1 <= K s2, K = 4^n (n+1) e^{8 C_0 (N-1)}
            logK = n*math.log(4)+math.log(n+1)+8*C0*(N-1)
            worstB = max(worstB, -(math.log(max(s2, 1e-300)))-logK)
            ntest += 1
    minfrac = min(minfrac, good/len(ts))
print(f'(B) smallest fraction of good t: {minfrac:.3f} (needed 0.5); {ntest} tests, max of log(1/s2)-log K = {worstB:.2f} (must be <= 0)')

# (C) exact identities and actual loss
def logsafe(x): return math.log(x) if x > 0 else -math.inf
def analyse(m, w, tau, n, ngrid=600):
    N = 2*n+2; K = len(m)
    D = np.abs(m[:, None]-m[None, :]).astype(float)
    th2 = np.minimum(1.0, tau*D)**2
    ts = tau*(np.arange(1, ngrid+1)/(ngrid+1.0))
    eps2 = 0.0
    for t in ts:
        V = np.sqrt(w)[:, None]*np.exp(2j*np.pi*np.outer(t*m, np.arange(n+1)))
        eps2 = max(eps2, np.linalg.svd(V, compute_uv=False)[-1]**2 if K >= n+1 else 0.0)
    def Dt(r):
        tot = 0.0
        for Y in itertools.combinations(range(K), r):
            Y = list(Y); p = np.prod(w[Y]); s = th2[np.ix_(Y, Y)][np.triu_indices(r, 1)].prod()
            tot += p*s
        return tot
    DN, DN1 = Dt(N), Dt(N-1)
    best = math.inf; avg = 0.0
    for Y in itertools.combinations(range(K), N-1):
        Y = list(Y)
        F = float((w*th2[:, Y].prod(axis=1)).sum())
        wt = np.prod(w[Y])*th2[np.ix_(Y, Y)][np.triu_indices(N-1, 1)].prod()
        avg += wt*F; best = min(best, F)
    ident = abs(avg-N*DN)/max(avg, 1e-300)
    return eps2, best, N*DN/DN1, ident

for n in (1, 2, 3):
    worst = -math.inf; mxid = 0; viol = 0
    for trial in range({1: 400, 2: 150, 3: 25}[n]):
        K = 2*n+2+int(rng.integers(0, 4 if n < 3 else 2))
        span = int(rng.choice([K, 3*K, 200, 5000]))
        m = np.sort(rng.choice(np.arange(max(span, K)), K, replace=False)).astype(float)
        w = 10.0**(-rng.uniform(0, 6)*rng.random(K))
        tau = min(0.9, float(rng.choice([0.2, 1, 3, 10, 40]))/max(1.0, m[-1]-m[0]))
        eps2, best, ratio, ident = analyse(m, w, tau, n)
        mxid = max(mxid, ident)
        if best > ratio*(1+1e-9): viol += 1
        logK = n*math.log(4)+math.log(n+1)+8*C0*(2*n+1)
        if math.log(ratio) > math.log(4*(2*n+2))+logK+math.log(eps2): viol += 1
        worst = max(worst, logsafe(best)-math.log(eps2))
    print(f'(C) n={n}: violations {viol}, identity error {mxid:.1e}, max log(min_Y F/eps^2) = {worst:.2f}  (proved bound {math.log(4*(2*n+2))+logK:.1f})')

# (D) local approximation: g_k with spectrum near lambda's, p = exponential polynomial matching r derivatives at a
mp.mp.dps = 60
viol = 0; tight = 0
for trial in range(60):
    r = int(rng.integers(1, 6)); tau = mp.mpf(1)/int(rng.integers(20, 200))
    lam = [mp.mpf(int(x)) for x in rng.choice(np.arange(-int(1/tau), int(1/tau)+1), r, replace=False)]
    ms = [mp.mpf(int(x)) for x in rng.choice(np.arange(-int(1/tau), int(1/tau)+1), 6, replace=False)]
    co = [mp.mpc(rng.normal(), rng.normal()) for _ in ms]
    M = mp.mpf(rng.uniform(1.1, 12)); a = mp.mpf(rng.random()); J = M*tau
    # Vandermonde system for c_j e(lambda_j a)
    A = mp.matrix(r, r); b = mp.matrix(r, 1)
    for i in range(r):
        for j in range(r):
            A[i, j] = (lam[j]*tau)**i
        b[i] = mp.fsum(co[q]*mp.expjpi(2*ms[q]*a)*(ms[q]*tau)**i for q in range(6))
    c = mp.lu_solve(A, b)
    hco = [co[q]*(2j*mp.pi)**r*mp.fprod(ms[q]-l for l in lam) for q in range(6)]
    h = lambda x: abs(mp.fsum(hco[q]*mp.expjpi(2*ms[q]*x) for q in range(6)))
    G = 200
    avg = mp.fsum(h(a+J*(i+mp.mpf(1)/2)/G) for i in range(G))/G
    sup = max(abs(mp.fsum(co[q]*mp.expjpi(2*ms[q]*(a+J*i/50)) for q in range(6))-mp.fsum(c[j]*mp.expjpi(2*lam[j]*J*i/50) for j in range(r))) for i in range(51))
    bound = J**r/mp.factorial(r-1)*avg
    tight = max(tight, float(sup/bound))
    if sup > bound*(1+mp.mpf(10)**-3): viol += 1
print(f'(D) violations {viol}, largest sup|g-p| / (|J|^r/(r-1)! mean_J|h|) = {tight:.3f}')
