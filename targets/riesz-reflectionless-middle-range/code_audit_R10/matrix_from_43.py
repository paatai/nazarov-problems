# Curated by Paata Ivanisvili
# Independent evaluation of the quadratic form (4.3) of constructor_R_NR1.md, directly in R^3 x (0,oo), with first order jets in 4 variables.
# Not used: the formulas (3.1) for div_a, the closed form of h_0, any frame, any scaling. Then projection to the frame (e_1, e_b, two normals).
import sys, random, subprocess
from mpmath import mp, mpf, sqrt, exp, log, cos, sin, pi
mp.dps = 160
fn = sys.argv[1]; L = open(fn).read().strip().split('\n'); hd = [int(x) for x in L[1].split()]
s, s1, e, m, i0, j0, eta, eta1, eta2 = [mpf(x)/1000 for x in hd[:9]]
N = s1+1; n0 = 1-(s1-s)/2; a0 = s1-3
T = []
for l in L[2:]:
    w = l.split(); T.append((w[0], int(w[1]), mpf(int(w[2]))/1000, mpf(int(w[3]))/1000, mpf(int(w[4]))/1000, int(w[5]), mpf(int(w[6]))/10**9))
assert len(T) == hd[9]
class J:                                      # value and gradient in (y1,y2,y3,t)
    __slots__ = ('v', 'g')
    def __init__(self, v, g=None): self.v = mpf(v); self.g = g if g is not None else [mpf(0)]*4
    def __add__(a, b): b = b if isinstance(b, J) else J(b); return J(a.v+b.v, [x+y for x, y in zip(a.g, b.g)])
    __radd__ = __add__
    def __neg__(a): return J(-a.v, [-x for x in a.g])
    def __sub__(a, b): return a+(-b if isinstance(b, J) else J(-b))
    def __rsub__(a, b): return (-a)+b
    def __mul__(a, b): b = b if isinstance(b, J) else J(b); return J(a.v*b.v, [a.v*y+b.v*x for x, y in zip(a.g, b.g)])
    __rmul__ = __mul__
    def pw(a, q): c = a.v**(q-1); return J(c*a.v, [q*c*x for x in a.g])
def dot(x, y): return sum(p*q for p, q in zip(x, y))
def Hfun(rho2, R2):                           # H as a function of the squared distances to x and to 0
    r = J(0)
    for ty, c, l, j, g, k, co in T:
        if ty == 'H': r = r+co*rho2.pw(l/2)*R2.pw(j/2)*((1+R2)*mpf(.5)).pw(g/2)*((R2-1).pw(k) if k else 1)
    return r
def form(p):                                  # returns the 6x6 matrix of (4.3) in (grad W in R^4, W, c), and H
    y = [J(p[i], [mpf(int(i == n)) for n in range(4)]) for i in range(4)]
    P = [y[0]-1, y[1], y[2], y[3]]
    sq = lambda X: X[0]*X[0]+X[1]*X[1]+X[2]*X[2]+X[3]*X[3]
    rho2, R2 = sq(P), sq(y); rho = rho2.pw(mpf(.5))
    H = Hfun(rho2, R2)
    inv = [q*R2.pw(-1) for q in y]; iP = [inv[0]-1, inv[1], inv[2], inv[3]]; irho2, iR2 = sq(iP), sq(inv)
    h1inv = n0*irho2.pw(-(s+1)/2)+Hfun(irho2, iR2)
    h0 = R2.pw((e-s-1)/2)*h1inv
    G = h0-n0*rho2.pw(-(s+1)/2)               # h_0 - n_0 rho^{-s-1}
    chi = (1+rho2).pw(mpf(-.5)); Ph = [q.v/rho.v for q in P]; kchi = dot(Ph, chi.g)+n0*(1-chi.v)/rho.v
    F = {'A': [J(0)]*4, 'B': [J(0)]*4, 'C': [J(0)]*4}
    lr, lR, lq = log(rho2.v)/2, log(R2.v)/2, log((1+R2.v)/2)/2
    for ty, c, l, j, g, k, co in T:
        if ty == 'H': continue
        v = co*exp(l*lr+j*lR+g*lq); gr = [v*(l*rho2.g[i]/(2*rho2.v)+j*R2.g[i]/(2*R2.v)+g*R2.g[i]/(2*(1+R2.v))) for i in range(4)]; f = J(v, gr)
        if k: f = f*((R2-1).pw(k) if k > 1 else (R2-1))
        X = P if c == 1 else y; F[ty] = [u+q*f for u, q in zip(F[ty], X)]
    diva = lambda X: sum(X[i].g[i] for i in range(4))+a0*X[3].v/p[3]
    dA, dB, dC = diva(F['A']), diva(F['B']), diva(F['C']); FA = [q.v for q in F['A']]; FB = [q.v for q in F['B']]
    def quad(x):                              # formula (4.3), literally
        gW, W, c = x[:4], x[4], x[5]; gU = [gW[i]+c*chi.g[i] for i in range(4)]
        DW = dot(gW, Ph)-n0*W/rho.v
        return ((s+1)*rho.v**(-s-1)*(DW+c*kchi)**2+H.v*dot(gU, gU)+(W+c*chi.v)*dot(H.g, gU)-c*dot(G.g, gU)
                +2*W*dot(FA, gW)+dA*W*W+2*c*dot(FB, gW)+2*dB*W*c+dC*c*c)
    E = [[mpf(int(i == n)) for n in range(6)] for i in range(6)]; d = [quad(E[i]) for i in range(6)]; M = [[None]*6 for _ in range(6)]
    for i in range(6):
        for n in range(i, 6): M[i][n] = M[n][i] = d[i] if i == n else (quad([u+v for u, v in zip(E[i], E[n])])-d[i]-d[n])/2
    return M, H.v
