# Curated by Paata Ivanisvili
"""Tests of constructor_A2.md. (1) Theorem 4(b): largest |Q|_a/|Q|_b on n-term Laguerre sums against |T_n(b-a)| (40 digits). (2) Corollary 5 from the definition of the cost.
(3) Proposition 6: lambda'=1-G_ii, 0<=G<=Gamma; Theorem 7 with P by dynamic programming. (4) Proposition 9: the formula for cost^2 and |y'|<=(2/beta)^{1/2}|T_t g|.
(5) the limit formula of Section 3 of the audit: sum_{j<k}|delta_t^(j)|^2 for the density a(1+Re(zeta^k psi)) against W(t), k=100,200,400."""
import numpy as np, mpmath as mp
rng = np.random.default_rng(4); mp.mp.dps = 40


def ser(c, N):                                         # coefficients of exp(sum_{q>=1} c_q z^q) up to N
    d = np.zeros(N+1, complex); d[0] = 1; q = np.arange(1, N+1)
    for j in range(1, N+1): d[j] = np.dot(q[:j]*c[1:j+1], d[j-1::-1][:j])/j
    return d


def E(x, N): return [mp.mpf(1)]+[mp.laguerre(j, -1, -x) for j in range(1, N+1)]
worst = 0
for _ in range(60):
    n = int(rng.integers(1, 6)); K = sorted(rng.choice(14, n, replace=False).tolist()) if rng.random() < .85 else list(range(n)); a = mp.mpf(rng.uniform(0, 5)); b = a+mp.mpf(rng.uniform(.1, 6))
    def gr(x): d = E(-x, 14); return mp.matrix(n, n), d
    def G(x):
        d = E(-x, 14); return mp.matrix([[mp.fsum(d[m-q]*d[l-q] for q in range(min(m, l)+1)) for l in K] for m in K])
    L = mp.cholesky(G(b)); Li = L**-1; r = mp.sqrt(max(mp.eigsy(Li*G(a)*Li.T, eigvals_only=True))); e = E(b-a, n); T = mp.matrix(n, n)
    for m in range(n):
        for i in range(m, n): T[m, i] = e[i-m]
    nt = mp.sqrt(max(mp.eigsy(T.T*T, eigvals_only=True))); assert nt <= sum(e[:n])*(1+mp.mpf(10)**-30); q = r/nt
    if K == list(range(n)): assert abs(q-1) < mp.mpf(10)**-20
    else: worst = max(worst, q)
print("(1) Theorem 4(b): 60 random (K,a,b); quotient 1 for K={0..n-1}, otherwise at most %.4f" % float(worst))


