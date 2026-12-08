"""Fixed-w versus free-w test of Prop 6 (constructor_A.md), cw-distance parametrisation.

r_K(theta) = 1 + v(theta) + w(theta), v: modes = 0 mod 4 (cos and sin), w: modes = 2 mod 4.
w = delta*sin(2 theta) + (free modes 6, 10, ... only if FREE=1).
Equations: Fourier modes = 2 mod 4 of ell = r + r o sigma (sigma^{-1} = id - 2 arctan r), up to MEQ.
Usage: python fixed_w_test.py K FREE delta1 delta2 ...
"""
import sys
import numpy as np

K = int(sys.argv[1])
FREE = int(sys.argv[2])
deltas = [float(x) for x in sys.argv[3:]]
NG = 2048
MEQ = 12 * K + 8
th = 2 * np.pi * np.arange(NG) / NG
mv = 4 * np.arange(1, K + 1)
mw = 4 * np.arange(1, K + 1) + 2


def unpack(x):
    a0 = x[0]
    a = x[1:K + 1]
    b = x[K + 1:2 * K + 1]
    if FREE:
        c = x[2 * K + 1:3 * K + 1]
        d = x[3 * K + 1:4 * K + 1]
    else:
        c = np.zeros(K)
        d = np.zeros(K)
    return a0, a, b, c, d


def rfun(x, delta, p):
    a0, a, b, c, d = unpack(x)
    P = np.outer(p, mv)
    Q = np.outer(p, mw)
    r = 1 + a0 + delta * np.sin(2 * p) + np.cos(P) @ a + np.sin(P) @ b + np.cos(Q) @ c + np.sin(Q) @ d
    rp = 2 * delta * np.cos(2 * p) - np.sin(P) @ (a * mv) + np.cos(P) @ (b * mv) \
        - np.sin(Q) @ (c * mw) + np.cos(Q) @ (d * mw)
    return r, rp


def ell(x, delta):
    phi = th + np.pi / 2
    for _ in range(60):
        r, rp = rfun(x, delta, phi)
        g = phi - 2 * np.arctan(r) - th
        dphi = g / (1 - 2 * rp / (1 + r * r))
        phi = phi - dphi
        if np.max(np.abs(dphi)) < 1e-15:
            break
    r0, _ = rfun(x, delta, th)
    r1, _ = rfun(x, delta, phi)
    return r0 + r1


eqm = np.array([m for m in range(2, MEQ, 4)])


def residual(x, delta):
    L = np.fft.rfft(ell(x, delta)) / NG
    z = L[eqm]
    return np.concatenate([z.real, z.imag])


nun = (4 * K + 1) if FREE else (2 * K + 1)
x = np.zeros(nun)
modes = np.concatenate([[0], mv, mv] + ([mw, mw] if FREE else []))
Wd = (1.0 + modes) ** 4.0
for delta in deltas:
    if not np.any(x):
        x[0] = delta ** 2 / 12
        x[1] = -delta ** 2 / 12
        x[K + 1] = -delta ** 2 / 2
    for it in range(40):
        F = residual(x, delta)
        J = np.empty((F.size, nun))
        h = 1e-7
        for j in range(nun):
            e = np.zeros(nun)
            e[j] = h
            J[:, j] = (residual(x + e, delta) - residual(x - e, delta)) / (2 * h)
        sw, *_ = np.linalg.lstsq(J / Wd[None, :], -F, rcond=1e-13)
        step = sw / Wd
        x = x + step
        if np.max(np.abs(step)) < 1e-16:
            break
    F = residual(x, delta)
    a0, a, b, c, d = unpack(x)
    tail_v = np.max(np.hypot(a[-3:], b[-3:]))
    tail_w = np.max(np.hypot(c[-3:], d[-3:])) if FREE else 0.0
    print(f"K={K} FREE={FREE} delta={delta:g} its={it+1} max|ell_m| (m=2 mod 4,<{MEQ}) = {np.max(np.abs(F)):.3e}"
          f"  |v_top3|={tail_v:.2e} |w_top3|={tail_w:.2e}", flush=True)
