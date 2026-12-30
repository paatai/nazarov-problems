# Curated by Paata Ivanisvili
# Random tests of the lemmas of the appendix: A.4 (cuts), A.7 (typical values), A.8 (Lambda), and of Lemma 6.2.
import numpy as np
rng = np.random.default_rng(3)
# --- Lemma A.4
worst = 0
for t in range(400):
    top = int(np.exp(rng.uniform(np.log(5), np.log(5000)))); m = rng.integers(1, min(top, 200)+1)
    K = np.sort(rng.choice(np.arange(1, top+1), m, replace=False)); 
    if rng.random() < .3: K = np.unique(np.concatenate([K, np.arange(max(1, top//4-20), top//4+20)])); K = K[K <= top]
    k0 = K.max(); lam = [k0]; kap = [float(k0)]; i = 0
    while lam[-1] >= 0.5:
        i += 1; l = 4.0**(-i)*k0; lam.append(l)
        S = K[(K > l) & (K <= 4*l)]
        grid = np.concatenate([np.linspace(l, 2*l, 4001)+1e-9*l, S[(S >= l) & (S <= 2*l)]]); grid = grid[(grid >= l) & (grid <= 2*l)]
        val = np.array([np.sum(-np.log1p(-g/S[S > g])) if np.any(S > g) else 0. for g in grid])
        j = val.argmin(); assert val[j] <= 4*len(S)+1e-9; kap.append(grid[j])
    kap = np.array(kap); w = [np.sum((K <= kap[i]) & (K > kap[i+1])) for i in range(len(kap)-1)]
    assert np.all(2*kap[1:] <= kap[:-1]*(1+1e-12)) and np.all(kap[:-1] <= 8*kap[1:]*(1+1e-12))
    for j in range(len(w)):
        for i in range(j+1, len(w)):
            kp = K[(K <= kap[j]) & (K > kap[i])]
            if len(kp) == 0: continue
            s = -np.sum(np.log1p(-kap[i]/kp)); W = 4*sum(w[j:i+1])
            assert s <= W+1e-9; worst = max(worst, s/W)
print('Lemma A.4: 400 random sets, no violation; largest quotient (sum log)/(4 W) = %.3f' % worst)
# --- Lemmas A.7, A.8
n = 4096; fr = np.abs(np.fft.fftfreq(n, 1/n))
P = lambda D, y: np.maximum(np.real(np.fft.ifft(np.fft.fft(D)*np.exp(-fr*y))), 0)
chi = lambda t: np.minimum(1, np.maximum(0, 8*t-1))
def S(D, y):
    u = P(D, y) if y > 0 else D; T = np.exp(np.linspace(np.log(1e-4*u.mean()+1e-300), np.log(8*u.mean()*1.0001), 600))
    su = np.sort(u); cs = np.concatenate([[0], np.cumsum(su)]); k = np.searchsorted(su, T); psi = (cs[k]+T*(n-k))/n
    return np.max(T*chi(psi/T))
e1, e2 = 1/125, 1/124; bad = 0
for t in range(200):
    D = np.zeros(n)
    for _ in range(rng.integers(1, 6)):
        c, l, h = rng.integers(n), max(1, int(n*np.exp(rng.uniform(np.log(1/n), np.log(.3))))), np.exp(rng.uniform(-1, 8))
        D[(c+np.arange(l)) % n] += h
    kappa = np.exp(rng.uniform(np.log(1), np.log(1000))); ys = np.exp(np.linspace(np.log(1e-3), np.log(5), 60))
    s = np.array([S(D, y) for y in ys])
    q = np.array([np.mean(P(D, y) > s[i]*(1+2e-2)) for i, y in enumerate(ys)])   # grid in t is 1.5 percent coarse
    mono = np.all(s[1:] >= s[:-1]*(1-3e-2)); Lam = np.max(s*np.minimum(1, s/(kappa*ys))**e2)
    c8 = np.all(s <= Lam*np.maximum(1, kappa*ys/Lam)**e1*(1+1e-9))
    h, ell = np.exp(rng.uniform(-6, 0)), np.exp(rng.uniform(-1, 6))
    D1 = np.maximum(P(D, h)-ell, 0); G = D.mean()-D1.mean()
    psi = lambda DD, y, tt: np.mean(np.minimum(P(DD, y), tt)); tt = np.exp(rng.uniform(-1, 7)); y = ys[rng.integers(60)]
    c7d = psi(D1, y, tt) >= psi(D, y+h, tt)-G-1e-9 and abs(G-psi(D, h, ell)) < 1e-6*max(1, D.mean())
    if not (np.all(q <= .25+1e-9) and mono and c8 and c7d): bad += 1; print('violation?', q.max(), mono, c8, c7d)
print('Lemmas A.7, A.8: 200 random D, violations:', bad)
# --- Lemma 6.2 with a chirped Gaussian
f = lambda x: np.exp(-np.pi*(x-.3)**2+1j*np.pi*1.7*x**2+2j*np.pi*.4*x)
xx = np.linspace(-12, 12, 480001); dx = xx[1]-xx[0]; fh = lambda xi: np.sum(f(xx)*np.exp(-2j*np.pi*xi*xx))*dx
PP = 2.3; N = 512; X = PP*np.arange(N)/N; err = 0
for s in rng.uniform(0, 1/PP, 5):
    Phi = sum(f(X+k*PP)*np.exp(-2j*np.pi*s*(X+k*PP)) for k in range(-8, 9)); c = np.fft.fft(Phi)/N
    err = max(err, max(abs(c[j % N]-fh(s+j/PP)/PP) for j in range(-6, 7)))
print('Lemma 6.2: max error of the Fourier coefficients', err)
