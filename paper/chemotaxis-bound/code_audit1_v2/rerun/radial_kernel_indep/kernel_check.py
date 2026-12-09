"""Hostile audit B: independent check of Theorem K / K' (rim kernel), not derived from code_B.

Discretization (different from code_B/rim_kernel.py): node-centred finite differences for L f = (1/m)(m f')',
m(r) = r e^{H(r)-H(0)} (so the kernel w.r.t. this normalized measure equals e^{H(0)} q_u),
node masses by the trapezoid rule, edge conductances sqrt(m_i m_{i+1})/h_i (geometric mean),
reflecting at both truncation ends. Kernel at node x: sum_k e^{lam_k u} U_{xk}^2 / M_x.
Everything is computed from log m, so no overflow for gamma up to 1e6.
Usage: python kernel_check.py"""
import numpy as np

r1 = 2 ** -0.5


def Hrel(r, g):
    r = np.asarray(r, float)
    out = np.zeros_like(r)
    a = (r >= r1) & (r < 1)
    out[a] = g / 4 * (np.log(r[a]) + 1 - r[a] ** 2) - g / 8 * (1 - np.log(2))
    b = r >= 1
    out[b] = -g / 4 * np.log(r[b]) - g / 8 * (1 - np.log(2))
    return out


def grid(g, h0, rmin=2e-3, grow=1.04, hmax_in=0.01):
    # inside: from r1 downwards, spacing h0 growing to hmax_in, then geometric in log r down to rmin
    pts = [r1]
    h = h0
    while pts[-1] - h > 0.05:
        pts.append(pts[-1] - h)
        h = min(h * grow, hmax_in)
    while pts[-1] * np.exp(-0.05) > rmin:
        pts.append(pts[-1] * np.exp(-0.05))
    inside = pts[::-1]
    # outside: until H-H(0) < -60 (or r = 60 for small gamma)
    out = [r1]
    h = h0
    hmax_out = min(0.05 * g ** -0.5, 0.01) if g > 8 else 0.02
    while True:
        rn = out[-1] + h
        if Hrel(np.array([rn]), g)[0] < -60 or rn > 60:
            break
        out.append(rn)
        h = min(h * grow, hmax_out if rn < 1 else max(hmax_out, 0.02 * rn))
    return np.array(inside + out[1:])


def kernel(g, xs, us, h0):
    r = grid(g, h0)
    logm = np.log(r) + Hrel(r, g)
    hs = np.diff(r)
    logc = 0.5 * (logm[1:] + logm[:-1]) - np.log(hs)
    w = np.empty_like(r)
    w[1:-1] = 0.5 * (r[2:] - r[:-2])
    w[0] = 0.5 * hs[0]
    w[-1] = 0.5 * hs[-1]
    logM = logm + np.log(w)
    off = np.exp(logc - 0.5 * (logM[1:] + logM[:-1]))
    cM = np.exp(logc - logM[:-1])  # c_{i+1/2}/M_i
    cMp = np.exp(logc - logM[1:])  # c_{i+1/2}/M_{i+1}
    diag = np.zeros_like(r)
    diag[:-1] -= cM
    diag[1:] -= cMp
    A = np.diag(diag) + np.diag(off, 1) + np.diag(off, -1)
    lam, U = np.linalg.eigh(A)
    res = {}
    for x in xs:
        i = int(np.argmin(abs(r - x)))
        res[x] = (r[i], np.array([np.sum(U[i] ** 2 * np.exp(lam * u)) / np.exp(logM[i]) for u in us]))
    return res, len(r), np.sort(lam)[-2]


def bound(x, u, g):
    if x <= r1 + 1e-12:
        return 8 / x ** 2 + 4 / (x * np.sqrt(u))
    K = (x - r1) * np.sqrt(g)
    return np.exp(K * K / 2) * (8 / x ** 2 + 4 / (x * np.sqrt(u)))


if __name__ == "__main__":
    us = np.logspace(-7, 2, 10)
    for g in (2.0, 20.0, 1e2, 1e4, 1e6):
        xs = [0.05, 0.2, 0.5, r1, r1 + g ** -0.5, r1 + 2 * g ** -0.5] if g > 8 else [0.05, 0.2, 0.5, r1, 0.8, 1.0]
        for h0 in (min(0.02 * g ** -0.5, 2e-3), min(0.01 * g ** -0.5, 1e-3)):
            res, N, gap = kernel(g, xs, us, h0)
            print(f"gamma={g:8.0e} h0={h0:.1e} N={N} gap={-gap:.3f}")
            for x in xs:
                rx, Q = res[x]
                b = np.array([bound(rx, u, g) for u in us])
                print(f"   x={rx:.5f}: e^H0 q_u = " + " ".join(f"{q:9.4g}" for q in Q) +
                      f" | max ratio to bound = {np.max(Q / b):.3f}")
    print("u grid:", " ".join(f"{u:.0e}" for u in us))
