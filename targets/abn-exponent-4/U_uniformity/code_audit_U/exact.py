# Curated by Paata Ivanisvili
# Own program: delta(S,Sigma) = 1-||P_S P_Sigma||^2 for finite unions in high precision (Gauss-Legendre nodes on both sets, kernel exp(-2 pi i x xi), inverse iteration).
from flint import arb, acb, acb_mat, arb_mat, ctx
import math, functools
ctx.prec = 180
@ functools.lru_cache(None)
def gl(n): return [arb.legendre_p_root(n, k, weight=True) for k in range(n)]
def nodes(I, H):
    X = []
    for a, b in I:
        L = b-a; n = int(1.15*math.pi*L*H/2+24+6*math.sqrt(L*H)); a, b = arb(a), arb(b)
        for x, w in gl(n): X.append(((a+b)/2+(b-a)/2*x, ((b-a)/2*w).sqrt()))
    return X
def hull(I): return max(b for a, b in I)-min(a for a, b in I)
def delta(S, Sig, it=20, bl=6):                      # block inverse iteration (6 vectors) with Rayleigh-Ritz: also correct if the smallest eigenvalues are close
    import numpy as np
    X, Y = nodes(S, hull(Sig)), nodes(Sig, hull(S))
    if len(X) > len(Y): X, Y = Y, X
    n, m = len(X), len(Y); two = arb.pi()*2; K = acb_mat(n, m, [acb(0, -two*x*y).exp()*(u*v) for x, u in X for y, v in Y]); G = K*K.conjugate().transpose(); A = acb_mat(n, n, [((acb(1) if i == j else acb(0))-G[i, j]).mid() for i in range(n) for j in range(n)]); B = A.inv(); B = acb_mat(n, n, [z.mid() for z in B.entries()]); bl = min(bl, n)
    V = [[acb(1+math.cos(3.7*i+1+2.1*c*i), math.sin(2.3*i+c)) for i in range(n)] for c in range(bl)]
    def orth(V):
        Q = []
        for v in V:
            for _ in range(2):
                for q in Q: a = sum((x.conjugate()*y for x, y in zip(q, v)), acb(0)).mid(); v = [(y-a*x).mid() for x, y in zip(q, v)]
            s = sum((abs(z)**2 for z in v), arb(0)).sqrt().mid(); Q.append([(z/s).mid() for z in v])
        return Q
    for k in range(it): Q = orth(V); M = B*acb_mat(n, bl, [Q[c][i] for i in range(n) for c in range(bl)]); V = [[M[i, c].mid() for i in range(n)] for c in range(bl)]
    H = [[sum((Q[a][i].conjugate()*V[c][i] for i in range(n)), acb(0)) for c in range(bl)] for a in range(bl)]; sc = max(abs(H[a][c]) for a in range(bl) for c in range(bl)).mid(); Hn = np.array([[complex(float((H[a][c]/sc).real), float((H[a][c]/sc).imag)) for c in range(bl)] for a in range(bl)]); return float(1/(sc*float(np.linalg.eigvalsh((Hn+Hn.conj().T)/2).max())))
if __name__ == '__main__':
    import time
    for T in (4, 9, 16):
        t0 = time.time(); r = T**.5; d = delta([(0, r)], [(0, r)]); c = math.pi*T/2; print(f'interval, T={T}: delta = {d:.6e}, asymptotic 4 sqrt(pi c) e^(-2c) = {4*math.sqrt(math.pi*c)*math.exp(-2*c):.6e}, {time.time()-t0:.1f} s')
    S = [(0, .7), (1.0, 2.1), (2.15, 2.6)]; Q = [(0, 1.1), (1.5, 1.6), (1.9, 3.0)]; print('symmetry:', delta(S, Q), delta(Q, S), delta(S, [(a+5, b+5) for a, b in Q]))
