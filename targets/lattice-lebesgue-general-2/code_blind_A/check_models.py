# Curated by Paata Ivanisvili
# Numerical sanity checks for the model sums (blind reconstruction of N223; not used in the proofs).
# 1. The Abel-summation formula  sum_{m>=n} hb(m/L) e(m t) = int beta(s) e(n th)/(1-e(th)) ds,  th = t - s/L,  for ||t|| > 1/(8L).
# 2. The L^1 norms over D_{a,d} of the quadrant and matched-edge sums, and the limit value I(alpha')/(2 pi).
import numpy as np, time
t0 = time.time(); e = lambda x: np.exp(2j*np.pi*x)
hb = lambda y: np.sinc(np.asarray(y, float)/8)**2; beta = lambda x: 8*np.maximum(1 - 8*np.abs(x), 0)
gx, gw = np.polynomial.legendre.leggauss(16)
S = np.concatenate([(gx - 1)/16, (gx + 1)/16]); WS = np.concatenate([gw, gw])/16*beta(S)  # nodes and weights for int beta(s) f(s) ds
print("int beta = %.12f" % WS.sum())

# 1. formula against direct sums (tail beyond M is O(L/M))
rng = np.random.default_rng(1)
for L in (16, 64):
    worst = 0
    for _ in range(6):
        n = int(rng.integers(-3*L, 3*L)); t = (rng.uniform(.5, 1)*rng.choice([-1, 1]))/L
        m = np.arange(n, 4000*L); direct = np.sum(hb(m/L)*e(m*t))
        th = t - S/L; formula = np.sum(WS*e(n*th)/(1 - e(th)))
        worst = max(worst, abs(direct - formula))
    print("L=%d: max |direct - formula| = %.2e (typical size %.1f)" % (L, worst, L/2/np.pi))

# 2. quadrant: int_{S_a} |sum_{m>=0} hb(m/L) e(m t)| dt, claimed >= sqrt(0.017)=0.1304, limit ln2/pi
for a in (4, 8, 14):
    L = 2**a; t = np.linspace(.5, 1, 4001)/L; th = t[:, None] - S/L
    g = np.abs((WS/(1 - e(th))).sum(1)); I = 2*np.trapezoid(g, t); lower = np.log(2*np.cos(np.pi/2**(a+1)))/np.pi
    print("a=%d: int_{S_a}|g| = %.6f, lower bound (1/pi) ln(2cos(pi 2^{-a-1})) = %.6f, product for d=a: %.5f" % (a, I, lower, I*I))

# 2b. matched edge {m_2 >= y0 + alpha m_1}: |G| = |int beta(s)/(1-e(th)) sum_{m1} hb(m1/L1) e(m1 t1 + n(m1) th) ds|, th = t2 - s/L2
def edge(L1, L2, ap, y0, M=100, nt=24):
    al = ap*L2/L1; m1 = np.arange(-M*L1, M*L1 + 1); n = np.ceil(y0 + al*m1).astype(np.int64); c = hb(m1/L1)
    K = 1 << int(np.ceil(np.log2(2*M*L1 + 1))); j = np.arange(K); idx = m1 % K
    x, w = np.polynomial.legendre.leggauss(nt); u2 = np.concatenate([(3 + x)/4, -(3 + x)/4]); wu = np.concatenate([w, w])/4
    sel = np.concatenate([np.arange(K//(2*L1), K//L1), np.arange(K - K//L1, K - K//(2*L1))])  # t1 grid points of S_a
    tot = 0.0
    for u, wt in zip(u2, wu):
        t2 = u/L2; F = np.zeros(K, complex)
        for s, ws in zip(S, WS):
            th = t2 - s/L2; v = np.zeros(K, complex); np.add.at(v, idx, c*e(n*th)); F += ws/(1 - e(th))*np.fft.ifft(v)*K
        tot += wt/L2*np.abs(F[sel]).sum()/K   # dt1 = 1/K on the grid, dt2 = du2/L2
    return tot   # integral over D of |G| dt
def limit(ap):
    # I(alpha') = int beta(s) int_{1/2<=|u2|<1} 1/|u2-s| int_{1/2<=|u1|<1} beta(u1+ap(u2-s)) du1 du2 ds; the two signs of u2 give the same value
    B = lambda x: np.where(x < -.125, 0, np.where(x > .125, 1, np.where(x < 0, .5*(1 + 8*x)**2, 1 - .5*(1 - 8*x)**2)))
    x, w = np.polynomial.legendre.leggauss(400); u2 = (3 + x)/4; w2 = w/4; tot = 0
    for s, ws in zip(S, WS):
        cc = ap*(u2 - s); kap = B(cc - .5) - B(cc - 1) + B(cc + 1) - B(cc + .5); tot += ws*np.sum(w2*kap/(u2 - s))
    return 2*tot/(2*np.pi)
for ap in (5/6, 1.0, 6/5):
    print("alpha'=%.3f: limit I/(2 pi) = %.5f (proved lower bound ln(7/6)/pi = %.5f; claimed 0.035)" % (ap, limit(ap), np.log(7/6)/np.pi), flush=True)
for (L1, L2) in ((64, 64), (128, 32)):
    for ap in (5/6, 1.0, 6/5):
        for y0 in (0.0, 0.7):
            print("L1=%d L2=%d alpha'=%.3f y0=%.1f: int_D|G| = %.5f   (%.0fs)" % (L1, L2, ap, y0, edge(L1, L2, ap, y0), time.time() - t0), flush=True)
