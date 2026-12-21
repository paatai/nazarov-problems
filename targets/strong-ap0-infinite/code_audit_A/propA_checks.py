# Curated by Paata Ivanisvili
# Independent checks of Proposition A (hostile audit A).  Floating point, evidence only.
#  part 1: minimal-norm completion = max corner norm (Step 2), by semidefinite programming, multi-dimensional blocks K_k
#  part 2: the chain phi(r) <= phi(0)((1+r)/(1-r))^beta and the final bound, on random decompositions with dim K_k > 1
#  part 3: extremal value K*(N) by semidefinite programming, and comparison with N^beta, for Q near 1 and Q large
#  part 4: Q -> 1 and Q -> infinity on the exponentials in L^2(|cot(s/2)|^beta)
import numpy as np, cvxpy as cp, sys
rng = np.random.default_rng(20261221)
def orth(A):
    U, s, V = np.linalg.svd(A, full_matrices=False); return U[:, s > 1e-12*s[0]]
def decomposition(dims, spread, cplx=True):
    n = sum(dims); M = rng.normal(size=(n, n))+(1j*rng.normal(size=(n, n)) if cplx else 0)
    M = np.eye(n)+spread*M/np.sqrt(n)
    # make it genuinely oblique in a structured way: multiply by an upper triangular factor
    return M@(np.eye(n)+spread*np.triu(rng.normal(size=(n, n)), 1)/np.sqrt(n))
def analyse(dims, spread):
    n = sum(dims); N = len(dims); B = decomposition(dims, spread); Bi = np.linalg.inv(B)
    cut = np.concatenate([[0], np.cumsum(dims)])
    Q = max(np.linalg.norm(B[:, :c]@Bi[:c], 2)**2 for c in cut[1:-1]); rho = np.sqrt(1-1/Q); beta = 2/np.pi*np.arccos(Q**-.5)
    # Step 1: corner norms
    cor = 0
    for c in cut[1:-1]:
        E = orth(B[:, :c]); F = orth(B[:, c:]); cor = max(cor, np.linalg.norm(E.conj().T@F, 2))
    # Step 2: domain blocks D_j = F_j - F_{j+1}, range blocks R_i = E_{i+1} - E_i
    R = np.zeros((n, 0)); Rb = []
    for i in range(N):
        A = B[:, cut[i]:cut[i+1]]; A = A-R@(R.conj().T@A); A = A-R@(R.conj().T@A); q = orth(A); Rb.append(q); R = np.hstack([R, q])
    D = np.zeros((n, 0)); Db = [None]*N
    for j in reversed(range(N)):
        A = B[:, cut[j]:cut[j+1]]; A = A-D@(D.conj().T@A); A = A-D@(D.conj().T@A); q = orth(A); Db[j] = q; D = np.hstack([q, D])
    X = cp.Variable((n, n), complex=True); cons = []
    for i in range(N):
        for j in range(i+1, N):
            cons.append(X[cut[i]:cut[i+1], cut[j]:cut[j+1]] == Rb[i].conj().T@Db[j])
    pr = cp.Problem(cp.Minimize(cp.sigma_max(X)), cons); pr.solve(solver=cp.CLARABEL)
    Xop = np.hstack(Rb)@X.value@np.hstack(Db).conj().T
    T = np.eye(n)-Xop                                  # tau(a,b) = <T a, b>
    tau = B.conj().T@T@B                               # tau[k,l] = tau(x_l, x_k)
    low = max(np.abs(tau[cut[k]:cut[k+1], cut[l]:cut[l+1]]).max() for l in range(N) for k in range(l))
    blk = np.repeat(np.arange(N), dims); worst = 0; ang = 0
    for _ in range(2000):
        c = (rng.normal(size=n)+1j*rng.normal(size=n))*np.exp(rng.normal(size=n))
        t = np.conj(c)[:, None]*tau*c[None]; P = np.array([[t[np.ix_(blk == k, blk == l)].sum() for l in range(N)] for k in range(N)])
        z = np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random()) if rng.random() < .5 else rng.random()
        ph = sum(z**(k-l)*P[k, l] for k in range(N) for l in range(k+1)); ph0 = np.trace(P)
        worst = max(worst, abs(ph)/abs(ph0)*((1-abs(z))/(1+abs(z)))**beta); ang = max(ang, abs(np.angle(ph))/(np.pi*beta/2))
    # best constant in ||sum x_k||^2 <= K sum ||x_k||^2
    G = B.conj().T@B; Dg = np.zeros_like(G)
    for k in range(N): Dg[cut[k]:cut[k+1], cut[k]:cut[k+1]] = G[cut[k]:cut[k+1], cut[k]:cut[k+1]]
    from scipy.linalg import eigh
    K = eigh(G, Dg, eigvals_only=True)[-1]; CQ = 2*np.e*2**beta*(1+rho)/(1-rho)
    return Q, beta, cor/rho, pr.value/rho, low, ang, worst, K, CQ*N**beta
print("random decompositions: Q, beta, max corner/rho (=1), min ||X||/rho (=1), wrong-side entries, arg/(pi beta/2)<=1, growth ratio<=1, K, bound")
for dims, sp in (((1,1,1,1), .5), ((2,1,3), .4), ((2,2,2,2), .5), ((1,2,1,2,1), .8), ((3,3), 1.5), ((1,)*7, .6), ((2,)*5, .3)):
    print(dims, sp, " ".join("%.6g" % v for v in analyse(dims, sp)), flush=True)

def Kstar(N, rho):
    G = cp.Variable((N, N), PSD=True); cons = [cp.trace(G) == 1]
    for m in range(1, N):          # |<a,b>| <= rho||a|| ||b||  <=>  [[rho A, B],[B^*, rho C]] >= 0
        A, B, C = G[:m, :m], G[:m, m:], G[m:, m:]
        cons.append(cp.bmat([[rho*A, B], [B.T, rho*C]]) >> 0)
    pr = cp.Problem(cp.Maximize(cp.sum(G)), cons); pr.solve(solver=cp.CLARABEL); return pr.value
print("extremal K*(N): N, K*, local exponent log K*(2N)/K*(N) / log 2, beta")
for rho in (0.1, 0.3, 0.5, 0.8, 0.95):
    prev = None; beta = 2/np.pi*np.arcsin(rho)
    for N in (2, 4, 8, 16):
        v = Kstar(N, rho); print(f" rho={rho} N={N} K*={v:.5f} K*/N^beta={v/N**beta:.4f}"+(f" local exponent {np.log2(v/prev):.4f}" if prev else "")+f" beta={beta:.4f} (doubling exponent log2(1+rho)={np.log2(1+rho):.4f})", flush=True); prev = v
