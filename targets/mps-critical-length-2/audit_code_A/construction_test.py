# Curated by Paata Ivanisvili
# Hostile audit of N138, constructor A: bookkeeping test of the whole construction for small K.
# The set Lambda is built as an explicit list (exact rational frequencies), ranks and W come from the sorted list,
# and f is compared with the direct sum over this list.
import numpy as np, math, itertools, sys
from fractions import Fraction as Fr
pi = math.pi
X, Wt = np.polynomial.legendre.leggauss(8)
e = lambda x: np.exp(2j*pi*x)

def kernel(n):
    c = np.array([1], dtype=object)
    for _ in range(4): c = np.convolve(c, np.array([1]*n, dtype=object))
    return [Fr(int(v), n**3) for v in c]

def build(alpha, K):
    lam, coef, blk, ph = [], [], [], []   # frequency, modulus, block, phase i*eta_k (mod 1)
    R = Fr(0); info = []
    for k in range(1, K+1):
        L = 2**k; a = alpha/k; n = math.ceil(Fr(k)/alpha**2); P = L+1-a; c = kernel(n)
        for i in range(4*n-3):
            for l in range(L):
                lam.append(R+i*P+l); coef.append(c[i]/n); blk.append(k); ph.append(i*a/2)
        info.append((L, n, a, P, R)); R = R+(4*n-4)*P+L
    return lam, coef, blk, ph, info

def gk(t, L, n, a, P):
    y = P*t+a/2
    z = lambda m, x: np.exp(1j*pi*(m-1)*x)*np.where(np.abs(np.sin(pi*x)) < 1e-14, m, np.sin(pi*m*x)/np.where(np.abs(np.sin(pi*x)) < 1e-14, 1, np.sin(pi*x)))
    return z(n, y)**4/n**3*z(L, t)

def run(alpha, K, verbose=True):
    lam, coef, blk, ph, info = build(alpha, K)
    N = len(lam)
    # 1. order, separation, disjointness (exact)
    gaps = [lam[j+1]-lam[j] for j in range(N-1)]
    assert min(gaps) >= 1 and max(gaps) < 2, 'separation'
    assert N == sum((4*n-3)*L for L, n, a, P, R in info)
    allowed = {Fr(1)} | {2-a for L, n, a, P, R in info}; assert set(gaps) <= allowed
    # 2. ranks and W (exact ranks: position in the sorted list)
    M = sum(Fr(1, n) for L, n, a, P, R in info)
    for j, k in enumerate(blk): assert j+1 <= 8*info[k-1][1]*info[k-1][0]
    W = float(sum(coef[j]/(j+1) for j in range(N)))
    assert W >= float(M)/8 and float(M) >= float(alpha)**2/2*math.log(K)
    # 3. f from the list against the product formula, random points
    lf = np.array([float(x) for x in lam]); cf = np.array([float(x) for x in coef]); pf = np.array([float(x % 1) for x in ph]); b = np.array(blk)
    rng = np.random.default_rng(3); t = rng.random(40); err = 0
    for k in range(1, K+1):
        L, n, a, P, R = info[k-1]; s = b == k
        direct = (cf[s]*e(pf[s])) @ e(np.outer(lf[s], t))
        prod = e(float(R)*t)*gk(t, L, n, float(a), float(P))/n
        err = max(err, float(np.max(np.abs(direct-prod))))
    # 4. integrals over (0,1): all sign patterns with sigma_1 = 1
    span = lf[-1]; npan = int(6*span)+10
    signs = np.array([(1,)+s for s in itertools.product((1, -1), repeat=K-1)], dtype=float)
    deltas = (0.05, 0.1, 0.25)
    I = np.zeros(len(signs)); I2 = np.zeros((len(deltas), len(signs))); Imid = np.zeros((len(deltas), len(signs))); one = np.zeros(K)
    edges = np.linspace(0, 1, npan+1); edges = np.unique(np.concatenate((edges, deltas, [1-d for d in deltas])))
    for s0 in range(0, len(edges)-1, 2000):
        p = edges[s0:s0+2001]; m = (p[1:]+p[:-1])/2; r = (p[1:]-p[:-1])/2
        T = (m[:, None]+r[:, None]*X).ravel(); w = (r[:, None]*Wt).ravel()
        G = np.array([e(float(R)*T)*gk(T, L, n, float(a), float(P))/n for L, n, a, P, R in info])
        one += np.abs(G) @ w
        A = np.abs(signs @ G); I += A @ w
        for q, d in enumerate(deltas):
            mid = (T > d) & (T < 1-d); I2[q] += (A[:, mid]**2) @ w[mid]; Imid[q] += A[:, mid] @ w[mid]
    out = [f'alpha={alpha} K={K} N={N} M={float(M):.4f} W={W:.4f} W/M={W/float(M):.4f} (>= 0.125)  list vs product: {err:.1e}',
           f'   quotient int_0^1|f|/W over {len(signs)} sign patterns: min {I.min()/W:.4f} mean {I.mean()/W:.4f} max {I.max()/W:.4f};  sum_k int|g_k|/n_k / W = {one.sum()/W:.4f}']
    al = float(alpha)
    for q, d in enumerate(deltas):
        ends = (I-Imid[q]).max(); eb = 16*sum((d+2.0**-k+(float(a)+1/n)*math.log(2**k+1)+(n*float(a))**-3)/n for k, (L, n, a, P, R) in enumerate(info, 1))
        out.append(f'   delta={d}: ends max {ends:.4f} <= {eb:.4f} <= {16*float(M)*(d+4*al+2/math.log(K)):.4f};  mean of middle L2^2 {I2[q].mean():.4f} <= M/(3 delta^2) = {float(M)/(3*d*d):.4f};  min middle L1 {Imid[q].min():.4f} <= {math.sqrt(float(M))/d:.4f}')
        assert ends <= eb and I2[q].mean() <= float(M)/(3*d*d) and Imid[q].min() <= math.sqrt(float(M))/d
    print('\n'.join(out), flush=True)
    return lam, coef, blk, ph, info, W

if __name__ == '__main__':
    for alpha, K in ((Fr(1, 2), 3), (Fr(1, 2), 4), (Fr(1, 2), 5), (Fr(1, 2), 6), (Fr(1, 2), 7), (Fr(1, 4), 3), (Fr(1, 4), 4), (Fr(1, 4), 5), (Fr(1, 6), 4)):
        run(alpha, K)
