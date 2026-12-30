# Curated by Paata Ivanisvili
# T67, Theorem 6: own generator of certificates (linear programming), one piecewise linear phi for each rectangle of the (t,zeta)-region.
# Output: a text file of integers for verify_T6.cpp.  usage: python3 gen_T6.py d outfile
import sys, os, ctypes, numpy as np
from math import gamma, sqrt, pi, floor, ceil
from multiprocessing import Pool
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack, csr_matrix
u = lambda x: np.unique(np.round(np.asarray(x) * 1024).astype(np.int64))
AN = u(np.concatenate([np.linspace(0, .7, 34), np.linspace(.7, 1.4, 45), 1.4 * (20 / 1.4) ** (np.arange(1, 37) / 36)]))
BN = u(np.concatenate([np.linspace(0, .12, 9), np.linspace(.12, 1.5, 64), 1.5 * (20 / 1.5) ** (np.arange(1, 45) / 44)]))
AL, BE = AN / 1024, BN / 1024; NA, NB = len(AN), len(BN); KV = NA + NB - 1; SA, SB = 8, 4
ALLN = np.concatenate([-BE[:0:-1], AL]); IDX = np.concatenate([np.arange(NA + NB - 2, NA - 1, -1), np.arange(NA)])
lib = ctypes.CDLL(os.path.abspath('libver.so')); lib.check.restype = ctypes.c_double; LLP = ctypes.POINTER(ctypes.c_longlong)
ptr = lambda a: a.ctypes.data_as(LLP)
lib.set_nodes(NA, ptr(AN), NB, ptr(BN))


def Jmat():
    m = ALLN; K = len(m); D = np.zeros((K, K)); h = np.diff(m)
    for i in range(K):
        if i > 0: D[i, i] -= 1 / h[i - 1]; D[i, i - 1] += 1 / h[i - 1]
        else: D[i, i] -= 1 / m[0]
        if i < K - 1: D[i, i] -= 1 / h[i]; D[i, i + 1] += 1 / h[i]
        else: D[i, i] += 1 / m[-1]
    B = np.zeros(K); B[0] = .5 / m[0]; B[-1] = .5 / m[-1]; A = -.5 * (np.abs(m)[:, None] * D).sum(0); A[NB - 1] += 1
    return D, A, B


D_, A_, B_ = Jmat()
Jrows = lambda taus: .25 * np.sqrt(np.maximum(0, 1 - 2 * np.outer(taus, ALLN) + ALLN ** 2)) @ D_ + .5 * A_ + .5 * np.outer(taus, B_)


def cells(n, c):
    i, j = np.meshgrid(np.arange(NA - 1), np.arange(NB - 1), indexing='ij'); i = i.ravel(); j = j.ravel(); k = (i + j) > 0; i = i[k]; j = j[k]
    cr = (AL[i] < c + BE[j + 1] / n) & (AL[i + 1] > c + BE[j] / n); o = np.ones(cr.sum()); o1 = np.ones((~cr).sum())
    P = [(i[~cr], j[~cr], 0 * o1, 0 * o1, o1, o1)] + [(i[cr], j[cr], p / SA * o, q / SB * o, o / SA, o / SB) for p in range(SA) for q in range(SB)]
    I, J, X, Y, WX, WY = [np.concatenate(z) for z in zip(*P)]
    ha = np.diff(AL)[I] * WX; hb = np.diff(BE)[J] * WY; a0 = AL[I] + X * np.diff(AL)[I]; b0 = BE[J] + Y * np.diff(BE)[J]
    br1 = a0 + ha / 2 >= c + (b0 + hb / 2) / n; corr = np.where(br1, ha ** 2 + (1 - 1 / n) * hb ** 2, hb ** 2) / 4
    return [np.concatenate(z) for z in zip(*[(I, J, X + a * WX, Y + b * WY, br1, corr) for a in (0, 1) for b in (0, 1)])]


