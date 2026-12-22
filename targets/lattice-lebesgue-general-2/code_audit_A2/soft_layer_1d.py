"""Curated by Paata Ivanisvili
Audit of N223, part 2, Theorem M, dimension 1: own implementation with other parameters (other bump, other cut-off, three steps).
theta_{i+1}(x) = Phi(M_{i+1} x, theta_i(x)), Phi(u,t) = rho-mass of the arc [u-t, u].  Checked:
 (1) ||theta_{i+1}||_A <= B_{i+1} = ||theta_i||_A + sum_{m != 0} ||c_m(theta_i)||_A for every M_{i+1} (B does not contain M_{i+1});
 (2) the part of the transform of theta_{i+1} - theta_i in |xi| <= M_{i+1}/2 tends to 0;   (3) |S_{i+1}| / |S_i| -> at most 4r;
 (4) theta_{i+1} = theta_i where theta_i is 0 or 1;  (5) int_{|xi|<=N} |hat 1_W| for W = {theta_3 = 1} against N, and against an interval."""
import numpy as np
r = 1 / 12; n = 2 ** 23; Lx = 5.0; h = Lx / n; x = -Lx / 2 + h * np.arange(n)
v = np.linspace(-r, r, 40001); bump = np.where(abs(v) < r * (1 - 1e-12), np.exp(-.7 / np.maximum(1 - (v / r) ** 2, 1e-12)), 0.0)
cum = np.concatenate([[0.0], np.cumsum((bump[1:] + bump[:-1]) / 2)]); cum /= cum[-1]
mass = lambda y: np.floor(y + .5) + np.interp(y - np.floor(y + .5), v, cum, left=0.0, right=1.0)      # rho-mass of (-1/2, y], with multiplicity
Phi = lambda u, t: mass(u) - mass(u - t)
f = lambda s: np.where(s > 0, np.exp(-1 / np.maximum(s, 1e-300)), 0.0)
eta = f(2 - abs(x)) / (f(2 - abs(x)) + f(abs(x) - 1)); eta[abs(x) <= 1] = 1
xi = np.fft.rfftfreq(n, d=h); w = np.full(len(xi), 2.0); w[0] = 1; w[-1] = 1
A = lambda g, N=np.inf: (w * abs(np.fft.rfft(g)) * h)[xi <= N].sum() / Lx                              # real functions
rho_hat = lambda m: (bump * np.exp(-2j * np.pi * m * v)).sum() / bump.sum()


def B(th):                                                                                             # complex-valued g_m: full transform
    s = A(th); xa = np.fft.fftfreq(n, d=h)
    for m in range(1, 200):
        if abs(rho_hat(m)) < 1e-7: break
        s += 2 * (abs(np.fft.fft(rho_hat(m) * (1 - np.exp(-2j * np.pi * m * th)) / (2j * np.pi * m))) * h).sum() / Lx
    return s, m


soft = lambda th: ((th > 0) & (th < 1)).mean() * Lx
th = eta; print(f'r = 1/12, 4r = {4*r:.3f};  ||theta_0||_A = {A(th):.3f}, |S_0| = {soft(th):.3f}')
for i, tries in enumerate(((8, 16, 32), (128, 512, 2048), (8192, 65536))):
    b, m = B(th); print(f'step {i+1}: B = {b:.3f} (m < {m})')
    for M in tries:
        new = Phi(M * x, th); new = np.where(th <= 0, 0, np.where(th >= 1, 1, np.clip(new, 0, 1))); chk = np.abs(Phi(M * x, th) - th)[(th <= 0) | (th >= 1)].max()
        print(f'   M = {M:6d}: ||theta||_A = {A(new):8.3f} <= B: {A(new) <= b}   low part {A(new - th, M / 2):.2e}   |S_new|/|S_old| = {soft(new)/soft(th):.3f}   change on the hard set {chk:.1e}', flush=True)
    th = new
W = (th >= 1).astype(float); I = (abs(x) < W.sum() * h / 2).astype(float); print(f'|W| = {W.sum()*h:.4f}, number of intervals of W: {int((np.diff(W) > 0).sum())}')
for N in (4, 16, 64, 256, 1024, 4096, 16384, 32768, 131072): print(f'   N = {N:6d}: W {A(W, N):7.3f}   interval of the same length {A(I, N):6.3f}')