def scales(r):
    jd = s+1-e-m; cz = -2*jd-2+j0
    return [[-(s+1), -i0, -s-3+eta, -s-1-eta1], [-j0, -j0, -j0-2, cz], [m, m, m+2, N+eta2], [mpf(0)]*4][r]
def scaled(r, u, v, w3):                      # region, coordinates of the program, a unit vector w3 (third component > 0) for (y2,y3,t)
    u, v = mpf(u), mpf(v)
    if r == 3: a, b = u, v; z = mpf(1); fr = (mpf(1), mpf(0))
    else:
        z = exp(u); fr = (cos(v), sin(v)); a, b = (1+z*fr[0], z*fr[1]) if r == 0 else (z*fr[0], z*fr[1]) if r == 1 else (fr[0]/z, fr[1]/z)
    M, H = form([a, b*w3[0], b*w3[1], b*w3[2]])
    e1 = [1, 0, 0, 0]; eb = [0]+list(w3); n1 = [0, w3[1], -w3[0], 0]; nn = sqrt(n1[1]**2+n1[2]**2); n1 = [q/nn for q in n1]
    n2 = [0, w3[0]*w3[2]/nn, w3[1]*w3[2]/nn, -nn]
    B = [[fr[0]*x+fr[1]*q for x, q in zip(e1, eb)], [-fr[1]*x+fr[0]*q for x, q in zip(e1, eb)], n1, n2]
    V = [q+[0, 0] for q in B]+[[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]
    if r == 0: V[4] = [n0/z*q for q in B[0]]+[1, 0]                # W_rho = D + n0 W/rho
    G = [[sum(V[i][k]*M[k][l]*V[n][l] for k in range(6) for l in range(6)) for n in range(6)] for i in range(6)]
    perp = max([abs(G[2][2]-H), abs(G[3][3]-H)]+[abs(G[i][n]) for i in (2, 3) for n in range(6) if n != i])/abs(H)
    ix = [0, 1, 4, 5]; sg = scales(r); sc = [z**(-q/2) for q in sg]
    return [G[ix[i]][ix[n]]*sc[i]*sc[n] for i in range(4) for n in range(i, 4)]+[H*sc[1]**2], perp
if __name__ == '__main__':
    n, seed, exe = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; random.seed(seed); pts = []
    for r in range(4):
        for i in range(n):
            if r < 3: u = random.uniform(-80, -20) if i % 3 == 0 else random.uniform(-20, -4) if i % 3 == 1 else random.uniform(-4, -1); v = random.uniform(0.001, 3.1405)
            else: u, v = random.uniform(-2.75, 2.75), random.uniform(0.001, 2.75)
            pts.append((r, u, v))
    out = subprocess.run([exe, fn, 'eval'], input=''.join('%d %.17g %.17g\n' % q for q in pts), capture_output=True, text=True).stdout.strip().split('\n')
    assert len(out) == len(pts); worst = [0]*4; wp = 0
    for (r, u, v), l in zip(pts, out):
        th, ph = random.uniform(.2, 1.3), random.uniform(0, 6.28); w3 = [sin(mpf(th))*cos(mpf(ph)), sin(mpf(th))*sin(mpf(ph)), cos(mpf(th))]
        X, perp = scaled(r, u, v, w3); prog = [mpf(q) for q in l.split()[:11]]; err = max(abs(x-q)/(1+abs(x)) for x, q in zip(X, prog))
        worst[r] = max(worst[r], err); wp = max(wp, perp)
        if err > mpf(10)**-7: print('DIFFERENCE', r, u, v, mp.nstr(err, 5), [mp.nstr(q, 8) for q in X], l)
    print('points per region', n, 'seed', seed, '; largest relative difference per region', [mp.nstr(q, 3) for q in worst], '; defect of the normal block', mp.nstr(wp, 3))