def lp(n, c, t, ntau=65, marg=3e-7):
    taus = -t + (1 + t) * (1 - np.cos(np.linspace(0, np.pi, ntau))) / 2; R = Jrows(taus)
    I, J, x, y, br1, corr = cells(n, c); al = AL[I] * (1 - x) + AL[I + 1] * x; be = BE[J] * (1 - y) + BE[J + 1] * y; s = al + be
    W = np.where(br1, al + (1 - 1 / n) * be, c + be) - corr / s - marg; r = np.arange(len(I)); vb = lambda j: np.where(j == 0, 0, NA - 1 + j)
    M = coo_matrix((np.r_[be / s * (1 - x), be / s * x, al / s * (1 - y), al / s * y], (np.r_[r, r, r, r], np.r_[I, I + 1, vb(J), vb(J + 1)])), shape=(len(I), KV + 2)).tocsr()
    h1, h2 = AL[1], BE[1]; hh = h1 * h2 / (h1 + h2); T = np.zeros((3, KV + 2)); T[0, 0] = 1; T[1, NA - 1] = 1 / AL[-1]; T[1, KV - 1] = 1 / BE[-1]
    T[2, 0] = 1 - hh / h1 - hh / h2; T[2, 1] = hh / h1; T[2, NA] = hh / h2
    Q = np.zeros((len(taus), KV + 2)); Q[:, IDX] = -R; Q[:, KV] = taus; Q[:, KV + 1] = 1
    res = linprog(np.r_[np.zeros(KV + 1), -1], A_ub=vstack([csr_matrix(Q), M, csr_matrix(T)]), b_ub=np.r_[np.zeros(len(taus)), W, c - 1e-6, 2 - 1 / n + 2 * sqrt(1 - 1 / n) - 1e-3, c + hh - 1e-6], bounds=[(None, None)] * (KV + 2), method='highs')
    return res.x[:KV], res.x[KV], res.x[KV + 1]


theta = lambda d: gamma(d / 2) / (sqrt(pi) * gamma((d + 1) / 2)) / (d - 2)


def work(a):
    d, T0, T1, Z0, Z1 = a; n = d - 1; f, C, v = lp(n, (d - 2) / n * Z0 / 1e7, T1 / 1e5); g = np.round(f * 2 ** 30).astype(np.int64); F = g[:NA].copy(); E = np.concatenate([g[:1], g[NA:]]).copy(); Ci = int(round(C * 2 ** 30))
    ex = lib.check(d, ctypes.c_longlong(T0), ctypes.c_longlong(T1), ctypes.c_longlong(Z0), ctypes.c_longlong(Z1), ptr(F), ptr(E), ctypes.c_longlong(Ci)); return a, ex, F, E, Ci


if __name__ == '__main__':
    d = int(sys.argv[1]); th = theta(d); zb = floor((1 - th) * 1e7) - 5; ztop = lambda T: 10 ** 7 + ceil(100 * (10 ** 5 - T) / (d - 2)); todo = []
    TS = list(range(0, 90000, 1000 if d == 10 else 3000)) + [90000, 91500, 93000, 94500]
    for T0, T1 in zip(TS[:-1], TS[1:]):
        z = ztop(T0); w = 8000 if d == 10 else 40000
        while z > zb: z1 = max(zb, z - w); todo.append((d, T0, T1, z1, z)); z = z1; w = int(w * 1.7)
    out = open(sys.argv[2], 'w'); print('Curated by Paata Ivanisvili', file=out); print(d, NA, NB, file=out); print(*AN, file=out); print(*BN, file=out); ok = 0; worst = 9; lps = 0
    with Pool(8) as pool:
        while todo:
            nxt = []; cnt = {}
            for a, ex, F, E, C in pool.imap_unordered(work, todo, chunksize=1):
                lps += 1; _, T0, T1, Z0, Z1 = a
                if ex > 0: ok += 1; worst = min(worst, ex); print(T0, T1, Z0, Z1, C, *F, *E[1:], file=out); continue
                cnt[ex] = cnt.get(ex, 0) + 1
                if Z1 - Z0 < 500 and T1 - T0 < 60: print('OPEN', a, ex, flush=True); continue
                if (T1 - T0) * 100 / (d - 2) > 1.3 * (Z1 - Z0): m = (T0 + T1) // 2; nxt += [(d, T0, m, Z0, Z1), (d, m, T1, Z0, Z1)]
                else: m = (Z0 + Z1) // 2; nxt += [(d, T0, T1, Z0, m), (d, T0, T1, m, Z1)]
            todo = [(d, a, b, p, min(q, ztop(a))) for _, a, b, p, q in nxt if p < ztop(a)]; print('d=%d: %d accepted, %d to be divided, failures by code %s' % (d, ok, len(todo), cnt), flush=True)
    out.close(); print('d=%d: %d rectangles, %d linear programs, nodes %d+%d, smallest excess %.3e' % (d, ok, lps, NA, NB, worst))
