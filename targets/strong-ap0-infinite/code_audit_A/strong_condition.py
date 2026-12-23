# Curated by Paata Ivanisvili
# Independent checks of Theorem 3(a) (hostile audit A).  Random dyadic matrix weights, strongly non-doubling ones included.
#  * C  = strong (A_{2,0}) constant (maximisation over y of the ratio, many starts)
#  * (7.1): ||P_m f|| <= C ||f|| + C C_3^{1/2} D(f - P_m f)^{1/2}, tested through  P*MP <= (1+l)C^2 M + (1+1/l)C^2C_3 R*DR for all l>0
#  * |||P_m|||^2 <= (1+eta) C^2 in the norm |||f|||^2 = ||f||_W^2 + M^2 D(f), M^2 = (1+1/eta) C^2 C_3
#  * Theorem 1(i): quotient distances;  Theorem 1(iv): max(C_a,C_b) <= C_{pq} <= C_a C_b  (p = 2)
import numpy as np
from scipy.linalg import eigh, expm
from scipy.optimize import minimize
rng = np.random.default_rng(77)
def weight(d, L, kind):
    M = 2**L
    if kind == 'mult':                       # multiplicative cascade
        A = np.array([np.eye(d)]*M)
        for k in range(L):
            s = 2**(L-k)
            for i in range(2**k):
                X = rng.normal(size=(d, d))*.6
                A[i*s:i*s+s//2] = expm(X)@A[i*s:i*s+s//2]; A[i*s+s//2:(i+1)*s] = expm(-X+.4*rng.normal(size=(d, d)))@A[i*s+s//2:(i+1)*s]
        return np.einsum('tki,tkj->tij', A, A)
    if kind == 'rot':                        # rapidly rotating, large eccentricity
        W = []
        for t in range(M):
            Q, _ = np.linalg.qr(rng.normal(size=(d, d))); W.append(Q@np.diag(np.exp(rng.uniform(-3, 3, d)))@Q.T)
        return np.array(W)
    if kind == 'spike':                      # non-doubling: one cell carries a huge mass in a random direction
        W = np.array([np.eye(d)]*M); v = rng.normal(size=d); W[rng.integers(M)] += 400*np.outer(v, v); w = rng.normal(size=d)
        for t in rng.integers(M, size=2): W[t] = np.linalg.inv(np.eye(d)+30*np.outer(w, w))
        return W
def haar(L):
    M = 2**L; H = []; I = []
    for m in range(L):
        s = 2**(L-m)
        for i in range(2**m):
            h = np.zeros(M); h[i*s:i*s+s//2] = -1; h[i*s+s//2:(i+1)*s] = 1; H.append(h*2**(m/2)); I.append((m, i))
    return np.array(H), I
def cells(L):
    for m in range(L+1):
        s = 2**(L-m)
        for i in range(2**m): yield m, i, slice(i*s, (i+1)*s)
def strong(W):
    L = int(np.log2(len(W))); Wi = np.linalg.inv(W); d = W.shape[1]; C = 1; q = 0
    for m, i, sl in cells(L):
        A = np.linalg.inv(W[sl].mean(0)); V = Wi[sl]
        f = lambda y: -(0.5*np.mean(np.log(np.einsum('i,tij,j->t', y, V, y)))-0.5*np.log(y@A@y))
        b = min(minimize(f, rng.normal(size=d)).fun for _ in range(5)); C = max(C, np.exp(-b))
        # quotient form for G = y^perp and for random G of codimension 1 and 2 (d>=3)
        for cod in range(1, d+1):
            Y = rng.normal(size=(d, cod))    # G = Y^perp, distance^2 of x to G in the norm (Bz,z) = (Y^T x)^T (Y^T B^{-1} Y)^{-1} (Y^T x)
            x = rng.normal(size=d); a = Y.T@x
            d0 = a@np.linalg.solve(Y.T@A@Y, a); dt = [a@np.linalg.solve(Y.T@v@Y, a) for v in V]
            q = max(q, np.sqrt(d0)/np.exp(.5*np.mean(np.log(dt))))
    return C, q
print(" kind d L |   C (rho)  C (rho*)  A2^(1/2)  quotient ratio | C_3 | sup (7.1) ratio | |||P|||^2/((1+eta)C^2) | K_N  (bound of the text)")
for kind, d, L in (('mult', 2, 4), ('mult', 3, 4), ('rot', 2, 4), ('rot', 3, 4), ('spike', 2, 5), ('spike', 3, 4)):
    W = weight(d, L, kind); Wi = np.linalg.inv(W); M = 2**L; H, I = haar(L); n = len(I)
    Ca, qa = strong(W); Cb, _ = strong(Wi)
    A2 = max(np.sqrt(np.linalg.eigvals(W[sl].mean(0)@Wi[sl].mean(0)).real.max()) for m, i, sl in cells(L))
    C3 = 1
    for _ in range(400):
        y = rng.normal(size=d); u = 1/np.einsum('i,tij,j->t', y, Wi, y)
        Mu = (H*u)@H.T/M; Du = np.diag([u[i*2**(L-m):(i+1)*2**(L-m)].mean() for m, i in I]); C3 = max(C3, eigh(Mu, Du, eigvals_only=True)[-1])
    MW = np.einsum('at,bt,tij->aibj', H, H, W, optimize=True).reshape(n*d, n*d)/M; D = np.zeros_like(MW)
    for a, (m, i) in enumerate(I): D[a*d:(a+1)*d, a*d:(a+1)*d] = W[i*2**(L-m):(i+1)*2**(L-m)].mean(0)
    r71 = 0; rP = 0
    for m in range(1, L):
        ix = np.repeat([a[0] < m for a in I], d).astype(float); P = np.diag(ix); R = np.eye(n*d)-P
        for lam in np.exp(np.linspace(-7, 7, 29)):
            B = (1+lam)*Ca**2*MW+(1+1/lam)*Ca**2*C3*R@D@R; r71 = max(r71, eigh(P@MW@P, B, eigvals_only=True)[-1])
        for eta in (.01, .1, 1.):
            M2 = (1+1/eta)*Ca**2*C3; N3 = MW+M2*D; rP = max(rP, eigh(P@N3@P, N3, eigvals_only=True)[-1]/((1+eta)*Ca**2))
    K = eigh(MW, D, eigvals_only=True)[-1]
    print(f"{kind:>5} {d} {L} | {Ca:8.4f} {Cb:8.4f} {A2:9.4f}  {qa/Ca:8.4f} | {C3:8.3f} | {r71:.4f} | {rP:.4f} | {K:.4f}; max(Ca,Cb)<=A2^.5<=CaCb: {max(Ca,Cb)<=A2*(1+1e-6)} {A2<=Ca*Cb*(1+1e-6)}", flush=True)
