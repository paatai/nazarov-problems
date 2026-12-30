# Curated by Paata Ivanisvili
# Hostile audit of N138, constructor A: the quotient of the true construction (L_k = 2^k, a_k = alpha/k, n_k = ceil(k/alpha^2), true shifts R_k)
# for K up to 10^5, averaged over the signs. Monte Carlo in tau, stratified in the dyadic scale of tau (so nothing near the ends is missed).
# For L_k = 2^k the fractional part of 2^k tau is a shift of the binary digits of tau; a 64-bit window of digits is updated exactly.
# By symmetry |f_sigma(1-tau)| has the same law over the signs up to the phases e(-R_k); both halves are computed.
import numpy as np, math, sys
from multiprocessing import Pool
from scipy.special import digamma
pi = math.pi
CHECK = [3, 7, 10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000]

def kernel(n):
    c = np.ones(1)
    for _ in range(4): c = np.convolve(c, np.ones(n))
    return c/float(n)**3

def weights(alpha, Kmax):
    """W_k n_k exactly for small k and on a grid of k; interpolation in log k in between."""
    ks = sorted(set(list(range(1, 60))+[int(round(60*1.08**j)) for j in range(200) if 60*1.08**j <= Kmax]+[Kmax]))
    rho = 0.0; vals = {}; want = set(ks); r = 0
    for k in range(1, Kmax+1):
        n = math.ceil(k/alpha**2-1e-9); L = 2.0**k if k < 900 else math.inf
        if k in want:
            if n <= 6000:
                c = kernel(n); i = np.arange(len(c))
                if k < 45: v = float(np.sum(c*(digamma(r+(i+1)*L+1)-digamma(r+i*L+1))))
                else: v = float(np.sum(c*np.log1p(1/(rho+i))))
            else:   # scaled kernel: c_i depends on i/n only, up to O(1/n)
                m = 6000; c = kernel(m)*m/m; x = np.arange(len(c))/m*n; v = float(np.sum(c/m*n/(rho+x+0.5)))
            vals[k] = v
        r = r+(4*n-3)*2**k if k < 45 else r
        rho = (rho+4*n-3)/2
    kk = np.array(ks, float); vv = np.array([vals[k] for k in ks])
    allk = np.arange(1, Kmax+1); n = np.ceil(allk/alpha**2-1e-9)
    Wk = np.interp(np.log(allk), np.log(kk), vv)/n
    return np.cumsum(Wk), np.cumsum(1/n)

def sample(args):
    alpha, Kmax, S, seed, delta = args
    rng = np.random.default_rng(seed)
    smax = Kmax+12; s = np.arange(1, smax+1)          # stratum s: 2^{-s-1} < tau < 2^{-s}
    p = 2.0**(-s/2.0)+0.15/s; p /= p.sum()
    st = rng.choice(s, size=S, p=p); wgt = 2.0**(-np.minimum(st, 1000)-1.0)/p[st-1]
    vb = rng.integers(0, 2**64, size=S, dtype=np.uint64)
    tau = np.ldexp(1+vb.astype(float)/2.0**64, -(np.minimum(st, 1000)+1))
    # window w holds the digits k+1..k+64 of tau
    full = (np.uint64(1) << np.uint64(63)) | (vb >> np.uint64(1))          # digits s+1 .. s+64
    w = np.where(st < 64, full >> np.minimum(st, 63).astype(np.uint64), np.uint64(0))
    th = np.zeros(S); th2 = np.zeros(S)                                     # R_k tau and R_k mod 1
    F1 = np.zeros(S, complex); F2 = np.zeros(S, complex); A = np.zeros(S)
    sp = np.sin(pi*tau); et = np.exp(-1j*pi*tau)
    res = {}; Rf = 0.0
    for k in range(1, Kmax+1):
        # digit number k+64 enters the window
        d = k+64-(st+1)
        bit = np.where(d < 0, 0, np.where(d == 0, 1, np.where((d >= 1) & (d <= 64), (vb >> np.clip(64-d, 0, 63).astype(np.uint64)) & np.uint64(1), rng.integers(0, 2, size=S)))).astype(np.uint64)
        w = (w << np.uint64(1)) | bit
        x = w.astype(float)/2.0**64                                         # frac(2^k tau)
        a = alpha/k; n = math.ceil(k/alpha**2-1e-9)
        Pt = x+tau-a*tau; y = Pt+a/2
        q = np.sin(pi*y); q = np.where(np.abs(q) < 1e-15, 1e-15, q)
        D = (np.sin(pi*n*y)/q)**4/float(n)**3*np.exp(2j*pi*((2*(n-1)*y) % 1.0))
        g = D*np.exp(1j*pi*x)*np.sin(pi*x)/sp*et/n
        sg = rng.choice((-1.0, 1.0), size=S)
        F1 += sg*np.exp(2j*pi*th)*g; F2 += sg*np.exp(2j*pi*((th-Rf) % 1.0))*g; A += np.abs(g)
        th = (th+(4*n-4)*(Pt % 1.0)+x) % 1.0; Rf = (Rf-(4*n-4)*a) % 1.0
        if k in CHECK:
            v = wgt*(np.abs(F1)+np.abs(F2)); e = tau < delta
            res[k] = (v.sum(), (v**2).sum(), (v*e).sum(), (2*wgt*A).sum(), (2*wgt*A*e).sum())
    return S, res

if __name__ == '__main__':
    alpha = float(sys.argv[1]); Kmax = int(sys.argv[2]); S = int(sys.argv[3]); delta = 0.02
    W, M = weights(alpha, Kmax)
    with Pool(8) as pool: out = pool.map(sample, [(alpha, Kmax, S, 100+j, delta) for j in range(8)])
    N = sum(o[0] for o in out)
    print(f'alpha={alpha}, delta={delta}, samples {N}; columns: K, M, W/M, mean over signs of int_0^1|f|/W (+- st. error), part of the ends tau<delta or >1-delta, sum_k int|g_k|/n_k / W, its end part, bound of the proof')
    for K in CHECK:
        if K > Kmax: break
        t = np.array([o[1][K] for o in out]).sum(0)/N; w = W[K-1]; m = M[K-1]
        se = math.sqrt(max(t[1]-t[0]**2, 0)/N)
        print(f'{K:7d} {m:8.4f} {w/m:7.4f} {t[0]/w:8.4f} +- {se/w:.4f} {t[2]/w:8.4f} {t[3]/w:8.4f} {t[4]/w:8.4f} {128*(delta+4*alpha+2/math.log(K))+8/(delta*math.sqrt(m)):10.1f}', flush=True)
