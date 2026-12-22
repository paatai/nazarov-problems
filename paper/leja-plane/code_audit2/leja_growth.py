# Curated by Paata Ivanisvili
# Paper audit 2 of leja-plane: tau-Leja sequences on several sets (fine discretization).
#  (1) growth exponents of Lambda_n; (2) the identities behind Theorem 4 and Proposition 5;
#  (3) the inequality Lambda_n <= (4n/tau^2)[...]^{8+15 l} is far from sharp: only the order of Lambda_n is recorded.
import numpy as np
np.seterr(divide='ignore', invalid='ignore')
rng = np.random.default_rng(11)

def seg(a, b, N):
    t = (1-np.cos(np.pi*(np.arange(N)+.5)/N))/2      # denser at the ends
    return a+(b-a)*t
def cantor(level):
    x = np.array([0., 1.])
    I = [(0., 1.)]
    for _ in range(level): I = [J for (u, v) in I for J in ((u, u+(v-u)/3), (v-(v-u)/3, v))]
    return np.array(sorted(set([u for u, v in I]+[v for u, v in I])))
def sets():
    N = 6000
    bent = lambda be: np.concatenate([seg(0, 1, N), seg(0, np.exp(1j*be), N)])
    C = cantor(12)
    yield 'interval [-1,1]', seg(-1, 1, 2*N)+0j
    yield 'bent segment, beta = 3pi/4 (covered)', bent(3*np.pi/4)
    yield 'bent segment, beta = pi/2 (not covered)', bent(np.pi/2)
    yield 'C u e^{i beta} C, beta = 3pi/4 (covered)', np.unique(np.concatenate([C+0j, np.exp(.75j*np.pi)*C]))
    yield 'square boundary (not covered)', np.concatenate([seg(-1-1j, 1-1j, N), seg(1-1j, 1+1j, N), seg(1+1j, -1+1j, N), seg(-1+1j, -1-1j, N)])
    yield 'three-star (not covered)', np.concatenate([seg(0, np.exp(2j*np.pi*k/3), N) for k in range(3)])
    yield 'convex arc of turning pi/4 with 40 corners (covered)', np.concatenate([seg(z0, z1, 400) for z0, z1 in zip(PZ[:-1], PZ[1:])])
PZ = np.concatenate([[0], np.cumsum(np.exp(1j*np.linspace(0, np.pi/4, 41))*np.exp(np.random.default_rng(3).uniform(-3, 0, 41)))])

def run(K, tau, n):
    x = np.zeros(n+1, complex); x[0] = K[rng.integers(len(K))]
    lw = np.log(np.abs(K-x[0])); tops = [0.]; vals = [0.]; Lam = {}; ident = 0; crit = 0
    marks = [n//4, n//2, n]
    for m in range(1, n+1):
        if m in marks:
            X = x[:m]; dX = np.log(np.abs(X[:, None]-X[None, :])); np.fill_diagonal(dX, 0); ldw = dX.sum(1)   # log|w_m'(x_k)|
            A = np.exp(lw[None, :]-np.log(np.abs(K[None, :]-X[:, None]))-ldw[:, None]); A[~np.isfinite(A)] = 1.
            Lam[m] = np.nanmax(A.sum(0))
            # product formula: prod_k |w_m'(x_k)| = prod_{j<m} |w_j(x_j)|^2
            ident = max(ident, abs(ldw.sum()-2*sum(vals[:m])))
        top = lw.max(); ok = np.flatnonzero(lw >= top+np.log(tau)) if tau < 1 else [int(np.argmax(lw))]
        i = ok[rng.integers(len(ok))]
        x[m] = K[i]; tops.append(top); vals.append(lw[i])
        lw = lw+np.log(np.abs(K-x[m]))
    return Lam, ident, np.array(tops)

if __name__ == '__main__':
    n = 320
    print('set; tau; Lambda_n for n = %d, %d, %d; local exponent; defect of the product formula' % (n//4, n//2, n))
    for name, K in sets():
        for tau in (1., .3):
            L, idn, tops = run(K, tau, n)
            v = [L[n//4], L[n//2], L[n]]
            print('  %-55s %.1f   %9.2f %9.2f %9.2f   %.2f   %.1e' % (name, tau, *v, np.log(v[2]/v[0])/np.log(4), idn))
