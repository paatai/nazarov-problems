# Curated by Paata Ivanisvili
# Independent checks of Theorem 4 (hostile audit A).  G is computed by quadrature from the weight |cot(s/2)|^beta (no recursion),
# the weight W is built cell by cell, all averages are taken from the definition.  Floating point, evidence only.
import numpy as np
from scipy.linalg import eigh, toeplitz, sqrtm
from scipy.integrate import quad
def gram(beta, N):
    # g_n = (1/pi) int_0^pi cot(s/2)^beta cos(n s) ds ; substitute s = pi u^(1/(1-beta)) near 0 and split at pi/2
    out = []
    for n in range(N):
        a = 1/(1-beta)
        f1 = lambda u: (np.tan(u**a*np.pi/4)/(u**a))**(-beta)*np.cos(n*u**a*np.pi/2)*a*(np.pi/2)*u**(a-1)*u**(-a*beta) if u > 0 else 0.
        f2 = lambda s: np.tan((np.pi-s)/2)**beta*np.cos(n*s)
        out.append((quad(f1, 0, 1, limit=400)[0]+quad(f2, np.pi/2, np.pi, limit=400)[0])/np.pi)
    return toeplitz(out)
def rad(N):
    M = 2**N; return np.array([[1. if (t >> (N-1-k)) & 1 else -1. for k in range(N)] for t in range(M)])
def haar(L):
    M = 2**L; H = []; I = []
    for m in range(L):
        s = 2**(L-m)
        for i in range(2**m):
            h = np.zeros(M); h[i*s:i*s+s//2] = -1; h[i*s+s//2:(i+1)*s] = 1; H.append(h*2**(m/2)); I.append((m, i))
    return np.array(H), I
def a2(W):
    L = int(np.log2(len(W))); Wi = np.linalg.inv(W); best = 0
    for m in range(L+1):
        s = 2**(L-m)
        for i in range(2**m):
            A = W[i*s:(i+1)*s].mean(0); B = Wi[i*s:(i+1)*s].mean(0); best = max(best, np.linalg.eigvals(A@B).real.max())
    return best
def growth(W, N):
    """K_N(W) and ||T_sigma||, sigma_I=(-1)^{gen I} for gen(I)<N, 0 otherwise, on L^2(W); W given on 2^L cells"""
    L = int(np.log2(len(W))); d = W.shape[1]; H, I = haar(L); M = 2**L
    sel = [a for a, (m, i) in enumerate(I) if m < N]; Hs = H[sel]; n = len(sel)
    MW = np.einsum('at,bt,tij->aibj', Hs, Hs, W, optimize=True).reshape(n*d, n*d)/M
    D = np.zeros_like(MW)
    for a, b in enumerate(sel):
        m, i = I[b]; s = 2**(L-m); D[a*d:(a+1)*d, a*d:(a+1)*d] = W[i*s:(i+1)*s].mean(0)
    K = eigh(MW, D, eigvals_only=True)[-1]
    sg = np.repeat([(-1)**I[b][0] for b in sel], d).astype(float)
    T = np.sqrt(eigh(sg[:, None]*MW*sg[None], MW, eigvals_only=True)[-1])   # norm on the span of the Haar functions of gen < N
    # exact norm of T_sigma on all of L^2(W): f -> coefficients on the first N generations; use the Gram matrix of W^{-1}
    Wi = np.linalg.inv(W); MWi = np.einsum('at,bt,tij->aibj', Hs, Hs, Wi, optimize=True).reshape(n*d, n*d)/M
    Tfull = np.sqrt(np.linalg.eigvals((sg[:, None]*MW*sg[None])@MWi).real.max())
    return K, T, Tfull
print("beta   N   A2 (all dyadic)   Q        K_N    ||G||/g0  (2/pi^2)N^b | alt mult on span, full norm, N^b/pi | C_Q N^b, Q^.5 C_Q N^b")
for beta in (0.2, 0.5, 0.8):
    Q = 1/np.cos(np.pi*beta/2)**2; rho = np.sqrt(1-1/Q); CQ = 2*np.e*2**beta*(1+rho)/(1-rho)
    for N in (2, 3, 5):
        G = gram(beta, N); r = rad(N); W = r[:, :, None]*G[None]*r[:, None, :]
        K, T, Tf = growth(W, N)
        print(f"{beta:4.1f} {N:3d}   {a2(W):10.6f}   {Q:9.5f}  {K:7.4f}  {np.linalg.eigvalsh(G)[-1]/G[0,0]:7.4f}  {2/np.pi**2*N**beta:7.4f} | {T:7.4f} {Tf:7.4f} {N**beta/np.pi:7.4f} | {CQ*N**beta:8.1f} {np.sqrt(Q)*CQ*N**beta:8.1f}", flush=True)
print("one weight on a direct sum (Theorem 4(c)), summands j=1..J, cells of size 2^-(2J)")
for beta, J in ((0.5, 3), (0.8, 3)):
    Q = 1/np.cos(np.pi*beta/2)**2; L = 2*J; M = 2**L; d = J*(J+1)//2; g0 = np.sqrt(Q)
    W = np.tile(g0*np.eye(d), (M, 1, 1)); off = 0
    for j in range(1, J+1):
        G = gram(beta, j); a = M >> j; b = M >> (j-1); r = rad(j); rep = (b-a)//2**j      # I_j=[2^-j,2^(1-j)) cells a..b-1
        for t in range(a, b):
            rr = r[(t-a)//rep]; W[t][off:off+j, off:off+j] = rr[:, None]*G*rr[None]
        off += j
    print(f" beta={beta} J={J} dim={d}: A2 over all dyadic intervals = {a2(W):.6f} <= Q = {Q:.6f};  K_N for N=2..{L}: "+" ".join("%.4f" % growth(W, N)[0] for N in range(2, L+1)), flush=True)
print("Theorem 4(d): (A_{p,q}) for rho_t=|W^{1/2}x| and p != 2, sampled; ratio = <rho*>_{I,q}(y)/<rho>*_{I,p}(y) with the dual norm computed by optimisation")
from scipy.optimize import minimize
rng = np.random.default_rng(3)
def dualnorm(nu, y):
    best = 0
    for _ in range(4):
        f = lambda x: -np.log(abs(x@y)+1e-300)+np.log(nu(x)); best = max(best, np.exp(-minimize(f, rng.normal(size=len(y))+y, method='BFGS').fun))
    return best
for p in (1.3, 4.0):
    q = p/(p-1)
    for beta in (0.5, 0.8):
        N = 4; G = gram(beta, N); Gi = np.linalg.inv(G); r = rad(N); Q = 1/np.cos(np.pi*beta/2)**2; worst = 0
        for m in range(N):
            cell = r[:2**(N-m)]
            nu = lambda x: np.mean(np.einsum('ti,ij,tj->t', cell*x, G, cell*x)**(p/2))**(1/p)
            for _ in range(8):
                y = rng.normal(size=N); num = np.mean(np.einsum('ti,ij,tj->t', cell*y, Gi, cell*y)**(q/2))**(1/q); worst = max(worst, num/dualnorm(nu, y))
        kap = lambda s: max(1, np.sqrt(2)*(__import__('math').gamma((s+1)/2)/np.sqrt(np.pi))**(1/s))
        print(f" p={p} beta={beta}: sampled ratio {worst:.4f} <= kappa_p kappa_q Q^(1/2) = {kap(p)*kap(q)*np.sqrt(Q):.4f}", flush=True)
