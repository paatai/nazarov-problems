"""Audit B, illustration for constructor_A4.md: semidiscrete polymer on Z^3 (box 96^3, dt=0.1).  For the end points e=(0,0), (y,0), y=e_1, the
normalised quotient K(x) = calZ^{y,0}_{x,-T}/calZ^{0,0}_{x,-T} is computed for all start points x; Theorem 10 (ii): K(x) -> G_lambda(y,0), x/T -> -v(lambda)."""
import sys
import numpy as np
from scipy.fft import rfftn, irfftn
from scipy.special import ive
L, dt, d = 96, .1, 3
beta, seed = float(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
th = 2 * np.pi * np.fft.fftfreq(L); tr = 2 * np.pi * np.fft.rfftfreq(L)
sym = np.exp(dt / d * (np.cos(th)[:, None, None] + np.cos(th)[None, :, None] + np.cos(tr)[None, None, :] - 3))
c = L // 2; u = np.zeros((2, L, L, L)); u[0, c, c, c] = 1; u[1, c + 1, c, c] = 1
g = np.arange(L) - c; X = np.stack(np.meshgrid(g, g, g, indexing='ij'))
p1 = lambda t, k: ive(np.abs(k), t / d)
print(f'beta={beta}, seed={seed}, beta^2 G={beta**2 * .75819:.3f}')
n = 0
for T in (4, 8, 16, 32, 64, 128):
    while n < round(T / dt):
        W = np.exp(beta * np.sqrt(dt) * rng.standard_normal((L, L, L)) - beta**2 * dt / 2)
        for a in range(2): u[a] = irfftn(rfftn(u[a], workers=2) * sym, s=(L, L, L), workers=2) * W
        n += 1
    q = [u[0] / (p1(T, g)[:, None, None] * p1(T, g)[None, :, None] * p1(T, g)[None, None, :]),
         u[1] / (p1(T, g - 1)[:, None, None] * p1(T, g)[None, :, None] * p1(T, g)[None, None, :])]
    K, Z = np.log(q[1] / q[0]), np.log(q[0]); row = []
    for v in (0., .25):
        R = 1.5 * np.sqrt(T / d) if v == 0 else np.sqrt(T / d)
        S = ((X[0] + v * T)**2 + X[1]**2 + X[2]**2) <= max(R, 1.8)**2
        row.append(f'v={v}: #x={S.sum():5d} mean lnK={K[S].mean():+.3f} sd={K[S].std():.3f} max-min={np.ptp(K[S]):.3f} (sd lnZ={Z[S].std():.3f}, max-min={np.ptp(Z[S]):.2f})')
    print(f'T={T:4d}  ' + '  |  '.join(row), flush=True)
