"""Numerical test of Theorem 13 (m = 2) for fields with a non-integrable covariance; evidence only.

F has the spectral density const * 1{alpha <= |xi| <= 1}, unit variance, K(x) = O(|x|^{-3/2}); simulated on a torus of side 402 (frequencies in (1/64) Z^2).
In disjoint windows (squares of side R; discs of the same area) we count the components of {F = l} and of {F >= l} contained in the window.
Printed: Var N / area; the regression coefficient of N on I = int_window F, which should tend to c = -nu'(l) (nu = mean number per unit area, central difference);
c^2 Var I / area and the rest (Var N - c^2 Var I)/area, which should tend to sigma_o^2; skewness and excess kurtosis of N.
usage: python3 variance_windows.py alpha samples
"""
import sys, numpy as np
from scipy import ndimage
alpha, ns = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(20261222 + int(100*alpha))
n, h = 1024, np.pi/8; k = np.fft.fftfreq(n, d=h)*2*np.pi; kr = k[:n//2 + 1].copy(); kr[-1] = abs(kr[-1])
KX, KY = np.meshgrid(k, kr, indexing='ij'); r = np.hypot(KX, KY); amp = ((r <= 1 + 1e-9) & (r >= alpha - 1e-9)).astype(float); amp[0, 0] *= 1
S4, S8 = ndimage.generate_binary_structure(2, 1), ndimage.generate_binary_structure(2, 2)
def st(s): z = np.zeros((3, 3, 3), bool); z[1] = s; return z
S4, S8 = st(S4), st(S8)

def blocks(a, b): m = n//b; return a.reshape(m, b, m, b).transpose(0, 2, 1, 3).reshape(m*m, b, b)

def contained(B, struct, win, edge):
    """number of components of the sets B[i] (inside win) that do not meet the edge pixels of the window"""
    lab, k_ = ndimage.label(B & win[None], structure=struct); top = np.maximum.accumulate(lab.reshape(len(B), -1).max(1)); tot = np.diff(np.concatenate([[0], top]))
    e = np.unique(lab[:, edge]); e = e[e > 0]; idx = np.searchsorted(top, e, side='left'); return tot - np.bincount(idx, minlength=len(B))

def windows(b):
    sq = np.ones((b, b), bool); se = np.zeros((b, b), bool); se[0] = se[-1] = se[:, 0] = se[:, -1] = True
    y, x = np.mgrid[:b, :b] - (b - 1)/2; di = np.hypot(x, y) <= b/2 - .01; de = di & ~ndimage.binary_erosion(di); return {'square': (sq, se), 'disc': (di, de)}

sizes = (64, 128, 256, 512); levels = (0., .5, 1.); eps = .05; W = {b: windows(b) for b in sizes}; data = {}
for it in range(ns):
    w = np.fft.rfft2(rng.standard_normal((n, n)))*amp; F = np.fft.irfft2(w, s=(n, n)); F /= np.sqrt((amp[:, 1:-1]**2).sum()*2 + (amp[:, 0]**2).sum() + (amp[:, -1]**2).sum())/n
    for b in sizes:
        FB = blocks(F, b)
        for sh, (win, edge) in W[b].items():
            I = (FB*win[None]).sum((1, 2))*h*h; data.setdefault((b, sh, 'I'), []).append(I)
            for l in levels:
                for d in ((0.,) if b < 512 else (0., -eps, eps)):
                    if sh == 'disc' and d: continue
                    p = contained(FB > l + d, S4, win, edge); q = contained(FB <= l + d, S8, win, edge)
                    data.setdefault((b, sh, 'ES', l, d), []).append(p); data.setdefault((b, sh, 'LS', l, d), []).append(p + q)
    if it % 50 == 49: print('sample', it + 1, flush=True)
D = {key: np.array(v, float) for key, v in data.items()}
print(f"alpha={alpha} samples={ns}")
for star in ('LS', 'ES'):
    for l in levels:
        A = (512*h)**2; nup = (D[(512, 'square', star, l, eps)].mean() - D[(512, 'square', star, l, -eps)].mean())/(2*eps*A); print(f"--- {star} level {l}: nu = {D[(512, 'square', star, l, 0.)].mean()/A:.5f}, c = -nu' = {-nup:.5f}")
        for sh in ('square', 'disc'):
            for b in sizes:
                N = D[(b, sh, star, l, 0.)]; I = D[(b, sh, 'I')]; a = W[b][sh][0].sum()*h*h; N0 = N - N.mean(); v = (N0**2).mean(); vI = (I**2).mean(); cov = (N0*I).mean()
                se = v/a*np.sqrt(2/ns)*(1/np.sqrt(N.shape[1]) if N.shape[1] < 5 else .5)
                print(f"   {sh:6s} R={b*h:6.1f}: Var N/area = {v/a:.5f} (+-{se:.5f})  Cov(N,I)/Var I = {cov/vI:8.5f}  Var I/area = {vI/a:7.3f}  c^2 Var I/area = {nup**2*vI/a:.5f}  rest = {(v - nup**2*vI)/a:.5f}  skew {(N0**3).mean()/v**1.5:6.3f} exc.kurt {(N0**4).mean()/v**2 - 3:6.3f}")
