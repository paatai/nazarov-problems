"""S3 evidence: right derivative of log||grad theta(t)||_inf at t=0 for theta0 = (M/2)(f(x1)-f(x2)), f = sin x + cos(2x)/4.

(1) Exact instantaneous rate at the maximisers of |grad theta0| (spectral, machine precision), compared with +-M/8 - 4/3.
(2) Short-time RK4 integration of critical SQG; finite-difference slope of log||grad theta||_inf, compared with M/8 - 4/3.
"""
import numpy as np
from spec import Grid, rk4, gradmax

N = 96  # divisible by 12, so -pi/6 and -5pi/6 are grid points
g = Grid(N)


def datum(M):
    f = lambda x: np.sin(x) + 0.25 * np.cos(2 * x)
    return 0.5 * M * (f(g.x1) - f(g.x2))


def instantaneous(M):
    th = datum(M)
    F = g.fft(th)
    t1, t2 = g.grad(F)
    G2 = t1 ** 2 + t2 ** 2
    du = g.grad_u(F)
    L1, L2 = g.ifft(g.kk * 1j * g.k1 * F), g.ifft(g.kk * 1j * g.k2 * F)
    strain = (t1 * du[0][0] * t1 + t1 * du[0][1] * t2 + t2 * du[1][0] * t1 + t2 * du[1][1] * t2)
    rate = -(strain + t1 * L1 + t2 * L2) / np.where(G2 > 0, G2, 1)
    gmax = G2.max()
    idx = np.argwhere(G2 > gmax * (1 - 1e-12))
    pts = [(2 * np.pi * i / N, 2 * np.pi * j / N, rate[i, j]) for i, j in idx]
    return np.sqrt(gmax), pts, np.abs(th).max()


print("(1) instantaneous rates at the maximisers")
for M in [1.0, 8.0, 32 / 3, 16.0]:
    gm, pts, amp = instantaneous(M)
    print(f"M={M:8.4f}  ||theta0||_inf={amp:.12f}  ||grad||={gm:.12f} (3sqrt6/8 M={3*np.sqrt(6)/8*M:.12f})"
          f"  #max={len(pts)}  predicted diag={M/8-4/3:+.12f} offdiag={-M/8-4/3:+.12f}")
    for x1, x2, r in pts:
        print(f"      (x1,x2)=({x1/np.pi:.4f}pi,{x2/np.pi:.4f}pi)  rate={r:+.12f}")

print("(2) finite-difference slopes from RK4 runs (refined sup over 384^2 grid)")
for M in [8.0, 10.0, 32 / 3, 11.5, 16.0]:
    F0 = g.fft(datum(M))
    G0 = gradmax(g, F0, refine=384)
    out = []
    for T in [4e-3, 2e-3, 1e-3]:
        n = 40
        F = rk4(g, F0, T / n, n)
        out.append((np.log(gradmax(g, F, refine=384)) - np.log(G0)) / T)
    rich = 2 * out[2] - out[1]
    print(f"M={M:8.4f} slopes(T=4e-3,2e-3,1e-3)={out[0]:+.6f},{out[1]:+.6f},{out[2]:+.6f}  Richardson={rich:+.6f}"
          f"  predicted M/8-4/3={M/8-4/3:+.6f}")
