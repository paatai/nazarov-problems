# Numerical test (50 digits) of the formulas of sections 1, 6 and 8 for smooth, non-symmetric bodies rho = (1+w)^(1/k), w an odd polynomial on S^{d-1}.
from mpmath import mp, mpf, matrix, det, sqrt, diag, quad, inverse, eigsy
import random
mp.dps = 50; H = mpf(10)**-14; random.seed(1)
def setup(d, seed):
    r = random.Random(seed); lin = [mpf(r.randint(-9, 9))/90 for _ in range(d)]; cub = [(mpf(r.randint(-9, 9))/60, r.randrange(d), r.randrange(d), r.randrange(d)) for _ in range(4)]
    def w(x):
        n = sqrt(sum(t*t for t in x)); y = [t/n for t in x]; return sum(a*b for a, b in zip(lin, y))+sum(c*y[i]*y[j]*y[l] for c, i, j, l in cub)
    return w
def frame(t):                                        # orthonormal basis of the tangent space at t
    d = len(t); B = []
    for i in range(d):
        v = [mpf(int(i == j)) for j in range(d)]
        for b in [t]+B: s = sum(p*q for p, q in zip(v, b)); v = [p-s*q for p, q in zip(v, b)]
        n = sqrt(sum(p*p for p in v))
        if n > mpf('0.1') and len(B) < d-1: B.append([p/n for p in v])
    return B
def direct(w, k, t):                                 # geometry of the surface rho(theta)theta at theta=t by finite differences in the chart t+sum u_i e_i
    B = frame(t); m = len(B); d = m+1
    def X(u):
        y = [t[j]+sum(u[i]*B[i][j] for i in range(m)) for j in range(d)]; n = sqrt(sum(p*p for p in y)); r = (1+w(y))**(mpf(1)/k); return [r*p/n for p in y]
    e = lambda i, s: [s*H if j == i else mpf(0) for j in range(m)]; add = lambda a, b: [p+q for p, q in zip(a, b)]; X0 = X([mpf(0)]*m)
    D1 = [[(p-q)/(2*H) for p, q in zip(X(e(i, 1)), X(e(i, -1)))] for i in range(m)]
    D2 = [[[(a-b-c+f)/(4*H*H) for a, b, c, f in zip(X(add(e(i, 1), e(j, 1))), X(add(e(i, 1), e(j, -1))), X(add(e(i, -1), e(j, 1))), X(add(e(i, -1), e(j, -1))))] for j in range(m)] for i in range(m)]
    A = matrix([[p for p in v] for v in D1]); N = []                      # generalized cross product
    for j in range(d): N.append((-1)**j*det(matrix([[D1[i][l] for l in range(d) if l != j] for i in range(m)])))
    n = sqrt(sum(p*p for p in N)); N = [p/n for p in N]
    if sum(p*q for p, q in zip(N, X0)) < 0: N = [-p for p in N]
    I1 = matrix(m, m); I2 = matrix(m, m)
    for i in range(m):
        for j in range(m): I1[i, j] = sum(p*q for p, q in zip(D1[i], D1[j])); I2[i, j] = -sum(p*q for p, q in zip(D2[i][j], N))
    S = inverse(I1)*I2; return dict(area=n, h=sum(p*q for p, q in zip(N, X0)), f=1/det(S), H=sum(S[i, i] for i in range(m))/m)
def derivs(w, t):
    B = frame(t); m = len(B); g = []; W = matrix(m, m); sh = lambda i, j, a, b: [t[l]+a*H*B[i][l]+b*H*B[j][l] for l in range(m+1)]
    for i in range(m):
        g.append((w(sh(i, i, 1, 0))-w(sh(i, i, -1, 0)))/(2*H))
        for j in range(m): W[i, j] = (w(sh(i, j, 1, 1))-w(sh(i, j, 1, -1))-w(sh(i, j, -1, 1))+w(sh(i, j, -1, -1)))/(4*H*H)
    return w(t), g, W
worst = mpf(0)
for d, k in ((3, 1), (3, 2), (4, 2), (4, 3), (5, 3), (5, 4)):
    m = d-1
    for seed in range(4):
        w = setup(d, 10*d+seed); r = random.Random(seed); t = [mpf(r.uniform(-1, 1)) for _ in range(d)]; n = sqrt(sum(p*p for p in t)); t = [p/n for p in t]; w0, g, W = derivs(w, t); g2 = sum(p*p for p in g); Dsum = matrix(m, m)
        for sg in (1, -1):
            G = direct(w, k, [sg*p for p in t]); a = 1+sg*w0; rho = a**(mpf(1)/k); p2 = g2/(k*k*a*a); D = matrix(m, m)
            for i in range(m):
                for j in range(m): D[i, j] = (a if i == j else 0)+mpf(k+1)/k**2*g[i]*g[j]/a-sg*W[i, j]/k
            Dsum += D; f = rho**m*a**m*(1+p2)**(mpf(d+1)/2)/det(D)
            # mean curvature: H = tr(I^{-1} II)/m, I = rho^2(1+P P^T), II = rho^2 D/(a Q), Q = rho sqrt(1+p2)
            tr = sum(D[i, i] for i in range(m)); gDg = sum(g[i]*D[i, j]*g[j] for i in range(m) for j in range(m))/(k*k*a*a); Hf = (tr-gDg/(1+p2))/(m*a*rho*sqrt(1+p2))
            for u, v in ((G['area'], rho**m*sqrt(1+p2)), (G['h'], rho/sqrt(1+p2)), (G['f'], f), (G['H'], Hf)): worst = max(worst, abs(u/v-1))
        for i in range(m):
            for j in range(m): worst = max(worst, abs(Dsum[i, j]/2-((1 if i == j else 0)+mpf(k+1)/k**2*g[i]*g[j]/(1-w0*w0))))
print("Lemma 3, largest relative error:", mp.nstr(worst, 3))
# first variation (6.1), (6.2) for axially symmetric examples, w = al*x+be*x^3, x = cos t, P = {x>0}, s(w) = w+w^2
mp.dps = 25
for k in (1, 2):
    al, be = mpf('0.3'), mpf('0.15'); w = lambda x: al*x+be*x**3; dw = lambda x: al+3*be*x*x; d2 = lambda x: 6*be*x; s = lambda y: y+y*y; ds = lambda y: 1+2*y
    def integrand(x, side):
        y = w(x); q2 = (1-x*x)*dw(x)**2; W11 = (1-x*x)*d2(x)-x*dw(x); W22 = -x*dw(x); a = 1-y       # Hessian: gradient direction, orthogonal direction
        D11 = a+mpf(k+1)/k**2*q2/a+W11/k; D22 = a+W22/k; p2 = q2/(k*a)**2; rho = a**(mpf(1)/k); Hm = (D11/(1+p2)+D22)/(2*a*rho*sqrt(1+p2))
        if k == 1: Q = sqrt(a*a+q2); return ds(y)*q2/Q if side == 0 else 2*s(y)*(a/Q-a*Hm)
        Q = sqrt(a*a+q2/4); return ds(y)*q2/4/Q if side == 0 else s(y)*(a/Q-sqrt(a)*Hm)
    L, R = quad(lambda x: integrand(x, 0), [0, .5, 1]), quad(lambda x: integrand(x, 1), [0, .5, 1]); print("first variation k=%d: %s = %s" % (k, mp.nstr(L, 15), mp.nstr(R, 15)))
