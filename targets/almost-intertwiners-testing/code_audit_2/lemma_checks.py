# Curated by Paata Ivanisvili
# N013, hostile audit 2, part (B): Lemmas 1-4 and the identities (5.2)-(5.13) on dyadic trees with matrix measures,
# including rank-deficient ones (pseudo-inverses on the range). Independent code (numpy only).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def psd(M): return (M+M.conj().T)/2
def qf(M, c): return float(np.real(np.vdot(c, M @ c)))

class Tree:
    """atoms t (positions in [0,1)), masses S_k = A_k A_k^* (r x r); arcs (j,i) = [i 2^-j, (i+1) 2^-j)."""
    def __init__(s, t, A, depth):
        s.t, s.A, s.n, s.r = t, A, depth, A.shape[1]; r = s.r
        s.z = np.exp(2j*np.pi*t)
        # V(zeta) c = c0 + conj(zeta) c1 ; A_k^* V : (q x 2r)
        s.X = np.concatenate([np.swapaxes(A.conj(), 1, 2), s.z.conj()[:, None, None]*np.swapaxes(A.conj(), 1, 2)], axis=2)
        s.idx = {}; s.sh = {}; s.m = {}
        for j in range(depth+2):
            for i in range(2**j):
                k = np.where(np.floor(t*2**j).astype(int) == i)[0]; s.idx[j, i] = k
                s.sh[j, i] = psd(np.einsum('kqa,kqb->ab', s.X[k].conj(), s.X[k])) if len(k) else np.zeros((2*r, 2*r), complex)
        w, U = np.linalg.eigh(s.sh[0, 0]); keep = w > 1e-11*w.max(); s.E = U[:, keep]        # basis of the space "frak X"
        for key in s.sh: s.sh[key] = psd(s.E.conj().T @ s.sh[key] @ s.E)
        s.X = s.X @ s.E; s.d = s.E.shape[1]
        for j in range(depth+2):
            for i in range(2**j): s.m[j, i] = s.sh[j, i] + (0.25*s.m[j-1, i//2] if j else 0)
        s.Y = {k: np.eye(s.d) - np.linalg.solve(s.m[k], s.sh[k]) for k in s.m}
    def norm2(s, key, v): k = s.idx[key]; return float(np.sum(np.abs(v[k])**2))              # v_k = A_k^* f(zeta_k)
    def aff(s, c): return s.X @ c
    def averages(s, phi, P0):
        """coefficient vectors phi_P (least squares), g_P (from the recursion), delta_P, y_P for P inside P0; phi_k = A_k^* phi(zeta_k), zero off P0."""
        j0, i0 = P0; f, g, d, y = {}, {}, {}, {}
        for j in range(j0, s.n+2):
            for i in range(i0*2**(j-j0), (i0+1)*2**(j-j0)):
                k = s.idx[j, i]; key = (j, i)
                f[key] = np.linalg.lstsq(s.X[k].reshape(-1, s.d), phi[k].reshape(-1), rcond=1e-10)[0] if len(k) else np.zeros(s.d, complex)
                gp = g[j-1, i//2] if j > j0 else np.zeros(s.d, complex)
                rhs = s.sh[key] @ f[key] + (0.25*s.m[j-1, i//2] @ gp if j > j0 else 0)
                g[key] = np.linalg.solve(s.m[key], rhs); d[key] = g[key]-gp; y[key] = f[key]-g[key]
        return f, g, d, y

def random_tree(r, depth, natoms, rank):
    t = rng.random(natoms)
    if rng.random() < .5: t = np.mod(rng.random()+2.0**(-rng.random(natoms)*depth)*rng.choice([1, .7], natoms), 1)   # clustered
    A = (rng.normal(size=(natoms, r, rank))+1j*rng.normal(size=(natoms, r, rank)))*np.exp(rng.normal(size=natoms)*2)[:, None, None]
    return Tree(np.sort(t), A, depth)

def lam_family(T, rank=1):
    """random positive semidefinite forms Lambda_P that vanish on ker sigma^(P)."""
    L = {}
    for j in range(T.n+1):
        for i in range(2**j):
            w, U = np.linalg.eigh(T.sh[j, i]); R = U[:, w > 1e-10*max(w.max(), 1e-300)]
            G = R.conj().T @ (rng.normal(size=(T.d, rank))+1j*rng.normal(size=(T.d, rank)))*np.exp(rng.normal()*2)
            L[j, i] = psd(R @ G @ G.conj().T @ R.conj().T)*max(np.trace(T.sh[j, i]).real, 0)
    return L

def genmax(M, S):
    w, U = np.linalg.eigh(S); k = w > 1e-10*max(w.max(), 1e-300)
    if not k.any(): return 0.0
    W = U[:, k]/np.sqrt(w[k]); return float(np.linalg.eigvalsh(psd(W.conj().T @ M @ W))[-1])

worst = dict(lem1=0, eq55=0, eq511=0, lem2=0, lem2s=0, eq58=0, lem3=0, lem3s=0, eq513=0, lem4=0)
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 60
for trial in range(trials):
    r = int(rng.integers(1, 4)); depth = int(rng.integers(3, 7)); rank = int(rng.integers(1, r+1))
    T = random_tree(r, depth, int(rng.integers(3, 25)), rank); n = depth
    j0 = int(rng.integers(0, 3)); P0 = (j0, int(rng.integers(0, 2**j0)))
    phi = rng.normal(size=T.X.shape[:2])+1j*rng.normal(size=T.X.shape[:2])
    mask = np.zeros(len(T.t), bool); mask[T.idx[P0]] = True; phi[~mask] = 0; N2 = np.sum(np.abs(phi)**2)
    if N2 == 0: continue
    f, g, d, y = T.averages(phi, P0); keys = [k for k in d if k[0] <= n]
    worst['lem1'] = max(worst['lem1'], sum(qf(T.m[k], d[k]) for k in d)/N2)
    for k in keys:
        gp = g.get((k[0]-1, k[1]//2), np.zeros(T.d)) if k != P0 else np.zeros(T.d)
        sc = np.linalg.norm(T.m[k])*(np.linalg.norm(g[k])+np.linalg.norm(gp))+np.linalg.norm(T.sh[k])*np.linalg.norm(f[k])+1e-300
        worst['eq55'] = max(worst['eq55'], np.linalg.norm(T.m[k] @ d[k]-T.sh[k] @ (f[k]-gp))/sc)
        worst['eq511'] = max(worst['eq511'], genmax(psd(T.Y[k].conj().T @ T.sh[k] @ T.Y[k]), T.sh[k]))
    # Lemma 2 for P0, phi
    Lam = {k: v for k, v in lam_family(T).items() if k in d}
    LS = {}
    for j in range(n, j0-1, -1):
        for k in [q for q in keys if q[0] == j]:
            LS[k] = Lam[k] + (LS[j+1, 2*k[1]]+LS[j+1, 2*k[1]+1] if j < n else 0)
    M3 = {}
    for j in range(n+1):
        for i in range(2**j): M3[j, i] = T.sh[j, i]+(M3[j-1, i//2]/8 if j else 0)
    B = max(genmax(LS[k], M3[k]) for k in keys)
    worst['lem2'] = max(worst['lem2'], sum(qf(Lam[k], g[k]) for k in keys)/(B*N2))
    c2 = 0.5/B; LLr = {}
    for k in sorted(keys): LLr[k] = c2*LS[k]+(0.25*LLr[k[0]-1, k[1]//2] if k != P0 else 0)
    worst['eq58'] = max(worst['eq58'], max(genmax(LLr[k], T.m[k]) for k in keys))
    for s in (1.0, .3, .03):
        worst['lem2s'] = max(worst['lem2s'], s*sum(c2*qf(Lam[k], np.linalg.solve(T.m[k]+s*LLr[k], T.m[k] @ g[k])) for k in keys)/N2)
    # Lemma 3 for P0 = whole circle
    phi = rng.normal(size=T.X.shape[:2])+1j*rng.normal(size=T.X.shape[:2]); N2 = np.sum(np.abs(phi)**2)
    f, g, d, y = T.averages(phi, (0, 0)); Lam = lam_family(T); LL = {}
    for j in range(n, -1, -1):
        for i in range(2**j):
            inner = Lam[j, i]+(LL[j+1, 2*i]+LL[j+1, 2*i+1] if j < n else 0)
            LL[j, i] = psd(T.Y[j, i].conj().T @ inner @ T.Y[j, i])                                   # (5.9)
    B = max(genmax(LL[k], T.sh[k]) for k in LL)
    if B > 0:
        worst['lem3'] = max(worst['lem3'], sum(qf(Lam[k], y[k]) for k in LL)/(B*N2))
        for s in (1.0, .3, .03):
            tot = 0
            for k in LL:
                gp = g[k[0]-1, k[1]//2] if k[0] else np.zeros(T.d); u = f[k]-gp
                z = np.linalg.pinv(T.sh[k]+s*LL[k]/B, rcond=1e-10, hermitian=True) @ (T.sh[k] @ u)
                tot += s*qf(Lam[k], T.Y[k] @ z)/B
            worst['lem3s'] = max(worst['lem3s'], tot/N2)
    # (5.13): LL_{P0}[z] = sum Lambda_Q[y_Q] for phi = 1_{P0} p_z
    z = rng.normal(size=T.d)+1j*rng.normal(size=T.d); ph = T.aff(z); ph[~mask] = 0
    _, _, _, yy = T.averages(ph, P0); lhs = qf(LL[P0], z); rhs = sum(qf(Lam[k], yy[k]) for k in LL if k in yy)
    scale = sum(np.linalg.norm(Lam[k]) for k in LL if k in yy)*np.linalg.norm(z)**2
    if scale > 0: worst['eq513'] = max(worst['eq513'], abs(lhs-rhs)/scale); worst['size513'] = max(worst.get('size513', 0), lhs/scale)
    # Lemma 4 with scalar-free form: sup over theta replaced by random unimodular theta, w(J) random with A2 constant computed on the tree
    i = int(rng.integers(1, 4)); W = {}
    lhs = 0; A2 = 0
    iota = T.E.conj().T[:, :T.r]                                                                         # iota e = (e,0) in the basis of X
    wl = {}
    for q in range(2**(n+1)):
        G = (rng.normal(size=(T.r, 1))+1j*rng.normal(size=(T.r, 1)))*np.exp(rng.normal()*2); wl[q] = G @ G.conj().T
    for j in range(n+1):
        for a in range(2**j):
            W[j, a] = sum(wl[q] for q in range(a*2**(n+1-j), (a+1)*2**(n+1-j)))
            A2 = max(A2, np.trace(W[j, a] @ iota.conj().T @ T.m[j, a] @ iota).real*4**j)
    f, g, d, y = T.averages(phi, (0, 0))
    for j in range(n+1-i):
        for a in range(2**j):
            ch = [(j+i, a*2**i+b) for b in range(2**i)]
            for q in range(a*2**(n+1-j), (a+1)*2**(n+1-j)):                                             # J = leaves in P
                th = np.exp(2j*np.pi*rng.random(len(ch)))
                v = iota.conj().T @ sum(th[b]*(T.sh[ch[b]] @ y[j, a]) for b in range(len(ch)))
                lhs += 4**j*np.vdot(v, wl[q] @ v).real
    worst['lem4'] = max(worst['lem4'], lhs/(3*A2*(2*i+1)**2*N2))
print('trials', trials)
print({k: float('%.4g' % v) for k, v in worst.items()})
print('expected: lem1 <= 1; eq55, eq513 ~ 0; eq511 <= 1; eq58 <= 1; lem2s <= 1; lem3s <= 1; lem4 <= 1; lem2, lem3 bounded')
