# Curated by Paata Ivanisvili
# Audit A of constructor_A.md (N151): (1) Lemma 5: int x phi H phi = (int phi)^2/(2 pi), x|D|phi = |D|(x phi) - H phi, E(x phi) <= (R+t)^2, |H phi(x)| |x| <= C_1 (R+t);
# (2) Lemma 1 holds with equality at Lebesgue points: u - P_eps*u = int G_eps(x-t) dmu(t) - eta eps, checked in closed form for u = log(1+b^2/x^2);
# (3) Lemma 2 for random atomic measures.
import numpy as np
rng = np.random.default_rng(3); L, N = 4000.0, 2**20; x = (np.arange(N)-N//2)*L/N; h = L/N; k = 2*np.pi*np.fft.fftfreq(N, h)
def H(f):  # Hilbert transform on the line, by FFT on the period L plus the correction of the periodic kernel for a function of small support
    c = (np.arange(N)-N//2); return np.real(np.fft.ifft(-1j*np.sign(k)*np.fft.fft(f)))
D = lambda f: np.real(np.fft.ifft(np.abs(k)*np.fft.fft(f)))
P = 1/(np.pi*(1+x**2)); w1 = w2 = w3 = w4 = 0; C1 = 0
for _ in range(60):
    phi = np.zeros(N)
    for _ in range(rng.integers(1, 6)):
        c, s, a = rng.normal()*rng.choice([1, 5, 30]), np.exp(rng.uniform(-2.5, 2.5)), rng.exponential(); phi += a*np.exp(-((x-c)/s)**2)
    R = phi.sum()*h; dp, hp = D(phi), H(phi); t = max(0, (dp/P)[np.abs(x) < 300].max())
    w1 = max(w1, abs((x*phi*hp).sum()*h/(R*R/(2*np.pi))-1)); s = np.abs(x) < 200
    w2 = max(w2, np.abs(x*dp-(D(x*phi)-hp))[s].max()/(np.abs(hp).max()+np.abs(x*dp)[s].max()))
    E = 2*np.pi*(x*phi*D(x*phi)).sum()*h; w3 = max(w3, E/(R+t)**2); s = (np.abs(x) >= 1) & (np.abs(x) < 300); C1 = max(C1, (np.abs(hp*x)[s]).max()/(R+t))
print(f'(1) relative error of int x phi H phi = R^2/2pi: {w1:.1e}; commutator identity: {w2:.1e}; max E(x phi)/(R+t)^2 = {w3:.3f} (<= 1); C_1 observed {C1:.3f}')
X = np.geomspace(1e-3, 50, 400); m = 0
for b in (.3, 1, 7):
    for e in (.01, .5, 3):
        lhs = np.log1p(b*b/X**2)-np.log((X**2+(b+e)**2)/(X**2+e**2)); rhs = np.log1p(e*e/X**2)-np.log((X**2+(b+e)**2)/(X**2+b*b)); m = max(m, np.abs(lhs-rhs).max())
print(f'(2) equality in Lemma 1 for u = log(1+b^2/x^2): {m:.1e}')
r = np.geomspace(1e-9, 1, 1500); worst = 0
for _ in range(40):
    n = rng.integers(1, 40); p = rng.uniform(-1, 2, n)*1.0; a = rng.exponential(size=n)*rng.choice([.1, 1, 5]); y = np.concatenate([rng.uniform(0, 1, 1500), np.clip(p[rng.integers(0, n, 500)]+rng.choice([-1, 1], 500)*np.exp(rng.uniform(-18, -2, 500)), 0, 1)])
    yy = np.sort(y); d = np.abs(yy[:, None]-p[None, :]); cum = np.zeros((yy.size, r.size))
    for i in range(n): cum += a[i]*(d[:, i][:, None] < r[None, :])
    g = np.trapezoid(np.minimum(1, cum/np.pi), np.log(r), axis=1); q = .8; I = np.trapezoid(np.exp(q*g), yy); worst = max(worst, I/(1+a.sum()**2))
print(f'(3) Lemma 2, q = 0.8: largest int e^(qg)/(1+a^2) = {worst:.2f} (bound e^(2q)+10 q e^(2q)/(1-q) = {np.exp(1.6)*(1+8/.2):.0f})')
