# Curated by Paata Ivanisvili
# div_a Z of the field (5.8), by numerical differentiation with 50 digits, against the quadratic form of mat.py; U is a sum of explicit solutions.
import os; CERT = os.environ.get('CERT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code', 'cert_S_1333_1400.txt'))
import numpy as np, random
from mpmath import mp, mpf, sqrt, matrix as mm
from mat import matrix as MM
mp.dps = 50; random.seed(3)
sp, L, m = mpf(259)/100, mpf(11)/100, mpf(154)/100; a = sp-3
D = {'H': [], 'A': [], 'B': [], 'C': []}
for l in open(CERT).read().split('\n')[3:]:
    w = l.split()
    if len(w) == 11: D[w[0]].append([int(v) for v in w[1:]])
def fun(tab, s, r, R):
    d = s-mpf(7)/5; g = (1+R*R)/2; P = p = mpf(0)
    for q, l0, l1, j0, j1, g0, g1, k, c0, c1 in tab:
        f = (c0+c1*(s-mpf('1.3665'))/mpf('.0335'))*mpf(10)**-9*r**((l0+l1*d)/1000)*R**((j0+j1*d)/1000)*g**((g0+g1*d)/2000)*(R*R-1)**k
        if q == 1: P += f
        else: p += f
    return P, p
def Hf(s, r, R): return sum(fun(D['H'], s, r, R))
def sol(z, A):
    def U(q): return sum(Ai*(sum((q[i]-zi[i])**2 for i in range(3))+q[3]**2)**((1-sp)/2) for zi, Ai in zip(z, A))/(sp-1)
    def G(q):
        g = [mpf(0)]*4
        for zi, Ai in zip(z, A):
            v = [q[i]-zi[i] for i in range(3)]+[q[3]]; n = sum(x*x for x in v)**(-(sp+1)/2)*Ai
            for i in range(4): g[i] -= v[i]*n
        return g
    return U, G
def Z(q, s, U, G, c):
    n0 = 1-(sp-s)/2; P = [q[0]-1, q[1], q[2], q[3]]; r = sqrt(sum(x*x for x in P)); R = sqrt(sum(x*x for x in q)); u, g = U(q), G(q); dr = sum(P[i]*g[i] for i in range(4))/r; g2 = sum(x*x for x in g)
    h1 = n0*r**(-s-1)+Hf(s, r, R); h0 = R**(L-s-1)*(n0*(r/R)**(-s-1)+Hf(s, r/R, 1/R)); W = u-c/sqrt(1+r*r)
    A, B, C = (fun(D[k], s, r, R) for k in 'ABC'); k1 = -r**(-s)*dr+h1*u-h0*c; k2 = r**(-s-1)*g2/2-(s+1)*n0*r**(-s-3)*(u-c)**2/2
    return [k1*g[i]+k2*P[i]+W*W*(A[0]*P[i]+A[1]*q[i])+2*c*W*(B[0]*P[i]+B[1]*q[i])+c*c*(C[0]*P[i]+C[1]*q[i]) for i in range(4)]
if __name__ == "__main__":
    worst = 0
    for trial in range(24):
        s = mpf(random.choice([1.333, 1.35, 1.4, 1.402])) if trial else mpf('1.402'); s = mpf(str(float(s)))
        z = [[mpf(random.uniform(-2, 2)) for _ in range(3)] for _ in range(7)]; A = [mpf(random.uniform(-1, 1)) for _ in z]; U, G = sol(z, A); c = U([mpf(1), 0, 0, 0])
        q = [mpf(random.uniform(-1.5, 2)), mpf(random.uniform(-1.5, 1.5)), mpf(random.uniform(-1.5, 1.5)), mpf(random.uniform(.05, 1.5))]
        e = mpf(10)**-16; dv = a*Z(q, s, U, G, c)[3]/q[3]
        for i in range(4):
            qp = list(q); qp[i] += e; qm = list(q); qm[i] -= e; dv += (Z(qp, s, U, G, c)[i]-Z(qm, s, U, G, c)[i])/(2*e)
        P = [q[0]-1, q[1], q[2], q[3]]; r = sqrt(sum(x*x for x in P)); chi = 1/sqrt(1+r*r); W = U(q)-c*chi; gW = [G(q)[i]+c*chi**3*P[i] for i in range(4)]
        p2 = sqrt(q[1]**2+q[2]**2+q[3]**2); co, si = P[0]/r, p2/r; er = [P[i]/r for i in range(4)]; et = [-si]+[co*q[i]/p2 for i in (1, 2, 3)]
        Wr = sum(gW[i]*er[i] for i in range(4)); Wt = sum(gW[i]*et[i] for i in range(4)); perp = sum(x*x for x in gW)-Wr**2-Wt**2; n0 = 1-(sp-s)/2
        M, H = MM(np.array([float(s)]), 'x', np.array([float(r)]), np.array([float(mp.atan2(p2, P[0]))])); v = np.array([float(Wr-n0*W/r), float(Wt), float(W), float(c)]); form = v @ M[0] @ v+H[0]*float(perp)
        big = float(abs(M[0]) @ abs(v) @ abs(v)); worst = max(worst, abs(form-float(dv))/big)
    print('24 random points and solutions: largest |div_a Z - form|/(sum of absolute values) = %.2e' % worst)
