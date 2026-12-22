import numpy as np
fro2 = lambda a: float(np.sum(np.abs(a)**2))
sym = lambda a: (a + a.T)/2
def Fdirect(A, B, m):
    n = len(A); L = n + 8; G = np.zeros((L*m, L*m)); G0 = np.zeros_like(G)
    for i in range(L):
        a = A[i-4] if 4 <= i < n+4 else np.eye(m); b = B[i-4] if 4 <= i < n+4 else np.zeros((m, m))
        G[i*m:(i+1)*m, i*m:(i+1)*m] = b
        if i+1 < L:
            G[i*m:(i+1)*m, (i+1)*m:(i+2)*m] = a; G[(i+1)*m:(i+2)*m, i*m:(i+1)*m] = a.T
            G0[i*m:(i+1)*m, (i+1)*m:(i+2)*m] = np.eye(m); G0[(i+1)*m:(i+2)*m, i*m:(i+1)*m] = np.eye(m)
    def Phi(X):
        X2 = X@X; return X2@X2@X2/6 - X2@X2/2 - X2
    return np.trace(Phi(G) - Phi(G0)) - 4*sum(np.linalg.slogdet(a)[1] for a in A)
def blocks(G, m):
    L = len(G)//m
    return [G[i*m:(i+1)*m, (i+1)*m:(i+2)*m].copy() for i in range(L-1)], [G[i*m:(i+1)*m, i*m:(i+1)*m].copy() for i in range(L-1)]
def polar(a):
    u, s, vt = np.linalg.svd(a); return u@np.diag(s)@u.T, vt.T@np.diag(s)@vt, u@vt      # L, R, V: a = L V = V R
def symmetrize(A, B):
    m = len(A[0]); U = np.eye(m); As = []; Bs = []
    for a, b in zip(A, B):
        Bs.append(U.T@b@U); L, R, V = polar(a); As.append(U.T@L@U); U = V.T@U
    return As, Bs
def terms_raw(A, B, off):   # definitions of Theorem B; off = parity offset of the index
    m = len(A[0]); I = np.eye(m); L, R, V = zip(*[polar(a) for a in A]); n = len(A); out = []
    Nn = [sym(R[i]@L[i+1])*1. - I for i in range(n-1)]
    mu = [(-1)**(i+off+1)*(B[i]@A[i]+A[i]@B[i+1]) for i in range(n-1)]
    for i in range(2, n-2):
        a = V[i]@Nn[i]@V[i].T; b = V[i-1].T@Nn[i-2]@V[i-1]
        X = 2*I-R[i-1]@R[i-1]-L[i]@L[i]-B[i]@B[i]-a-b; Y = a-b; Z = V[i]@V[i+1]@mu[i+1].T-mu[i]; S = (R[i-1]-L[i])@(R[i-1]-L[i])+B[i]@B[i]
        out.append((fro2(X), fro2(Y), fro2(Z), np.trace(S@S@S)))
    return np.array(out)
def terms_sym(A, B, off):   # definitions of Section 1 for symmetric A_i
    m = len(A[0]); I = np.eye(m); n = len(A); out = []; h = [sym(A[i]@A[i+1])-I for i in range(n-1)]
    mu = [(-1)**(i+off+1)*(B[i]@A[i]+A[i]@B[i+1]) for i in range(n-1)]
    for i in range(2, n-2):
        k = 2*I-A[i-1]@A[i-1]-A[i]@A[i]-B[i]@B[i]; S = (A[i-1]-A[i])@(A[i-1]-A[i])+B[i]@B[i]
        out.append((fro2(k-h[i]-h[i-2]), fro2(h[i]-h[i-2]), fro2(mu[i+1].T-mu[i]), np.trace(S@S@S)))
    return np.array(out)
