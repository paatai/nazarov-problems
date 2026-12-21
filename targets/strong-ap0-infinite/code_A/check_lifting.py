# Curated by Paata Ivanisvili
# Floating point check of Section 7 (Proposition A) of constructor_A.md: corner completion, triangular lifting, sector, growth.
import numpy as np
rng = np.random.default_rng(0)

def psd_sqrt(M):
    w, V = np.linalg.eigh((M+M.conj().T)/2); return V@np.diag(np.sqrt(np.clip(w, 0, None)))@V.conj().T

def corner(A, B, D, rho):
    """Z with ||[A B; Z D]|| <= rho, by Z = -U B* V (scaled)"""
    A, B, D = A/rho, B/rho, D/rho
    V = np.linalg.pinv(psd_sqrt(np.eye(B.shape[0])-B@B.conj().T), rcond=1e-9)@A
    U = D@np.linalg.pinv(psd_sqrt(np.eye(B.shape[1])-B.conj().T@B), rcond=1e-9)
    return -rho*U@B.conj().T@V

def test(N, spread):
    # columns x_k: a random basis of C^N (one-dimensional K_k)
    Xb = np.eye(N)+spread*(rng.normal(size=(N, N))+1j*rng.normal(size=(N, N)))
    inv = np.linalg.inv(Xb)
    Q = max(np.linalg.norm(Xb[:, :m]@inv[:m], 2)**2 for m in range(1, N))
    rho = np.sqrt(1-1/Q); beta = 2/np.pi*np.arcsin(rho)
    R = np.linalg.qr(Xb)[0]                                   # R_i : orthonormal along E_1 c E_2 c ...
    D = np.linalg.qr(Xb[:, ::-1])[0][:, ::-1]                 # D_j : orthonormal along F_{N-1} c F_{N-2} c ...
    Y = R.conj().T@D; X = np.where(np.triu(np.ones((N, N)), 1) > 0, Y, 0)
    slack = rho*(1+1e-9)
    for s in range(N):
        for m in range(N-s):
            i = m+s
            A = X[:i, m:m+1]; B = X[:i, m+1:]; Dd = X[i:i+1, m+1:]
            X[i, m] = corner(A, B, Dd, slack)[0, 0] if B.size else 0
    op = R@X@D.conj().T                                       # the operator X on C^N
    norm = np.linalg.norm(op, 2)
    T = np.eye(N)-op
    tau = Xb.conj().T@T@Xb                                    # tau[k,l] = <(1-X)x_l, x_k>
    tri = max(abs(tau[k, l]) for l in range(N) for k in range(l))/np.abs(tau).max()
    # sector and growth for random coefficient vectors, z in the disc
    worst_arg = 0; worst = 0
    for _ in range(300):
        c = rng.normal(size=N)+1j*rng.normal(size=N); a = Xb*c
        t = np.array([[tau[k, l]*c[l]*np.conj(c[k]) if k >= l else 0 for l in range(N)] for k in range(N)])
        r = 1-1/N
        for z in (r, r*np.exp(2j*np.pi*rng.random())):
            phi = sum(z**(k-l)*t[k, l] for k in range(N) for l in range(k+1)); phi0 = np.trace(t)
            worst_arg = max(worst_arg, abs(np.angle(phi))/(np.pi*beta/2))
            worst = max(worst, abs(phi)/(abs(phi0)*((1+abs(z))/(1-abs(z)))**beta))
    G = Xb.conj().T@Xb; d = np.sqrt(np.real(np.diag(G))); K = np.linalg.eigvalsh(G/np.outer(d, d))[-1]
    CQ = 2*np.e*2**beta*(1+rho)/(1-rho)
    return Q, beta, norm/rho, tri, worst_arg, worst, K, CQ*N**beta

print("  N    Q     beta   ||X||/rho  upper part  arg/(pi beta/2)  |phi(z)|/bound   K_N    C_Q N^beta")
for N, sp in ((4, .1), (4, .4), (7, .1), (7, .3), (10, .1), (10, .25)):
    print("%3d %7.3f %6.3f %9.6f %11.2e %12.4f %15.4f %9.3f %10.2f" % ((N,)+test(N, sp)))
