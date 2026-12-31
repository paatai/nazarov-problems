# Curated by Paata Ivanisvili
# (1) Lemma 3 of constructor_A4.md: both sides for random smooth U, n = 1, 2, 3.  U = -3t + quadratic form + sines; all derivatives of U are exact,
#     the outer derivatives are central differences with 60 digits and step 1e-20.
# (2) Lemma 2: the data of f = sum of two Gaussians by numerical integration in s.
from mpmath import mp, mpf, sin, cos, sqrt, quad, exp, inf, pi, matrix
import random, itertools
mp.dps = 60
EPS = mpf(1)/11; H = mpf(10)**(-20); q = mpf(1)/2

def randomU(n, seed):
    random.seed(seed); r = lambda: mpf(random.randint(-9, 9))/10
    S = [([r() for _ in range(n+1)], r(), r()) for _ in range(3)]; G = [[r() for _ in range(n+1)] for _ in range(n+1)]; G = [[(G[i][j]+G[j][i])/2 for j in range(n+1)] for i in range(n+1)]
    def D(z, idx):            # partial derivative of U with respect to the variables in idx (last variable = t)
        k = len(idx); v = mpf(0)
        for a, b, c in S:
            th = sum(x*y for x, y in zip(a, z))+b; f = (sin(th), cos(th), -sin(th), -cos(th))[k % 4]
            for i in idx: f = f*a[i]
            v += c*f
        if k == 1: v += 2*sum(G[idx[0]][j]*z[j] for j in range(n+1))-(3 if idx[0] == n else 0)
        if k == 2: v += 2*G[idx[0]][idx[1]]
        return v
    return D

# functions of (P, rho): R^d * poly(P/R); value and derivatives by formula (4.1)
pol = {'Phi': (q, [2, 3, -1, mpf(1)/2]), 'Psi': (q-2, [1, 1, mpf(1)/3]), 'h': (q-1, [0, 1, -2])}
def ev(c, a): return sum(x*c**i for i, x in enumerate(a))
def der(a): return [i*x for i, x in enumerate(a)][1:] or [0]
def fun(name, P, rho, dP=0, dr=0):      # derivatives by differences in high precision
    d, a = pol[name]
    def f(P, rho): R = sqrt(P*P+rho*rho); return R**d*ev(P/R, a)
    e = mpf(10)**(-15)
    if (dP, dr) == (0, 0): return f(P, rho)
    if (dP, dr) == (1, 0): return (f(P+e, rho)-f(P-e, rho))/(2*e)
    if (dP, dr) == (0, 1): return (f(P, rho+e)-f(P, rho-e))/(2*e)
    if (dP, dr) == (2, 0): return (f(P+e, rho)-2*f(P, rho)+f(P-e, rho))/e**2
    if (dP, dr) == (0, 2): return (f(P, rho+e)-2*f(P, rho)+f(P, rho-e))/e**2
    return (f(P+e, rho+e)-f(P+e, rho-e)-f(P-e, rho+e)+f(P-e, rho-e))/(4*e*e)

def check(n, seed):
    D = randomU(n, seed); X = range(n); t = n; J = range(1, n)
    z0 = [mpf(random.randint(1, 9))/7 for _ in range(n+1)]
    P = lambda z: -D(z, (t,)); V = lambda z: [-D(z, (i,)) for i in X]; Q = lambda z: sum(D(z, (i, i)) for i in range(n+1)); gP = lambda z: [-D(z, (t, i)) for i in X]; Pt = lambda z: -D(z, (t, t)); DV = lambda z: [[-D(z, (i, j)) for j in X] for i in X]
    rho = lambda z: sqrt(sum(v*v for v in V(z)))
    def flux(z):
        p, v, r, g, T, M = P(z), V(z), rho(z), gP(z), Pt(z), DV(z); s = z[t]-EPS; tr = sum(M[i][i] for i in X); FP = fun('Phi', p, r, 1, 0); Fv = [fun('Phi', p, r, 0, 1)*x/r for x in v]
        X0 = sum(a*b for a, b in zip(Fv, g))-FP*tr; Mv = [sum(M[i][j]*v[j] for j in X) for i in X]; psi = fun('Psi', p, r)
        return -fun('Phi', p, r)+s*(X0-Q(z)*fun('h', p, r)), [s*(-psi*(v[i]*tr-Mv[i])-(T*Fv[i]-FP*g[i])) for i in X]
    def sh(z, i, e): w = list(z); w[i] += e; return w
    lhs = (flux(sh(z0, t, H))[0]-flux(sh(z0, t, -H))[0])/(2*H)+sum((flux(sh(z0, i, H))[1][i]-flux(sh(z0, i, -H))[1][i])/(2*H) for i in X)
    p, v, r, g, T, M, k = P(z0), V(z0), rho(z0), gP(z0), Pt(z0), DV(z0), Q(z0); S = -sum(D(z0, (i, i, t)) for i in range(n+1)); s = z0[t]-EPS
    e1 = [x/r for x in v]; B0 = [e1]
    for i in X:
        w = [mpf(i == j) for j in X]
        for b in B0: c = sum(x*y for x, y in zip(w, b)); w = [x-c*y for x, y in zip(w, b)]
        nw = sqrt(sum(x*x for x in w))
        if nw > mpf(10)**(-6) and len(B0) < n: B0.append([x/nw for x in w])
    G = [sum(x*y for x, y in zip(g, b)) for b in B0]; W = [[sum(a[i]*M[i][j]*b[j] for i in X for j in X) for b in B0] for a in B0]
    A = fun('Phi', p, r, 2, 0)+fun('Phi', p, r, 0, 2); B = fun('Phi', p, r, 2, 0)+fun('Phi', p, r, 0, 1)/r; E = fun('Phi', p, r, 1, 1)+r*fun('Psi', p, r, 1, 0); b1 = 2*fun('Psi', p, r)+r*fun('Psi', p, r, 0, 1)
    rhs = fun('Phi', p, r, 1, 0)*k-fun('h', p, r)*(k-s*S)-s*k*(fun('h', p, r, 1, 0)*T+fun('h', p, r, 0, 1)*G[0])+s*(A*(G[0]**2-W[0][0]*T)+B*sum(G[j]**2-W[j][j]*T for j in J)
        +E*sum(G[j]*W[0][j]-G[0]*W[j][j] for j in J)-b1*sum(W[0][0]*W[j][j]-W[0][j]**2 for j in J)-fun('Psi', p, r)*sum(W[j][j]*W[l][l]-W[j][l]**2 for j in J for l in J))
    print('n = %d: left side %s, right side %s, difference %s' % (n, mp.nstr(lhs, 12), mp.nstr(rhs, 12), mp.nstr(abs(lhs-rhs), 3)), flush=True)