def cost2(d, K): N = max(K); B = np.array([np.eye(N+1)[0]]+[[d[k-i] if i <= k else 0 for i in range(N+1)] for k in K]); return np.linalg.inv(B@B.conj().T)[0, 0].real
def D2(M, n): return float(sum(x*x for x in E(2*mp.mpf(M), n)[:n+1]))
bad = 0; mx = 0
for _ in range(300):
    M, N = rng.uniform(.1, 4), int(rng.integers(1, 5)); w = rng.uniform(0, 1)**.3*np.exp(2j*np.pi*rng.uniform()); w = w/abs(w) if rng.random() < .4 else w; K = sorted((rng.choice(20, int(rng.integers(1, 5)), replace=False)+1).tolist()); c = np.zeros(21, complex)
    for p in range(1, 20//N+1): c[N*p] = -2*M*w**p
    x = cost2(ser(c, 20), K)/D2(M, len(K)); bad += x > 1+1e-9; mx = max(mx, x)
print("(2) Corollary 5: 300 random measures and sets, violations %d, largest cost^2/D(M,|K|)^2 = %.6f" % (bad, mx))

ng = 4096; th = 2*np.pi*np.arange(ng)/ng; ez = np.exp(1j*th); m7 = 0; m6 = 0; m9 = 0; m9b = 0
for _ in range(12):
    dens = np.zeros(ng); beta = .25
    while dens.mean() < beta: i0 = rng.integers(ng); dens[np.arange(i0, i0+int(rng.integers(20, 400))) % ng] = 1
    dens /= dens.mean(); Gam = dens.max(); muh = np.fft.fft(dens)/ng; n = int(rng.integers(1, 4)); K = [0]+sorted((rng.choice(18, n, replace=False)+1).tolist()); N = K[-1]; M = rng.uniform(1, 5); ts = np.linspace(0, M, 401); lam = []; Gd = []
    A = lambda t: ser(-2*t*muh[:N+1], N)
    for t in ts:
        d = A(t); C = np.array([[np.conj(d[k-i]) if i <= k else 0 for i in range(N+1)] for k in K]).T; Qm, R = np.linalg.qr(C); lam.append(np.log(np.abs(np.diag(R)))); V = (ez[:, None]**np.arange(N+1))@Qm; Gm = (V.conj().T*dens)@V/ng; Gd.append(np.diag(Gm).real); ev = np.linalg.eigvalsh(Gm); assert ev[0] > -1e-9 and ev[-1] < Gam+1e-9
    lam = np.array(lam); Gd = np.array(Gd); h = ts[1]; m6 = max(m6, np.abs((lam[2:]-lam[:-2])/(2*h)-(1-Gd[1:-1])).max()); val = np.zeros(n+1)      # P: value from t on, starting at index i
    for r in range(len(ts)-2, -1, -1):
        g = (Gd[r]+Gd[r+1])/2*h
        val = val+g
        for i in range(n-1, -1, -1): val[i] = max(val[i], val[i+1])
    P = val[0]; c = np.sqrt(cost2(A(M), K[1:])); m7 = max(m7, max(c/(np.sqrt(n+1)*(1+2/e)**n*np.exp((1+e)*P-M)) for e in (.1, .3, 1)))
    d = A(M); TM = lambda t, g: np.array([np.dot(np.conj(A(t)[:N+1-i]), g[i:]) for i in range(N+1)])          # T_t g = P_+(conj(delta_t) g)
    B = np.array([TM(M, np.eye(N+1)[k]) for k in K[1:]]).T; x = np.linalg.lstsq(B, -np.eye(N+1)[0].astype(complex), rcond=None)[0]; p1 = np.zeros(N+1, complex); p1[K[1:]] = x; g = np.append(p1[1:], 0); Tp = TM(M, p1); m9 = max(m9, abs(1+abs(Tp[0])**2/np.linalg.norm(TM(M, g))**2-c*c)/c**2)
    for t in np.linspace(.1, M, 7): yy = (TM(t+1e-5, p1)[0]-TM(t-1e-5, p1)[0])/2e-5; m9b = max(m9b, abs(yy)/(np.sqrt(2/beta)*np.linalg.norm(TM(t, g))))
print("(3) lambda'=1-G_ii: max error %.1e; cost/(bound of Theorem 7) at most %.4f;  (4) cost^2 formula: relative error %.0e; |y'|/((2/beta)^{1/2}|T_t g|) at most %.3f" % (m6, m7, m9, m9b))

a = 1+.6*np.cos(th)+.2*np.sin(2*th); psi = .9*np.exp(1j*(1.3*np.sin(th)-.8*np.cos(2*th))); fr = np.fft.fftfreq(ng, 1/ng); ah = np.fft.fft(a)/ng; c = ah.copy(); c[fr <= 0] = 0; H = 2*np.fft.ifft(c*ng); X0 = a*psi
for t in (1., 4., 9.):
    dl = np.exp(-t*H); y = np.fft.fft(dl*X0)/ng; W = np.mean(np.abs(dl)**2)+t*t*np.sum(np.abs(y[fr < 0])**2); o = []
    for k in (100, 200, 400):
        rho = a*(1+np.real(ez**k*psi)); rho /= rho.mean(); d = ser(-2*t*(np.fft.fft(rho)/ng)[:k+1], k); o.append(np.sum(np.abs(d[:k])**2)/W-1)
    print("(5) t=%g: W=%.6g (first term %.3g); sum/W-1 for k=100,200,400: %s" % (t, W, np.mean(np.abs(dl)**2), " ".join("%.1e" % v for v in o)))
