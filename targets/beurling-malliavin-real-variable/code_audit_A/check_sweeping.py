# Curated by Paata Ivanisvili
# Third reading of blind_reconstruction_A.md (N151), Lemmas 3.1 and 3.3: iterate F -> max(F, P_eps*F - eta eps), eps = 2^-k.
# Checks: J_eps decreases, int F <= int f + E(f)/(4 pi eta), (HF)' >= -eta, F = 0 at distance >= r from supp f if int F <= eta r^2/400.
import numpy as np
L, N = 256.0, 2**15; h = L/N; x = (np.arange(N)-N//2)*h; k = 2*np.pi*np.abs(np.fft.fftfreq(N, h)); eta = 1.0
P = lambda F, e: np.real(np.fft.ifft(np.exp(-e*k)*np.fft.fft(F)))
E = lambda F: 2*np.pi*np.sum(F*np.real(np.fft.ifft(k*np.fft.fft(F))))*h
def spike(a, H, s, w): return H*np.minimum(1, np.maximum(0, np.log(s/np.maximum(np.abs(x-a), 1e-12)))/w)
tests = {'log spike': spike(.3, 1.0, 1.0, 3), 'tall log spike': spike(0, 3.0, 1.0, 5), 'two spikes': spike(-3, 1, 1, 2)+spike(2, 1.5, .5, 3), 'bump': np.maximum(0, 1-x**2)**2, 'low bump': .02*np.maximum(0, 1-x**2)**2}
for name, f in tests.items():
    F = f.copy(); steps = 0; mono = True
    for j in range(0, 7):
        e = 2.0**-j; J = lambda G: np.sum((G-P(G, e))*G)*h/(2*e)+eta*np.sum(G)*h; Jold = J(F)
        for it in range(20000):
            G = np.maximum(F, P(F, e)-eta*e); d = np.max(G-F); F = G; steps += 1
            if it % 50 == 0:
                Jn = J(F); mono &= Jn <= Jold+1e-9; Jold = Jn
            if d < 1e-7*e: break
    D = np.real(np.fft.ifft(k*np.fft.fft(F))); I = np.sum(F)*h; B = np.sum(f)*h+E(f)/(4*np.pi*eta)
    s0, s1 = x[f > 0].min(), x[f > 0].max(); sup = F > 1e-4; r = max(s0-x[sup].min(), x[sup].max()-s1, 0)
    sm = np.convolve(D, np.ones(9)/9, 'same')
    print(f'{name:15s}: int f {np.sum(f)*h:.3f}, int F {I:.3f} <= bound {B:.3f}; J decreases: {mono}; min (HF)\' (averaged over 9 cells) {sm.min():.3f} >= -{eta}; F leaves supp f by {r:.2f}, allowed by Lemma 3.3: {20*np.sqrt(I/eta):.2f}; steps {steps}')
