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
def delta(S, Sig, it=7):
    X, Y = nodes(S, hull(Sig)), nodes(Sig, hull(S)); 
    if len(X) > len(Y): X, Y = Y, X
    n, m = len(X), len(Y); two = arb.pi()*2; K = acb_mat(n, m, [acb(0, -two*x*y).exp()*(u*v) for x, u in X for y, v in Y]); G = K*K.conjugate().transpose(); A = acb_mat(n, n, [(acb(1) if i == j else acb(0))-G[i, j] for i in range(n) for j in range(n)]); A = acb_mat(n, n, [z.mid() for z in A.entries()]); B = A.inv(); B = acb_mat(n, n, [z.mid() for z in B.entries()])
    v = acb_mat(n, 1, [acb(1+math.cos(3.7*i+1), math.sin(2.3*i)) for i in range(n)]); lam = None
    for _ in range(it): w = B*v; s = sum((abs(z)**2 for z in w.entries()), arb(0)).sqrt().mid(); v = acb_mat(n, 1, [(z/s).mid() for z in w.entries()]); lam = 1/s
    return float(lam)
if __name__ == '__main__':
    import time
    for T in (4, 9, 16):
        t0 = time.time(); r = T**.5; d = delta([(0, r)], [(0, r)]); c = math.pi*T/2; print(f'interval, T={T}: delta = {d:.6e}, asymptotic 4 sqrt(pi c) e^(-2c) = {4*math.sqrt(math.pi*c)*math.exp(-2*c):.6e}, {time.time()-t0:.1f} s')
    S = [(0, .7), (1.0, 2.1), (2.15, 2.6)]; Q = [(0, 1.1), (1.5, 1.6), (1.9, 3.0)]; print('symmetry:', delta(S, Q), delta(Q, S), delta(S, [(a+5, b+5) for a, b in Q]))
