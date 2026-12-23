# Curated by Paata Ivanisvili
# Audit of version 2, numerical checks for the new Section 8 (evidence only).  Uses functions of check_circle.py and check_line.py in this folder.
import numpy as np, sympy as sp, mpmath as mp, os
from numpy.polynomial import polynomial as Po
here = os.path.dirname(os.path.abspath(__file__)); circ = {}; exec(open(os.path.join(here, 'check_circle.py')).read().split("W = weight([0.7, -1.1]")[0], circ); line = {}; exec(open(os.path.join(here, 'check_line.py')).read().split("def HA")[0], line)
h, weight, Wv, kappa4, phi_c = circ['h'], circ['weight'], circ['Wv'], circ['kappa4'], line['phi_c']; LD = np.longdouble
# Proposition 8.1: the limit k_6+16(v^2+v), k_6 = 4
W = weight([np.pi/4, -np.pi/4], [3, 3]); M = max(W); n = np.arange(8); mean = lambda al: np.mean([h([al[(k+i) % 8] for i in range(M+1)], W) for k in range(8)])
print('Prop. 8.1: W(3pi/4) = %.6f, W(-3pi/4) = %.6f, kappa_4 at the quadruple with tau: %.6f' % (Wv(W, 3*np.pi/4), Wv(W, -3*np.pi/4), kappa4(W, 3*np.pi/4, -np.pi/4, np.pi/4+1e-9, np.pi/4-1e-9)))
for v in (0, -0.5, -1, 1): print('   v = %4.1f: mean/t^6 for t = 0.08, 0.04, 0.02: %s;  4+16(v^2+v) = %.1f' % (v, ' '.join('%.4f' % (mean(2*t*np.cos(np.pi*n/4)+2*t**3*v*np.cos(3*np.pi*n/4))/t**6) for t in (0.08, 0.04, 0.02)), 4+16*(v*v+v)))
# Lemma 8.6, (8.8): Taylor coefficients g_ij of g_2 at omega_1+omega_2 in pi Z; must vanish for i<m_1, j<m_2.  g_2 from (6.1): s(p3) g_2 = -(A(p1)s(p1)G2(p2,p3)+A(p2)s(p2)G2(p1,p3)), both parities
mp.mp.dps = 30; pi = mp.pi; s = lambda p: mp.expj(-p)-mp.expj(-3*p)
G2 = lambda p, q, k: -mp.expj(-2*(p+q))*((1+mp.cos(p))*(1+mp.cos(q)) if k == 0 else (1-mp.cos(p))*(1-mp.cos(q)))/2
def g2(p1, p2, k, zs):
    A = lambda p: mp.fprod((2*mp.cos(p)-2*mp.cos(t))**(2*m) for t, m in zs); p3 = k*pi-p1-p2; return -(A(p1)*s(p1)*G2(p2, p3, k)+A(p2)*s(p2)*G2(p1, p3, k))/s(p3)
for zs, o1, o2, m1, m2 in (([(pi/3, 3)], pi/3, -pi/3, 3, 3), ([(pi/5, 3), (4*pi/5, 1)], pi/5, 4*pi/5, 3, 1), ([(pi/7, 2), (6*pi/7, 4)], pi/7, 6*pi/7, 2, 4), ([(pi/2, 3)], pi/2, pi/2, 3, 3)):
    for k in (0, 1):
        N = 16; r, q = mp.mpf('0.11'), mp.mpf('0.07'); V = [[g2(o1+r*mp.expjpi(mp.mpf(2)*a/N), o2+q*mp.expjpi(mp.mpf(2)*b/N), k, zs) for b in range(N)] for a in range(N)]
        c = lambda i, j: abs(sum(V[a][b]*mp.expjpi(-mp.mpf(2)*(a*i+b*j)/N) for a in range(N) for b in range(N)))/N**2/r**i/q**j; top = max(c(i, j) for i in range(8) for j in range(8) if i >= m1 or j >= m2)
        print('Lemma 8.6: omegas (%.4f, %.4f), m = (%d,%d), sum = %d*pi: max|g_ij|, i<m1, j<m2: %s; largest other coefficient with i,j<8: %s' % (o1, o2, m1, m2, k, mp.nstr(max(c(i, j) for i in range(m1) for j in range(m2)), 3), mp.nstr(top, 3)))
