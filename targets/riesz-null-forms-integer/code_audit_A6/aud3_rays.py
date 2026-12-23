"""Second proof of P(X_l,e) > 0 for l >= 60, without the multiplier (X'+e+c)^k: put X = X_60+X', e = X t (t >= 0).  Then
P(X,Xt) = sum_k X'^k c_k(t), and all c_k are positive on [0,oo) (Bernstein subdivision).  This holds for all real X >= X_60."""
import time
from lib6 import *
for f in forms6():
    t0 = time.time(); H = (f['s']+1)//2; x0 = q(Xl(60, f['d']))
    t = {tuple(map(int, m)): c for m, c in calP(f['beta'], H, f['K'], f['d']).terms()}
    M = max(i+j for i, j in t); pm = [fmpq_poly([t.get((m-j, j), fmpq(0)) for j in range(m+1)]) for m in range(M+1)]
    worst = 0
    for k in range(M+1):
        ck = fmpq_poly([0])
        for m in range(k, M+1): ck += pm[m]*(comb(m, k)*x0**(m-k))
        r = positive(ck); assert r is not None, (f['s'], k); worst = max(worst, r)
    print('s=%d: total degree %d; all %d polynomials c_k(t) positive on [0,oo) (depth %d)  [%.1f s]' % (f['s'], M, M+1, worst, time.time()-t0), flush=True)
