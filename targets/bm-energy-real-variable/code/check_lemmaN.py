# Sanity check of Lemma N: if (hF)' <= C1 then F(x) <= P_y*F(x) + C1*y, and the sharp
# two-sided version |P_y*F - F| <= ||(hF)'||_inf * y.  F = smooth compactly supported bumps.
import numpy as np
L = 400.0; n = 2**18
x = (np.arange(n) - n//2) * (2*L/n)
xi = np.fft.fftfreq(n, d=2*L/n)
def bump(t):
    out = np.zeros_like(t); m = np.abs(t) < 1
    out[m] = np.exp(-1.0/(1.0 - t[m]**2)); return out
rng = np.random.default_rng(0)
worst = -np.inf
for trial in range(20):
    F = np.zeros_like(x)
    for _ in range(rng.integers(1, 6)):
        c, w, a = rng.uniform(-20, 20), 10**rng.uniform(-1, 1), 10**rng.uniform(-1, 1.5)
        F += a * bump((x - c)/w)
    Fh = np.fft.fft(F)
    dHF = np.real(np.fft.ifft(np.abs(2*np.pi*xi) * Fh))      # (HF)' = Lambda F, symbol |2 pi xi|
    C1 = dHF.max(); C2 = np.abs(dHF).max()
    for y in [0.01, 0.1, 0.5, 1, 3, 10]:
        PyF = np.real(np.fft.ifft(np.exp(-2*np.pi*np.abs(xi)*y) * Fh))
        core = np.abs(x) < 60
        r1 = (F - PyF - C1*y)[core].max()        # should be <= 0
        r2 = (np.abs(PyF - F) - C2*y)[core].max()  # should be <= 0
        worst = max(worst, r1/(1+F.max()), r2/(1+F.max()))
print("max normalized violation (should be <= ~1e-6):", worst)
