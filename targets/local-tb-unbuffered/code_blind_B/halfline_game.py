"""Antisymmetric model on a simple random walk S stopped at 0 or at R (evidence only).

(f, A) -> (f + d, A + f - d) when S -> S+1,  (f - d, A - f - d) when S -> S-1   (T f = sum eps_k f_{k-1} - sum d_k).
V_S(f, A) = min over adapted d of E(|f_end|^s + |A_end|^s).  Printed: V_a(1, 0) for several starting heights a.
Bounded in a (for R >> a) would give (s,s)-systems for T and T* = -T while T1 = S_end - a is about -a.
usage: halfline_game.py s R iterations
"""
import sys, time
import numpy as np
s = float(sys.argv[1]); R = int(sys.argv[2]); IT = int(sys.argv[3])
G = 480
# angular grid refined near the f-axis: A/f = sinh(x)
ang = np.arange(G) * np.pi / G
m0 = np.cos(ang); o0 = np.sin(ang)
gr = (np.sqrt(5) - 1) / 2
rows = np.arange(R - 1)[:, None]


def interp(psi, X, Y):
    r2 = X * X + Y * Y
    a = np.mod(np.arctan2(Y, X), np.pi) / np.pi * G
    i = np.floor(a).astype(np.int64); f = a - i; i %= G
    return r2 ** (s / 2) * ((1 - f) * psi[rows, i] + f * psi[rows, (i + 1) % G])


end = np.abs(m0) ** s + np.abs(o0) ** s
V = np.tile(end, (R + 1, 1))
marks = [1, 2, 4, 8, 16, 32, 64, 128]
D = None; t0 = time.time()
for it in range(1, IT + 1):
    up = V[2:]; dn = V[:-2]
    def obj(d):
        return 0.5 * (interp(up, m0 + d, o0 + m0 - d) + interp(dn, m0 - d, o0 - m0 - d))
    if D is None or it % 50 == 0:
        lo = np.full((R - 1, G), -3.0); hi = np.full((R - 1, G), 3.0)
    else:
        lo = D - 0.02; hi = D + 0.02
    n = 26 if (D is None or it % 50 == 0) else 9
    x1 = hi - gr * (hi - lo); x2 = lo + gr * (hi - lo); f1 = obj(x1); f2 = obj(x2)
    for _ in range(n):
        L = f1 < f2
        hi = np.where(L, x2, hi); lo = np.where(L, lo, x1)
        y1 = hi - gr * (hi - lo); y2 = lo + gr * (hi - lo)
        f1, f2 = np.where(L, obj(y1), f2), np.where(L, f1, obj(y2)); x1, x2 = y1, y2
    D = np.where(f1 < f2, x1, x2)
    V[1:R] = np.minimum(f1, f2)
    if it in (IT // 8, IT // 4, IT // 2, IT):
        print(f's={s} R={R} it={it} t={time.time()-t0:.0f}s ' + ' '.join(f'V_{a}(1,0)={V[a,0]:.3f}' for a in marks if a < R), flush=True)
