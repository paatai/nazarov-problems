# Curated by Paata Ivanisvili
# Hostile audit of N130.  Prop. 5 tested on the extremal (outer) function: g = 0 on x<-2X, |g^| = e^{-M} on the good set, 1 on Sigma and
# on the free half-line xi > -s0.  P = theta_X g.  Question: is P^ small at the points where 3 P_{u/(gamma X)} D <= gamma u (u=1,2),
# with the loss e^{15u}?   Also Lemma 2 for M up to 1000 at random complex points.
import numpy as np
rng = np.random.default_rng(5)
# ---- Lemma 2
w1 = w2 = -99.
for M in (1, 3, 10, 100, 1000):
    N0 = int(np.ceil(8*M)); kap = 1+np.log(N0); lam = np.pi/(2*np.e*kap); k = np.arange(1, N0+1); l = 1/(2*kap*k)
    for _ in range(3000):
        t = 10**rng.uniform(-2, np.log10(50*N0/lam)); z = t*np.exp(1j*np.pi*rng.uniform(0, 1))
        a = 2j*np.pi*l*z; lh = np.sum(np.log(np.abs(np.expm1(a)/a)))-np.pi*z.imag
        lO = np.sum(np.minimum(0, -np.log(np.pi*l*t)))
        bd = 1-lam*t if t <= N0/lam else -N0+N0*np.log(N0/(lam*t))
        w1 = max(w1, lh-lO); w2 = max(w2, lO-min(bd, 1))
print("Lemma 2: max(log|h^|-log Omega) =", round(w1, 4), "  max(log Omega - bound) =", round(w2, 4))
# ---- Prop 5 on outer functions
n = 2**20; L = 2048.; dxi = 2*L/n; xi = (np.arange(n)-n//2)*dxi; x = np.fft.fftfreq(n, dxi); fr = np.abs(x)
M = 24.; N0 = 192; kap = 1+np.log(N0); X = 1.0; gam = 0.05
kk = np.arange(1, N0+1); l = 1/(2*kap*kk)
m = 2**14; tt = np.fft.fftfreq(m, 4.0/m); hh = np.exp(1j*np.pi*tt)
for lk in l: hh = hh*np.where(tt == 0, 1, np.expm1(2j*np.pi*lk*tt)/np.where(tt == 0, 1, 2j*np.pi*lk*tt))
grid = np.arange(m)*4.0/m; dens = np.roll(np.fft.ifft(hh).real*m/4.0, m//2); gx = grid-2.0
cdf = np.cumsum(dens)*4.0/m; theta = lambda u: np.interp(u, gx, 1-cdf, left=1., right=0.)
print("theta(-1), theta(-1/2) =", theta(-1.0), theta(-0.5))
s0 = 500.
for trial in range(8):
    S = np.zeros(n, bool)
    for _ in range(rng.integers(1, 6)):
        c = -rng.uniform(s0+400, 1500); w = 10**rng.uniform(-.5, 1.5); de = rng.choice([1., .3, .1, .02]); cell = max(2*dxi, w/100)
        S |= (np.abs(xi-c) < w) & (rng.random(int(2*L/cell)+2) < de)[((xi+L)/cell).astype(int)]
    free = (xi > -s0) & (xi < L-300)
    phi0 = M*(S | free).astype(float)
    sm = lambda v: np.fft.ifft(np.fft.fft(v)*np.exp(-np.pi*(0.3*fr)**2)).real
    phi = sm(phi0)-M; D = np.maximum(sm(M*S.astype(float)), 0)
    c = np.fft.fft(np.fft.ifftshift(phi))/n; c2 = np.zeros(n, complex); c2[0] = c[0]; c2[n//2+1:] = 2*c[n//2+1:]
    G = np.exp(np.fft.fftshift(np.fft.ifft(c2)*n)); ghat = G*np.exp(4j*np.pi*X*xi)
    g = np.fft.ifft(np.fft.ifftshift(ghat))*n*dxi; leak = np.abs(g[x < -2*X-.01]).max()/np.abs(g).max()
    P = g*theta(x/X); P[x < -2*X-1e-9] = 0
    Ph = np.abs(np.fft.fftshift(np.fft.fft(P))/(n*dxi)); reg = (xi < -s0-300) & (xi > -L+300); res = []
    for u in (.5, 1., 2., 4.):
        PD = np.fft.ifft(np.fft.fft(D)*np.exp(-2*np.pi*fr*u/(gam*X))).real; typ = reg & (3*PD <= gam*u)
        res.append((u, round(float(np.log(Ph[typ].max())+M), 1) if typ.any() else None, round(float((reg & ~typ).sum()*dxi))))
    print("trial", trial, "|Sigma| = %.1f" % (S.sum()*dxi), " rel. leak x<-2X: %.0e" % leak, " (u, max log|P^|+M at typical pts, |Xi|):", res, " overall max log|P^|+M:", round(float(np.log(Ph[reg].max())+M), 1))
