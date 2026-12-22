# Curated by Paata Ivanisvili
# Hostile audit A: own numerical tests (floating point, not a proof) of the formulas used in Theorems 1, 2, 4 and Proposition 3, in dimension d = n+1.
import numpy as np
rng = np.random.default_rng(20261222); print('Curated by Paata Ivanisvili\n')
# (A) s_K(N), h_K(N), the matrix identity and the lower bound for s_L(n_1), for a body WITHOUT symmetry in R^d with rho_K^p+rho_L^p = 2.
def make(d, p, amp):
    C = [rng.normal(size=(d,)*3) for _ in range(2)]; c1 = rng.normal(size=d); C5 = rng.normal(size=d)
    odd = lambda t: amp*(np.einsum('ijk,i,j,k', C[0], t, t, t)/d+0.4*(c1@t)+0.5*np.sin(3*(C5@t)/np.linalg.norm(C5)))
    return lambda t: (1+odd(t/np.linalg.norm(t)))**(1/p)               # 1+odd and 1-odd add up to 2
def grad_hess(f, x, h=1e-3):                                           # central differences in R^d, fourth order for the gradient
    d = len(x); E = np.eye(d)*h; g = np.array([(8*(f(x+e)-f(x-e))-(f(x+2*e)-f(x-2*e)))/(12*h) for e in E]); H = np.zeros((d, d))
    for i in range(d):
        for j in range(i, d):
            a, b = E[i], E[j]; H[i, j] = H[j, i] = (4*(f(x+a+b)-f(x+a-b)-f(x-a+b)+f(x-a-b))/(4*h*h)-(f(x+2*a+2*b)-f(x+2*a-2*b)-f(x-2*a+2*b)+f(x-2*a-2*b))/(16*h*h))/3
    return g, H
def data(rho, t):                                                      # support value, product of the principal radii (from the level set |y|/rho(y/|y|)=1), v, B
    d = len(t); P = np.linalg.svd(t[None])[2][1:]; gauge = lambda y: np.linalg.norm(y)/rho(y); y = rho(t)*t; g, H = grad_hess(gauge, y); nn = g/np.linalg.norm(g)
    T = np.linalg.svd(nn[None])[2][1:]; kap = np.linalg.det(T@H@T.T/np.linalg.norm(g)); lf = lambda y: np.log(rho(y)); g0, H0 = grad_hess(lf, t)      # lf is 0-homogeneous: its Hessian on the tangent space is the spherical one
    v = P@g0; return y@nn, 1/kap, nn, v, np.eye(d-1)+np.outer(v, v)-P@H0@P.T
worst = np.zeros(4); cnt = 0; slack = 9
for d, p in ((3, 1), (3, 2), (4, 2), (4, 3), (5, 3), (5, 4), (6, 5)):
    n = d-1; m = n/p
    for _ in range(6):
        rho = make(d, p, 0.035); rL = lambda t: rho(-t)
        for _ in range(5):
            t = rng.normal(size=d); t /= np.linalg.norm(t); r = rho(t); rt = rL(t); hK, sK, NK, v, B = data(rho, t); hL, sL, NL, w, Bt = data(rL, t); x = v@v; a = r**p; b = rt**p; k = a/b; tt = 1+k*k*x
            if min(np.linalg.eigvalsh(B)[0], np.linalg.eigvalsh(Bt)[0]) <= 0: continue
            e = [abs(hK-r/np.sqrt(1+x)), abs(sK/(r**n*(1+x)**((n+2)/2)/np.linalg.det(B))-1), np.abs(a*B/2+b*Bt/2-np.eye(n)-(1+p)*k*np.outer(v, v)).max(), abs(sL/(rt**n*tt**((n+2)/2)/np.linalg.det(Bt))-1)]
            worst = np.maximum(worst, e); cnt += 1
            q = (hK**n/sK)**(1/n)                                      # the smallest q for which det B >= q^n (1+x)^{n+1} at this point; then (5.3)/(7.6) must hold with it
            W = 1+(1+p)/n*k*x-q*a/2*(1+(n+1)/n*x); slack = min(slack, sL-b**(n+m)*tt**((n+2)/2)/(2*W)**n)