def data(n, m):
    mp.dps = 20; q = mpf(1)/m; t = mpf(7)/10; x = [mpf(1+2*i)/10 for i in range(n)]
    ys = [[mpf(1)/3]*n, [-mpf(2)/5]+[mpf(1)/2]*(n-1)]; ws = [1, 2]; v0 = [mpf(1)/5, mpf(1)/3]
    def jets(s):              # u, grad u, D^2 u at x
        u = mpf(0); g = [mpf(0)]*n; M = [[mpf(0)]*n for _ in range(n)]
        for w, y, v in zip(ws, ys, v0):
            a = s+v; G = w*(4*pi*a)**(-mpf(n)/2)*exp(-sum((x[i]-y[i])**2 for i in range(n))/(4*a)); u += G
            for i in range(n):
                g[i] -= G*(x[i]-y[i])/(2*a)
                for j in range(n): M[i][j] += G*((x[i]-y[i])*(x[j]-y[j])/(4*a*a)-(mpf(i == j)/(2*a)))
        return u, g, M
    I = lambda f: quad(f, [0, mpf('0.05'), mpf('0.2'), 1, 5, 50, inf])
    gg = lambda s: s**(-mpf(1)/2)*exp(-t*t/(4*s)); kk = lambda s: t/2*s**(-mpf(3)/2)*exp(-t*t/(4*s)); kt = lambda s: kk(s)*(1/t-t/(2*s)); gs = lambda s: gg(s)*(-1/(2*s)+t*t/(4*s*s))
    def d1(s, i): u, g, M = jets(s); return m*u**(m-1)*g[i]
    def d2(s, i, j): u, g, M = jets(s); return m*(m-1)*u**(m-2)*g[i]*g[j]+m*u**(m-1)*M[i][j]
    P = I(lambda s: kk(s)*jets(s)[0]**m); T = t*I(lambda s: kt(s)*jets(s)[0]**m)/P; p = [t*I(lambda s: kk(s)*d1(s, i))/P for i in range(n)]
    K = t*I(lambda s: gg(s)*sum(d2(s, i, i) for i in range(n))+gs(s)*jets(s)[0]**m)/P
    W = [[-t*I(lambda s: gg(s)*d2(s, i, j))/P for i in range(n)] for j in range(n)]
    S = t*t*I(lambda s: kk(s)*(sum(d2(s, i, i) for i in range(n)))+(gs(s)*(0)+kk(s)*(-3/(2*s)+t*t/(4*s*s)))*jets(s)[0]**m)/P
    print('n=%d m=%d: T+tr D+kappa = %s; kappa = %s >= 0; T = %s < 1; S-(1-q)|p|^2 = %s >= 0; m-D_ii = %s >= 0; mn+T-q kappa/(1-q) = %s >= 0' % (n, m, mp.nstr(sum(W[i][i] for i in range(n))+T+K, 3), mp.nstr(K, 6), mp.nstr(T, 6), mp.nstr(S-(1-q)*sum(a*a for a in p), 6), [mp.nstr(m-W[i][i], 5) for i in range(n)], mp.nstr(m*n+T-q*K/(1-q), 6)), flush=True)

if __name__ == '__main__':
    for n in (1, 2, 3): check(n, 5*n+1); check(n, 5*n+2)
    for n, m in ((1, 2), (2, 2), (2, 3), (3, 2)): data(n, m)
