# Curated by Paata Ivanisvili
# Numerical exponent A(S,Sigma): delta(S,t Sigma) = smallest eigenvalue of 1-Q, Q = int_S F F^*, Legendre basis on the components
# of t Sigma, high precision (python-flint).  A ~ slope of log(1/delta)/(2 pi) in t.
import numpy as np, sys
from flint import arb, acb, acb_mat, ctx
from numpy.polynomial.legendre import leggauss
ctx.dps = 70
def gl(m):                                    # Gauss-Legendre nodes, Newton refined
    x0, _ = leggauss(m); X = []; W = []
    for x in x0:
        x = arb(float(x))
        for _ in range(7):
            p0, p1 = arb(1), x
            for k in range(2, m+1): p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
            dp = m*(x*p1-p0)/(x*x-1); x = (x-p1/dp).mid()
        X.append(x); W.append((2/((1-x*x)*dp*dp)).mid())
    return X, W
GL = {}
def delta(S, Sig, t, n=None, m=None):
    hull = max(b for a, b in S)-min(a for a, b in S); cS = (max(b for a, b in S)+min(a for a, b in S))/2
    S = [(a-cS, b-cS) for a, b in S]; t = float(t)
    if m is None: m = 50+int(3.2*t*(max(b for a, b in Sig)-min(a for a, b in Sig))*max(b-a for a, b in S))
    if m not in GL: GL[m] = gl(m)
    X, W = GL[m]; cols = []; pi = arb.pi(); pts = []
    for a, b in S:
        for x, w in zip(X, W): pts.append((arb((a+b)/2)+arb((b-a)/2)*x, w*arb((b-a)/2)))
    rows = []
    for a, b in Sig:
        L = arb(t)*(arb(b)-arb(a)); C = arb(t)*(arb(a)+arb(b))/2; N = n or 34+int(1.7*float(L.mid())*hull)
        for k in range(N):
            r = []
            for x, w in pts:
                z = pi*L*abs(x); j = (pi/(2*z)).sqrt()*z.bessel_j(arb(k)+arb(0.5)) if float(z.mid()) > 1e-30 else arb(1 if k == 0 else 0)
                if float(x.mid()) < 0 and k % 2: j = -j
                r.append((acb(0, 1)**k*acb(0, 2*pi*C*x).exp()*j*((2*k+1)*L*w).sqrt()).mid())
            rows.append(r)
    F = acb_mat(rows); Q = (F*F.conjugate().transpose()).mid() if hasattr(F, 'conjugate') else None
    M = Q.nrows(); A = (acb_mat([[1 if i == j else 0 for j in range(M)] for i in range(M)])-Q).mid()
    v = acb_mat([[acb(1.0/(1+i % 7), 0.3)] for i in range(M)]); lam = None
    for it in range(6):
        w = A.solve(v, algorithm='approx').mid(); s = max(abs(complex(w[i, 0])) for i in range(M)); v0 = v; v = (w*acb(1/s)).mid()
        lam = 1/s
    return lam
def slope(S, Sig, t1=5, t2=8):
    d1, d2 = delta(S, Sig, t1), delta(S, Sig, t2)
    return (np.log(d1)-np.log(d2))/(2*np.pi*(t2-t1)), d1, d2
if __name__ == '__main__':
    import time; T = time.time()
    print(slope([(0, 1)], [(0, 1)]), time.time()-T)