print('(A) %d points, d=3..6: largest errors of h_K(N), s_K(N), (3.4), s_L(n_1): %s;  smallest slack of the lower bound for s_L: %.1e' % (cnt, ' '.join('%.1e' % z for z in worst), slack))
# (B) Phi of (7.6) with p=n under the explicit hypothesis, random parameters: 2+n(n+1)kappa_n eta^2 is a lower bound, and 2+n eta^2 is smaller
def Phi(a, x, eta, n, p):
    m = n/p; b = 2-a; k = a/b; q = 1-eta; t = 1+k*k*x; A = 2-b*t**(-p/2); W = 1+(1+p)/n*k*x-q*a/2*(1+(n+1)/n*x); return np.where((A < 1) & (W > 0), q**(-n)*np.abs(A)**m+b**(n+m)*t**((n+2)/2)/(2*np.abs(W))**n, np.inf)
for n in (2, 3, 4, 7, 12, 30, 100):
    a0 = 4*(n+1)/(n+2)**2; N = 400000; a = a0+(1-a0)*rng.random(N)**rng.choice([1, 3], N); x = 10**rng.uniform(-7, 2, N); Q = 1+((n+2)**2/(n+1)-1)*rng.random(N)**rng.choice([1, 4], N); eta = 1-Q**(-1/n); kn = 2*(n+1)/(n*n+2*n+2)
    f = Phi(a, x, eta, n, n); r = (f-2)/(n*np.maximum(eta, 1e-9)**2); print('(B) n=%d: min (Phi-2)/(n eta^2) = %.4f, proved %.4f, needed > 1' % (n, r[eta > 1e-3].min(), (n+1)*kn))
# (C) near the ball, n/2 < p < n
for n in (3, 4, 5, 8, 11):
    for p in range(n//2+1, n):
        eps = 1e-3; N = 300000; a = 1-eps*rng.random(N)*n; x = 4*eps*rng.random(N)**3; eta = 10**rng.uniform(-3.2, np.log10(1-3**(-1/n)), N); r = ((Phi(a, x, eta, n, p)-2)/eta**2).min(); print('(C) n=%d p=%d: min (Phi-2)/eta^2 = %.3f;  n(1+p) = %d > n(1+n-p) = %d' % (n, p, r, n*(1+p), n*(1+n-p)))
# (D) Proposition 3 (rough Monte Carlo test without symmetry; the exact test is prop3_exact.py): the identity  int_{C_u} (d_u phi)^2 = 1/2 int |<u,.>| D  for an odd polynomial, d = 3,4,5
from math import gamma, pi
for d in (3, 4, 5):
    n = d-1; A = [rng.normal(size=d) for _ in range(3)]; c = rng.normal(size=3); A = [z/np.linalg.norm(z) for z in A]; pw = (1, 3, 3)
    M = 400000; T = rng.normal(size=(M, d)); T /= np.linalg.norm(T, axis=1)[:, None]; om = 2*pi**(d/2)/gamma(d/2); u = rng.normal(size=d); u /= np.linalg.norm(u)
    def parts(T):                                                      # phi = sum c <A,t>^k; gradient, Laplacian X, |Hess|^2, <grad phi, grad X> on the sphere, all exact
        s = T@np.array(A).T; k = np.array(pw); G = np.array(A)@np.array(A).T; f1 = c*k*s**(k-1); f2 = c*k*(k-1)*np.where(k > 1, s**np.maximum(k-2, 0), 0); f0 = c*s**k
        Gt = G[None]-s[:, :, None]*s[:, None, :]; g2 = np.einsum('mi,mij,mj->m', f1, Gt, f1); dg = 1-s**2; X = (f2*dg-n*s*f1).sum(1)          # Hess <A,t>^k = f2 grad s x grad s - s f1 g
        t1 = (s*f1).sum(1); H2 = np.einsum('mi,mij,mj->m', f2, Gt**2, f2)-2*t1*(f2*dg).sum(1)+n*t1**2
        f3 = c*k*(k-1)*(k-2)*np.where(k > 2, 1.0, 0); dX = f3*dg-2*s*f2-n*(f1+s*f2); return f1, g2, X, H2, np.einsum('mi,mij,mj->m', f1, Gt, dX)
    f1, g2, X, H2, gX = parts(T); D = 2*gX+X**2+H2+n*g2; rhs = 0.5*om*np.mean(np.abs(T@u)*D); err = 0.5*om*np.std(np.abs(T@u)*D)/M**.5
    Tc = T-np.outer(T@u, u); Tc /= np.linalg.norm(Tc, axis=1)[:, None]; omc = 2*pi**((d-1)/2)/gamma((d-1)/2); f1, *_ = parts(Tc); lhs = omc*np.mean((f1@(np.array(A)@u))**2)
    print('(D) d=%d: int_{C_u} = %.4f, half cosine transform of D = %.4f +- %.4f;  mean of D - mean of |grad|^2 = %.4f' % (d, lhs, rhs, err, np.mean(D)-np.mean(g2)))
