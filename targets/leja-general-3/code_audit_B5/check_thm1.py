# Curated by Paata Ivanisvili
# Own test of Theorem 1 of constructor_B5. Gamma = boundary of a square (diameter 1) + a segment I inside (inner edge). (A) worst external field: exact minimum over all paths; (B) tau-Leja sequences on K_delta with hostile choices.
import numpy as np
rev = lambda q, p: sum(((q >> i) & 1)*2.0**(-i-1) for i in range(p+1))
a = 0.5/np.sqrt(2); corners = a*np.array([-1-1j, 1-1j, 1+1j, -1+1j]); half = 0.15
square = lambda t: corners[(np.floor(4*t).astype(int)) % 4]*(1-(4*t % 1)) + corners[(np.floor(4*t).astype(int)+1) % 4]*(4*t % 1)
vdc = lambda n: np.array([rev(q, 14) for q in range(n)])
def worst(x):                                                             # x[0] = x_0, then the chain; returns min over paths of D and log(1/delta)
    N = len(x)-1; A = np.log(np.abs(x[:, None]-x[None, :])+np.eye(N+1)); g = np.zeros(N+1)
    for t in range(1, N+1): S = np.cumsum(A[t, :t][::-1])[::-1]; g[t] = (g[:t]+S).min()
    D = g[N]-A[0, 1:N].sum(); np.fill_diagonal(A, 9); return D, -A.min()
th = np.linspace(-np.pi/4, 7*np.pi/4, 400001); ar = np.r_[0, np.cumsum(np.sqrt(np.abs(np.exp(4j*(th[1:]+th[:-1])/2)+1)))]; ar /= ar[-1]
equi = lambda t: square((np.interp((t % 1)*2*np.pi-np.pi/4, th, ar)) % 1)      # equilibrium distribution of the square (exterior map: |f'| = |z^4+1|^{1/2})
arcs = lambda t: half*np.cos(np.pi*t)+0j                                        # equilibrium distribution of I
rng = np.random.default_rng(3)
print('(A) minimum over all paths of D, divided by log(1/delta), for chains on Gamma with an arbitrary external field; x_0 on the inner edge I; equilibrium points in van der Corput order')
for n in (32, 64, 128, 256, 512, 1024, 2048):
    out = equi(vdc(n)+0.37/n); inn = arcs(vdc(n)+0.21/n); x0 = np.array([0.0123*half+0j]); lay = []; k = 8
    while k <= n: lay += [out[k//2*(k > 8):k], inn[k//2*(k > 8):k]]; k *= 2
    names = ('outer only', 'outer, then inner', 'inner, then outer', 'dyadic layers'); r = [worst(np.r_[x0, c]) for c in (out, np.r_[out, inn], np.r_[inn, out], np.concatenate(lay))]
    print(f'n={n}: '+', '.join(f'{q} {D:.2f}/{L:.1f} = {D/L:.3f}' for q, (D, L) in zip(names, r)))
print('    sparse shells: m points of I (random places) at distances ~ 2^-s from x_0, s = S..1, inner shells first; best of 200 random choices of D/log(1/delta):')
for m in (1, 2, 3, 4):
    row = []
    for S in (5, 10, 20, 40):
        b = -9
        for _ in range(200):
            c = np.concatenate([half*2.0**-s*(1+np.sort(rng.permutation(16)[:m])/16)*rng.choice([-1, 1], m) for s in range(S, 0, -1)]); D, L = worst(np.r_[0j, c]); b = max(b, D/L)
        row.append(f'S={S}: {b:.3f}')
    print(f'    m={m}: '+', '.join(row))
print('    the same with full rings in the plane, 2^p points on |z| = 2^-s, s = 2p..p+1 (Theorem 2(b)): D/log(1/delta) = '+', '.join(f'{(lambda t: t[0]/t[1])(worst(np.array([0j]+[half*2.0**-s*np.exp(2j*np.pi*rev(q, p)) for s in range(2*p, p, -1) for q in range(2**p)]))):.2f} (p={p})' for p in range(3, 10)))
def seg(z0, z1, n): t = np.r_[0, np.geomspace(1e-9, 0.5, n)]; t = np.r_[t, 1-t[-2::-1]]; return z0+(z1-z0)*t
def grid(dl, n=700): return np.r_[seg(corners[0], -dl/2-1j*a, n), seg(dl/2-1j*a, corners[1], n), seg(corners[1], corners[2], n), seg(corners[2], corners[3], n), seg(corners[3], corners[0], n), np.linspace(-dl/2, -a, 1500)-1j*a, np.linspace(dl/2, a, 1500)-1j*a, a+1j*np.linspace(-a, a, 3000), -a+1j*np.linspace(-a, a, 3000), 1j*a+np.linspace(-a, a, 3000), seg(-half+0j, half+0j, n), np.linspace(-half, half, 3000)+0j]
def leja(z, tau, how, N, rng):
    U = np.zeros(len(z)); inn = np.abs(z.imag) < 1e-12; x = []; M = []
    k = int(np.argmin(np.abs(z-(half+0j)))) if how != 'gap' else int(np.argmin(np.abs(z+1j*a)))
    for i in range(N+1):
        M.append(U.max()); ok = np.flatnonzero(U >= M[-1]+np.log(tau)-1e-12)
        if i: k = int(ok[np.argmax(U[ok])]) if how == 'max' else int(rng.choice(ok)) if how == 'random' else int(ok[np.argmin(np.abs(z[ok]+1j*a))]) if how == 'gap' else int(ok[np.argmin(np.abs(z[ok]-x[0]))]) if how == 'near x_0' else int(ok[np.argmin(np.where(inn[ok], 0, 1)*10-U[ok])])
        x.append(z[k])
        with np.errstate(divide='ignore'): U = U+np.log(np.abs(z-z[k]))
    return np.array(x), np.array(M)
print('(B) max over j and all n <= N of D(j,n)/log n and of log(||w_n||/|w_n\'(x_j)|)/log n, N = 300, tau-Leja sequences on K_delta = square without a gap + I')
rng = np.random.default_rng(5)
for dl in (0.3, 0.03, 0.003, 0.0003):
    z = grid(dl); row = []
    for tau, how in ((1, 'max'), (0.3, 'random'), (0.3, 'gap'), (0.3, 'near x_0'), (0.3, 'inner')):
        x, M = leja(z, tau, how, 300, rng); A = np.log(np.abs(x[:, None]-x[None, :])+np.eye(len(x))); C = np.cumsum(A, 1); b1 = b2 = -9.0; arg = None
        for n in range(20, 301):
            j = np.arange(n); D = M[n]-M[j]-(C[j, n-1]-C[j, j]); E = M[n]-C[j, n-1]; b1 = max(b1, D.max()/np.log(n)); b2 = max(b2, E.max()/np.log(n))
        np.fill_diagonal(A, 0); row.append(f'{how}: {b1:.2f}/{b2:.2f} (inner nodes {int((np.abs(x.imag) < 1e-12).sum())})')
    print(f'gap {dl}: '+';  '.join(row))
