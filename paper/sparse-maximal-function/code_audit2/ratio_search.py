# Curated by Paata Ivanisvili
# Evidence only: ratios for Theorem 1 and Theorem E on random sums of Gaussian bumps at several scales.
# D[f,g] from its symbol on a long periodic grid; H by the symbol; the maximal function over grid intervals
# is replaced by the comparable function sup_y f_y g_y (Remark 4).
import numpy as np
rng = np.random.default_rng(7)
N, Lx = 4096, 160.0
h = Lx/N; x = (np.arange(N)-N//2)*h
k = 2*np.pi*np.fft.fftfreq(N, h)
def D(f, g):
    F, G = np.fft.fft(f), np.fft.fft(g); out = np.zeros(N, complex)
    idx = np.arange(N)
    for j in range(N):                       # output frequency zeta = k[j], xi = k[l], eta = zeta - xi
        l = idx; q = (j-l) % N
        ok = np.abs(k[l]+k[q]-k[j]) < 1e-9   # no aliasing
        den = np.sqrt(k[l]**2+k[j]**2); den[den == 0] = 1
        out[j] = np.sum((-1j*(k[j]+k[l])/den*F[l]*G[q])[ok])/N
    return np.fft.ifft(out).real
ys = 2.0**np.arange(-5, 6.01, .5)
def M(f, g):
    F, G = np.fft.fft(f), np.fft.fft(g); m = np.zeros(N)
    for y in ys:
        e = np.exp(-y*np.abs(k)); m = np.maximum(m, np.fft.ifft(F*e).real*np.fft.ifft(G*e).real)
    return m
def bumps(m, side):
    f = 0*x
    for _ in range(m):
        w = 2.0**rng.uniform(-2.3, 2.5); c = rng.uniform(-8, 8) if side == 0 else side*rng.uniform(0, 8)
        f += rng.uniform(.1, 1)*w**(-rng.uniform(0, 1))*np.exp(-((x-c)/w)**2)
    return f
bE = bM = 0
for t in range(24):
    s = [0, 0, 1][t % 3]
    f, g = bumps(rng.integers(1, 5), s), bumps(rng.integers(1, 5), -s)
    d = np.sum(np.abs(D(f, g)))*h
    Hf = np.fft.ifft(-1j*np.sign(k)*np.fft.fft(f)).real
    rE, rM = np.sum(g*np.hypot(f, Hf))*h/d, np.sum(M(f, g))*h/d
    bE, bM = max(bE, rE), max(bM, rM)
print("largest ratio int g|f+iHf| / ||D||_1 = %.3f (must be <= pi/2 = %.3f);  largest ||sup_y f_y g_y||_1 / ||D||_1 = %.3f" % (bE, np.pi/2, bM))
