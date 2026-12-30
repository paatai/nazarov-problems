# Curated by Paata Ivanisvili
# Real functions with signs: f = a(x/eps)/eps, a odd, int|a| = 1, g smooth, g = 1 on [-1,1].
# ||sup_Q <|f|><|g|>||_1 grows like log(1/eps), ||D[f,g]||_1 stays bounded (D from its symbol, periodic grid).
import numpy as np
N, Lx = 8192, 48.0
h = Lx/N; x = (np.arange(N)-N//2)*h; k = 2*np.pi*np.fft.fftfreq(N, h)
def D(f, g):
    F, G = np.fft.fft(f), np.fft.fft(g); out = np.zeros(N, complex); l = np.arange(N)
    for j in range(N):
        q = (j-l) % N; ok = np.abs(k[l]+k[q]-k[j]) < 1e-9
        den = np.hypot(k, k[j]); den[den == 0] = 1
        out[j] = np.sum((-1j*(k[j]+k)/den*F*G[q])[ok])/N
    return np.fft.ifft(out).real
def M(f, g):
    F, G = np.fft.fft(f), np.fft.fft(g); m = 0*x
    for y in 2.0**np.arange(-7, 5.01, .5):
        e = np.exp(-y*np.abs(k)); m = np.maximum(m, np.fft.ifft(F*e).real*np.fft.ifft(G*e).real)
    return m
g = 1/(1+(x/1.6)**16)
for eps in [.8, .4, .2, .1, .05]:
    f = (x/eps)*np.exp(-(x/eps)**2)/eps
    print("eps %.2f   ||sup||_1 = %.3f   ||D||_1 = %.3f" % (eps, np.sum(M(abs(f), g))*h, np.sum(abs(D(f, g)))*h))
