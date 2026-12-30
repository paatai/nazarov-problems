# Curated by Paata Ivanisvili
# Own test of Theorem 2 of constructor_B5: exact minimum over all paths in (4.1) by dynamic programming, the properties of h, Lemma 1, and Theorem 3 for the same chains.
import numpy as np
rev = lambda q, p: sum(((q >> i) & 1)*2.0**(-i-1) for i in range(p+1))
def run(x):
    N = len(x)-1; A = np.log(np.abs(x[:, None]-x[None, :])+np.eye(N+1)); g = np.zeros(N+1)
    for t in range(1, N+1): S = np.cumsum(A[t, :t][::-1])[::-1]; g[t] = (g[:t]+S).min()          # S[k] = sum_{k<=l<t} log|x_t-x_l|
    return g, g[N]-A[0, 1:N].sum(), A
def h_test(x, g, rng, extra):                                              # h >= 0, h(x_0) = 0, equality at x_k, inequality on a large random set
    N = len(x)-1; Z = np.r_[x, extra]; cs = np.zeros((N+1, len(Z)))
    with np.errstate(divide='ignore'): L = np.log(np.abs(Z[None, :]-x[:N, None]))
    cs[1:] = np.cumsum(L, 0); h = (cs-g[:, None]).max(0); viol = (cs-h[None, :]-g[:, None]).max(); eq = np.abs(np.array([cs[k, k]-h[k]-g[k] for k in range(N+1)])).max()
    return h.min(), h[0], viol, eq
rng = np.random.default_rng(1)
print('(a) rings |z| = s = 1..R, n_s = power of 2 in [64s,128s):')
for R in range(2, 8):
    x = [0j]
    for s in range(1, R+1):
        p = int(np.ceil(np.log2(64*s))); x += [s*np.exp(2j*np.pi*rev(q, p)) for q in range(2**p)]
    x = np.array(x); g, D, A = run(x); N = len(x)-1; np.fill_diagonal(A, 9); m = N; delta = np.exp(A.min())/(2*R); lam = np.log(8*m/delta); bound = 1+2*lam*np.sqrt(2*lam*m/np.log(2*m-1))
    t = h_test(x, g, rng, R*1.2*(rng.uniform(-1, 1, 3000)+1j*rng.uniform(-1, 1, 3000))) if R <= 5 else None
    print(f'R={R} N={N} (96R^2={96*R*R}), min distance {np.exp(A.min()):.4f} (>= {1/32:.4f}), min D(path) = {D:.2f} (claim >= {R/2}, proof gives >= {R-1}), Theorem 3 bound {bound:.0f}; h: min, h(x_0), violation, equality error =', None if t is None else tuple(float(f'{v:.1e}') for v in t))
print('(b) rings 2^-s, s = 2p..p+1, n = 2^p points each:')
for p in range(3, 10):
    x = np.array([0j]+[2.0**-s*np.exp(2j*np.pi*rev(q, p)) for s in range(2*p, p, -1) for q in range(2**p)]); g, D, A = run(x); N = len(x)-1; np.fill_diagonal(A, 9)
    ang = np.angle(x[1:]) % (2*np.pi); sv = np.repeat(np.arange(2*p, p, -1), 2**p); inK = np.all((ang < 1e-9) | (ang > 4.0**-sv) | (2*np.pi-ang < 1e-9))
    print(f'p={p} N={N}: min D(path) = {D:8.2f}, /p^2 = {D/p**2:.3f}, lower bound of the proof {(p-1)*np.log(np.exp(-2)/2*2**p)-2*p*np.log(2):8.2f}, min distance*N^3 = {np.exp(A.min())*N**3:.1f}, points in K_o: {inK}')
worst = 9
for m in range(1, 300):
    for s in (1, 1.5, 3, 10, 50):
        z = (1+1/s)*np.exp(2j*np.pi*np.linspace(0, 1, 721)); P = np.sum(np.log(np.abs(z[:, None]-np.exp(2j*np.pi*np.array([rev(q, 10) for q in range(m)]))[None])), 1).min(); worst = min(worst, np.exp(P)*s/2**bin(m-1).count('1'))
print(f'Lemma 1(b): smallest value of |P_m| s/2^b(m-1) = {worst:.3f} (claim: >= {np.exp(-2)/2:.3f})')
