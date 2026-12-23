# Curated by Paata Ivanisvili
# Third reading: the counterexample of blind_reconstruction_A2.md, Section 2.2, in rational arithmetic with v from the constraints (own code).  K = {2,3}, masses 190 at e^{+-i psi}, cos psi = 1/20.  Also the family of Section 2.3 (floating point).
from fractions import Fraction as F
import mpmath as mp
def run(M, ka, tau=None):
    c = [F(1), ka]; [c.append(2*ka*c[-1]-c[-2]) for _ in range(2)]                                     # cos(q psi), q <= 3
    d = [F(1)]
    for k in range(1, 4): d.append(-F(2, k)*sum(q*M*c[q]*d[k-q] for q in range(1, k+1)))
    G = [[sum(d[a-i]*d[b-i] for i in range(1, min(a, b)+1)) for b in (2, 3)] for a in (2, 3)]; D = G[0][0]*G[1][1]-G[0][1]**2; r = (-d[2], -d[3]); y = ((r[0]*G[1][1]-r[1]*G[0][1])/D, (G[0][0]*r[1]-G[0][1]*r[0])/D)
    v = [F(1)]+[sum(y[j]*d[k-i] for j, k in enumerate((2, 3)) if k >= i) for i in (1, 2, 3)]; assert all(sum(d[k-i]*v[i] for i in range(k+1)) == 0 for k in (2, 3))
    n2 = sum(t*t for t in v); w = sum(v[i]*v[j]*c[abs(i-j)] for i in range(4) for j in range(4)); one = sum(v)**2
    if tau is None: return n2, w
    E = [F(1), 2*tau, 2*tau+2*tau*tau]; return n2, w, sum(e*e for e in E), sum(E)**2, one
n2, w, D2, L2, one = run(F(380), F(1, 20), F(8515, 100)); print('|v|_2^2 = %.6f, |v|^2 at both atoms = %.6f; D(85.15,2)^2 = %.6f > |v|_2^2: %s; (E0+E1+E2)(85.15)^2 = %.6f < |v|^2 at the atoms: %s; |v(1)|^2 = %.1f; D(380,2)^2 = %.4g' % (n2, w, D2, D2 > n2, L2, w > L2, one, 1+4*380**2+(2*380+2*380**2)**2))
mp.mp.dps = 40
for M in (10**3, 10**4, 10**6, 10**8):
    for r in (1,):
        ka = mp.sqrt((1-r/mp.sqrt(M))/M); n2, w = run(mp.mpf(M), ka) if False else (None, None)
        c = [mp.mpf(1), ka]; [c.append(2*ka*c[-1]-c[-2]) for _ in range(2)]; d = [mp.mpf(1)]
        for k in range(1, 4): d.append(-mp.mpf(2)/k*sum(q*M*c[q]*d[k-q] for q in range(1, k+1)))
        G = mp.matrix(2, 2); b = mp.matrix([-d[2], -d[3]])
        for a in (2, 3):
            for e in (2, 3): G[a-2, e-2] = sum(d[a-i]*d[e-i] for i in range(1, min(a, e)+1))
        y = mp.lu_solve(G, b); v = [mp.mpf(1)]+[sum(y[j]*d[k-i] for j, k in enumerate((2, 3)) if k >= i) for i in (1, 2, 3)]; n2 = sum(t*t for t in v); w = sum(v[i]*v[j]*c[abs(i-j)] for i in range(4) for j in range(4)); t = mp.findroot(lambda s: 1+4*s*s+(2*s+2*s*s)**2-n2, mp.sqrt(mp.sqrt(n2)/2)); ps = (1+4*t+2*t*t)**2
        print('family r = 1, M = %g: (|v|^2-n2)/(Psi_2-n2) = %s, divided by M^(1/4): %s' % (M, mp.nstr((w-n2)/(ps-n2), 6), mp.nstr((w-n2)/(ps-n2)/mp.mpf(M)**.25, 5)))