# Theorem 6: x = y+B_R(x), y = 2Re(a e^{i th j}), a slow and small (L^{1-m} << a << 1/L); H_A(x) against |Delta^m a|^2+|a|_6^6 for R of different orders
def Hband(x, A):
    Phi, c = phi_c(A); Phi = [LD(v) for v in Phi]; pad = len(Phi)+3; x = np.append(x, LD(0)) if len(x) % 2 else x; N = len(x)//2; n = N+2*pad; Q = np.zeros(n, LD); Q[pad:pad+N] = x[1::2]; P = np.ones(n+1, LD); P[pad:pad+N] = 1+x[0::2]/2
    def dg(Q, P):
        D = {0: np.full(n, Phi[-1], LD)}
        for a in Phi[-2::-1]:
            R = {}
            for o, v in D.items():
                for d in (0, 1, -1):
                    j = np.arange(n)+o; ok = (j >= 0) & (j < n) & (j+d >= 0) & (j+d < n); t = np.zeros(n, LD); jj = j[ok]; t[ok] = v[ok]*(Q[jj] if d == 0 else (P[jj+1] if d == 1 else P[jj])); R[o+d] = R.get(o+d, np.zeros(n, LD))+t
            R[0] = R[0]+a; D = R
        return D[0]
    return (dg(Q, P)-dg(np.zeros(n, LD), np.ones(n+1, LD))).sum()-LD(c)*np.sum(np.log(P[1:n]))
def hermite_R(th, order):
    p = sp.symbols('p'); f = 1/(sp.exp(-sp.I*p)-sp.exp(-3*sp.I*p)); rows, rhs = [], []
    for e in (1, -1):
        for d in range(order): rows.append([(1j*k)**d*np.exp(1j*k*e*th) for k in range(2*order)]); rhs.append(complex(sp.N(sp.diff(f, p, d).subs(p, e*th), 30)))
    return np.linalg.solve(np.array(rows), np.array(rhs)).real.astype(LD)
def BR(x, rho):
    X = np.concatenate([np.zeros(6, LD), x, np.zeros(len(rho)+8, LD)]); u = lambda j: sum(r*X[np.clip(j+k+6, 0, len(X)-1)] for k, r in enumerate(rho)); j = np.arange(len(x)); a, b = u(j-2), u(j-1)+u(j-3); return np.where(j % 2 == 0, -a**2-b**2/4, -a*b)
def ratio(A, th, m, rho, lam, L, eps):
    n = 2*(int(9*L)//2); j = np.arange(n); a = LD(eps)*np.exp(-((j-n/2)/LD(L))**2); y = 2*a*np.cos(LD(th)*j+LD(0.4)); x = y.copy()
    for _ in range(80): x = y+lam*BR(x, rho)
    return float(Hband(x, A)/(np.sum(np.diff(a, m)**2)+np.sum(a**6)))
for m, orders, e, c, Ls in ((3, (1, 2), 1.5, 6, (10, 16, 25, 40)), (4, (1, 2), 2.0, 12, (8, 12, 18, 27))):
    for o in orders: print('Theorem 6, zero 2cos(1.1) of multiplicity %d, (8.1) with order %d (needed: %d): H_A/(|D^m a|^2+|a|_6^6) for L = %s: %s' % (2*m, o, (m+1)//2, Ls, ' '.join('%.3g' % ratio(Po.polypow([-2*np.cos(1.1), 1], 2*m), 1.1, m, hermite_R(1.1, o), 1, L, c*L**(-e)) for L in Ls)))
rho = np.array([0, LD(1)/4, 0, -LD(1)/4]); x = np.zeros(60, LD); x[4:50] = 0.1*np.random.default_rng(3).normal(size=46); B = BR(x, rho); P = lambda n: 1+x[2*n]/2; Q = lambda n: x[2*n+1]
print('Corollary 8.2: formula against x-B_R(x), max error %.0e' % max(max(abs(2*(P(n)-1)+((Q(n)-Q(n-1))**2+(P(n+1)-P(n-1))**2)/16-x[2*n]+B[2*n]), abs(Q(n)+(P(n+1)-P(n))*(Q(n+1)-Q(n-1))/8-x[2*n+1]+B[2*n+1])) for n in range(3, 26)))
for lam in (1.0, 0.8, 1.2): print('   A = x^6, quadratic correction times %.1f: the same quotient for L = 10, 16, 25, 40: %s' % (lam, ' '.join('%.3g' % ratio([0, 0, 0, 0, 0, 0, 1.0], np.pi/2, 3, rho, lam, L, 6*L**(-1.5)) for L in (10, 16, 25, 40))))
