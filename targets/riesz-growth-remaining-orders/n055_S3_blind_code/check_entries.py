# Curated by Paata Ivanisvili
# Independent check of the formulas in verify.scaled_entries: H, X, F are coded directly in Cartesian coordinates of R^4 and differentiated numerically (40 digits).
import random
from mpmath import mp, mpf, matrix, sqrt, norm, acos
from flint import arb
import certificate as ce, verify as ve
mp.dps = 40
q, p, k = mpf(ce.q), mpf(ce.p), mpf(ce.k); pm = p-1; e1 = q-p; e2 = e1+1; m = lambda A: [[mpf(x) for x in r] for r in A]; G, R, C, S = m(ce.G), m(ce.R), m(ce.C), m(ce.S)
E1 = [mpf(1), mpf(0), mpf(0), mpf(0)]
def geom(y):
    v = [a-b for a, b in zip(y, E1)]; r = sqrt(sum(a*a for a in v)); w = [a/r for a in v]; c = w[0]; s = sqrt(sum(a*a for a in y)); return v, r, w, c, s
def H(y): v, r, w, c, s = geom(y); return -(1+s**-e1)*r**-p/2-k*(1+s**-e2)*r**-pm/2
def X(y):
    v, r, w, c, s = geom(y); sg = r/(1+r); g = 2/(p-2)+k*r/(p-3)+sum(G[i][j]*sg**(i+1)*c**j for i in range(4) for j in range(4)); return [a*g*r**-p for a in v]
def F(y):
    v, r, w, c, s = geom(y); sg = r/(1+r)
    f = p/2*(1+s**-e1)+k*(p-1)/2*r*(1+s**-e2)+sum(R[i][j]*sg**(i+1)*c**j for i in range(4) for j in range(4)); h = sum(C[i][j]*sg**(i+1)*c**j for i in range(4) for j in range(3))
    for i in range(2): f += sg**(i+1)*(S[i][0]*s**-e1+S[i][1]*(r+c)**2*s**(-e1-2)+(1+r)*(S[i][2]*s**-e2+S[i][3]*(r+c)**2*s**(-e2-2))); h += sg**(i+1)*(S[i][1]*(r+c)*s**(-e1-2)+(1+r)*S[i][3]*(r+c)*s**(-e2-2))
    return [r**(-p-1)*(f*a+h*(b-c*a)) for a, b in zip(w, E1)]           # F_r omega + F_c grad_S c, grad_S c = e_1 - c omega
def d(fun, y, j, h=mpf(10)**-12): yp = list(y); ym = list(y); yp[j] += h; ym[j] -= h; a, b = fun(yp), fun(ym); return [(u-v)/(2*h) for u, v in zip(a, b)] if isinstance(a, list) else (a-b)/(2*h)
def d2(fun, y, j, h=mpf(10)**-9): yp = list(y); ym = list(y); yp[j] += h; ym[j] -= h; return (fun(yp)-2*fun(y)+fun(ym))/h**2
random.seed(1); worst = 0
for t in range(200):
    y = [mpf(random.gauss(0, 1))*random.choice([.05, .5, 1, 5, 40]) for _ in range(4)]; y[0] += random.choice([0, 1]); v, r, w, c, s = geom(y)
    DX = matrix(4, 4); divF = mpf(0)
    for j in range(4):
        dx, df = d(X, y, j), d(F, y, j); divF += df[j]
        for i in range(4): DX[i, j] = dx[i]
    M = matrix(4, 4); tr = sum(DX[i, i] for i in range(4))
    for i in range(4):
        for j in range(4): M[i, j] = (tr/2-H(y) if i == j else 0)-(DX[i, j]+DX[j, i])/2
    lap = sum(d2(H, y, j) for j in range(4)); Fv = F(y); sn = sqrt(1-c*c); eh = [(b-c*a)/sn for a, b in zip(w, E1)]
    z = [mpf(random.gauss(0, 1)) for _ in range(4)]                       # a third direction orthogonal to omega, e
    for b in (w, eh): t_ = sum(x*y_ for x, y_ in zip(z, b)); z = [x-t_*y_ for x, y_ in zip(z, b)]
    nz = sqrt(sum(x*x for x in z)); z = [x/nz for x in z]; bil = lambda a, b: sum(a[i]*M[i, j]*b[j] for i in range(4) for j in range(4)); dot = lambda a, b: sum(x*y_ for x, y_ in zip(a, b))
    sc = r**p/(1+r); direct = [(lap/2-divF)*r*r*sc, -dot(Fv, w)*r*sc, -dot(Fv, eh)*r*sc, bil(w, w)*sc, bil(w, eh)*sc, bil(eh, eh)*sc]
    code = [mpf(u.a[0].mid().str(30, radius=False)) for u in ve.polar(ve.I0, arb(mp.nstr(r/(1+r), 30)), arb(mp.nstr(acos(c), 30)))]
    err = max([abs(a-b)/(1+abs(a)) for a, b in zip(direct, code)]+[abs(bil(z, z)*sc-direct[5]), abs(bil(z, w)*sc), abs(bil(z, eh)*sc)]); worst = max(worst, err)
print('200 random points: largest relative difference between Cartesian and coded entries (and defects in the third direction):', mp.nstr(worst, 5))
