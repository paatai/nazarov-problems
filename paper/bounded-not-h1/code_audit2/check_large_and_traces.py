"""Audit 2: Proposition 1.2 (large solutions) and Theorem 4 (traces) on their explicit examples.  Evidence only."""
import numpy as np
from mpmath import mp, mpf, quad, exp, log, findroot
import sys
sys.path.insert(0, '.')
from check_manifold import Ssolve, grid, integ

print("Proposition 1.2: x_0 = R e^{-t}, x_n(0) = delta 2^{-n/2}")
mp.dps = 30
def prop(R, delta, nmax):
    R = mpf(R); Phi = lambda t: t-R*(1-exp(-t)); tmin = log(R)
    t1 = findroot(Phi, 3*(R-1)+mpf('0.01')) if R < 1.5 else findroot(Phi, 1.6*R)
    assert t1 > tmin and abs(Phi(t1)) < 1e-20
    eps, integral = [], []
    for n in range(1, nmax+1):
        w = mpf(2)**n
        F = lambda tau: exp(-w*(Phi(tau)-Phi(tmin)))*(R*exp(-tau))**2      # peak normalised to 1
        s = (w)**-0.5
        pts = sorted(set([mpf(0)]+[max(mpf(0), tmin+j*s) for j in (-40, -12, -6, -3, -1, 0, 1, 3, 6, 12, 40)]+[tmin+60*s+60/w]))
        J = quad(F, pts)                                                 # M_n = 2^n e^{-w Phi(tmin)} J
        lM = n*log(2)-w*Phi(tmin)+log(J)
        eps.append(exp(log(delta)-mpf(n)/2*log(2)-lM))
        # int_0^{2^-n} |x_n'|^2, x_n(t) = e^{w Phi(t)} ( x_n(0) - w eps_n int_0^t e^{-w Phi} x_0^2 )
        xn = lambda t: exp(w*Phi(t))*(delta*mpf(2)**(-mpf(n)/2)-w*eps[-1]*quad(lambda u: exp(-w*Phi(u))*(R*exp(-u))**2, [0, t]))
        dx = lambda t: w*((1-R*exp(-t))*xn(t)-eps[-1]*(R*exp(-t))**2)
        integral.append(quad(lambda v: dx(v/w)**2/w, [0, mpf(1)/2, 1], maxdegree=3))
    e2 = sum(e*e for e in eps)**0.5
    return e2, eps, integral
for R, delta in (('1.5', mpf('0.1')), ('1.1', mpf('0.02')), ('1.01', mpf('0.002'))):
    e2, eps, I = prop(R, delta, 14)
    # sup|x|^2 <= R^2 + sum x_n(0)^2 on [0,t_1]; |B| <= 1/2+|eps|, so 2|B| sup|x| <= (1+2|eps|) sqrt(R^2+delta^2)
    print("  R=%s delta=%s  |eps|=%s  2|B|sup|x| <= %s   int_0^{2^-n}|x_n'|^2/delta^2, n=2,6,10,14: %s"
          % (R, mp.nstr(delta, 3), mp.nstr(e2, 4), mp.nstr((1+2*e2)*(mpf(R)**2+delta**2)**0.5, 6),
             [mp.nstr(I[n-1]/delta**2, 5) for n in (2, 6, 10, 14)]))

print("\nTheorem 4(b), example A = diag(1;2^-k;-2^-n): c_n = sum_{k!=n} eta_k/(n-k) 2^n/(2^n+2^k+1)")
def cvec(N, K):
    k = np.arange(1, K+1); eta = 1/(np.sqrt(k)*np.log(k+1.0)); out = np.zeros(N)
    for n in range(1, N+1):
        q = 1/(1+2.0**np.clip(k-n, -1000, 1000)+2.0**(-n))
        kk = k != n
        out[n-1] = np.sum(eta[kk]*q[kk]/(n-k[kk]))
    return out, eta
