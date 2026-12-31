"""Curated by Paata Ivanisvili
Independent numerical test (no proof) of the claim of Step 2, A(S,T) <= A(S_1,T) + .471 f_2, and of the Theorem.
delta(S,tT) = smallest eigenvalue of I-K_t on L^2(S), Nystroem with Gauss-Legendre nodes, high precision (flint).
Growth rate = [log 1/delta(t2) - log 1/delta(t1)]/(2 pi (t2-t1)), compared with the same number for (S_1,T)."""
import sys, time
import numpy as np
from flint import arb, acb, arb_mat, acb_mat, ctx, arb_poly
ctx.dps = 90

def gl(n):
    # Gauss-Legendre nodes and weights on [-1,1]
    xs, ws = [], []
    for k in range(n):
        x, w = arb.legendre_p_root(n, k, weight=True)
        xs.append(x); ws.append(w)
    return xs, ws

_c = {}
def nodes(S, dens):
    X, W = [], []
    for a, b in S:
        L = b-a
        n = int(dens*float(L))+24
        if n not in _c: _c[n] = gl(n)
        xs, ws = _c[n]
        for x, w in zip(xs, ws):
            X.append((a+b)/2+x*(b-a)/2); W.append(w*(b-a)/2)
    return X, W

def loginvdelta(S, T, t, dens):
    X, W = nodes(S, dens)
    n = len(X)
    pi = arb.pi()
    sw = [w.sqrt() for w in W]
    M = acb_mat(n, n)
    for i in range(n):
        for j in range(i, n):
            d = X[i]-X[j]
            v = acb(0)
            for a, b in T:
                l = (b-a)*t; c = (a+b)/2*t
                if i == j: s = l
                else: s = (pi*l*d).sin()/(pi*d)
                ang = 2*pi*c*d
                v += acb(s*ang.cos(), s*ang.sin())
            v = v*sw[i]*sw[j]
            M[i, j] = -v
            if i != j: M[j, i] = -v.conjugate()
            else: M[i, i] = 1-v
    # inverse iteration
    M = M.mid()
    y = acb_mat(n, 1, [acb(1+0.3*np.cos(3.7*i), 0.2*np.sin(1.3*i)) for i in range(n)])
    lam = None
    inv = M.inv(nonstop=True).mid()
    for it in range(30):
        z = (inv*y).mid()
        nz = sum((abs(z[i, 0])**2 for i in range(n)), arb(0)).sqrt()
        ny = sum((abs(y[i, 0])**2 for i in range(n)), arb(0)).sqrt()
        q = nz/ny
        y = (z*(1/nz)).mid()
        if lam is not None and abs(float((q/lam).mid())-1) < 1e-8: lam = q; break
        lam = q
    return float(lam.log().mid())

def rate(S, T, t1, t2, dens):
    a = loginvdelta(S, T, t1, dens); b = loginvdelta(S, T, t2, dens)
    return (b-a)/(2*np.pi*(t2-t1)), a, b

A = lambda *v: [(arb(str(a)), arb(str(b))) for a, b in v]
if __name__ == '__main__':
    K = (-0.5, 0.5)
    t1, t2, dens = 8, 16, 60
    t0 = time.time()
    r0, a, b = rate(A(K), A(K), t1, t2, dens)
    print('K,K: rate %.4f (limit .5) logs %.2f %.2f  %.1fs' % (r0, a, b, time.time()-t0), flush=True)
    for (S, T, f) in [
        (A(K, (0.75, 0.95)), A(K), .2),
        (A(K, (0.75, 0.95)), A(K, (0.75, 0.95)), .2),
        (A(K, (0.75, 0.95)), A(K, (0.8, 1.0)), .2),
        (A(K, (0.80, 0.90)), A(K, (0.80, 0.90)), .1),
        (A(K, (1.3, 1.5)), A(K, (1.3, 1.5)), .2),
        (A(K, (0.75, 0.95)), A((-0.95, -0.75), K), .2),
        (A(K, (0.75, 0.95)), A((-0.95, -0.75), K, (0.75, 0.95)), .2),
    ]:
        r1, _, _ = rate(S, T, t1, t2, dens)
        rb, _, _ = rate(S[:1], T, t1, t2, dens)
        st = float(sum((b-a for a, b in S), arb(0)).mid()); tt = float(sum((b-a for a, b in T), arb(0)).mid())
        print('S', [(float(a), float(b)) for a, b in S], 'T', [(float(a), float(b)) for a, b in T],
              'rate(S,T) %.4f rate(K,T) %.4f diff/f %.3f (claim <= .471)  |S||T|/2 %.4f  excess to K,K %.4f' % (r1, rb, (r1-rb)/f, st*tt/2, r1-r0+.5), '%.0fs' % (time.time()-t0), flush=True)