N = 4000
c, eta = cvec(N, 2*N)
n = np.arange(1, N+1)
assert np.all(c[15:]*8*np.sqrt(n[15:]) >= 1)
print("  min_{n>=16} 8 sqrt(n) c_n = %.3f" % np.min(8*np.sqrt(n[15:])*c[15:]))
S = np.cumsum(c**2); E = np.cumsum(eta**2)
for m in (10, 100, 1000, 4000):
    print("  N=%5d  sum_{n<=N} c_n^2 = %.4f   sum_{k<=N} eta_k^2 = %.4f" % (m, S[m-1], E[m-1]))

print("\n  general choice (8.6): a_k, b_n with ratio 1/16 and spread spectral measures; bounds (8.8)")
rng = np.random.default_rng(3); bad = 0
for tr in range(20):
    K = 9; mods = [1.0]
    for i in range(2*K): mods.append(mods[-1]*rng.uniform(0.2, 1)/16)
    a = [mods[0]]+[mods[2*i-1] for i in range(1, K+1)]; b = [None]+[mods[2*i] for i in range(1, K+1)]
    def meas(c):                 # probability measure on (c/2,2c), 5 atoms
        p = rng.random(5); return c*rng.uniform(0.501, 1.999, 5), p/p.sum()
    e = [meas(x) for x in a]; f = [None]+[meas(x) for x in b[1:]]
    for nn in range(1, K+1):
        for kk in range(1, K+1):
            if kk == nn: continue
            q = sum(pf*p0*pk*(1/bf)/(1/bf+1/a0+1/ak) for bf, pf in zip(*f[nn]) for a0, p0 in zip(*e[0]) for ak, pk in zip(*e[kk]))
            if (kk < nn and q < 0.5) or (kk > nn and q > 2.0**(-(kk-nn))): bad += 1
print("  violations of (8.8):", bad); assert bad == 0

print("\nTheorem 4(a), second case: positive scales 2^-k, k<N, negative spectrum {-1,-1/2} (eps = 1/2)")
def solve_a(N, h, B, its=300):
    a = np.concatenate([2.0**-np.arange(N), [-1.0, -0.5]]); pos = a > 0
    t = grid(2.0**-(N-1)); x = np.zeros((len(t), len(a)))
    for it in range(its):
        f = B(x); kap = np.zeros(len(a)); kap[pos] = h-f[0, pos]           # trace x_+(0) = h
        y = Ssolve(a, t, f, kap); d = np.abs(y-x).max(); x = y
        if d < 1e-13: break
    return t, x, d
for N in (10, 20, 40, 80):
    worst = 0
    for tr in range(6):
        Q, _ = np.linalg.qr(rng.normal(size=(N+2, N+2))); l = np.zeros(N+2); l[[0, N]] = 1/np.sqrt(2)
        if tr % 2:   # Hilbert matrix instead of a random orthogonal matrix
            i = np.arange(N+2); dd = i[:, None]-i[None, :]; Q = np.where(dd != 0, 1/np.where(dd == 0, 1, dd), 0)/np.pi
        B = lambda x: (x@l)[:, None]*(x@Q.T)                          # |B| <= 1
        gam = 0.5/(3+1/0.5); rho = gam/2                               # (8.4) with alpha = 1, b = 1
        h = 1/(np.sqrt(np.arange(1, N+1))*np.log(np.arange(1, N+1)+1.0)); h *= rho/2/np.linalg.norm(h)
        t, x, d = solve_a(N, h, B); assert d < 1e-12
        worst = max(worst, np.sqrt((x**2).sum(1)).max()/np.linalg.norm(h))
    print("  N=%2d  max sup|x|/|h| = %.4f  (Theorem: <= 2)" % (N, worst)); assert worst <= 2

print("\nTwo-sided example of Theorem 4(b), truncated to N scales, trace delta h_1: sup|q(0)|/delta^2 grows like (log N)^{1/2}")
for N in (10, 100, 1000, 4000):
    cN, _ = cvec(N, N); print("  N=%5d  |q(0)|/delta^2 = %.4f" % (N, np.linalg.norm(cN)))
