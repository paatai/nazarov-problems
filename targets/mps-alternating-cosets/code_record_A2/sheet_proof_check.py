"""Curated by Paata Ivanisvili
Numerical test of the proof of Theorem F on the sheet N138 (evidence only; the proof does not use it).
V_k(y) = sum_{|m|<D} w_m/(y+2D+m) * sum_{|m|<D} w_m/(y+5D+m), w_m = 1-|m|/D, D = 2^k.
Part 1: the bounds  (D/(y+6D))^2 <= V_k(y) <= (D/(y+D))^2 for y >= 0  and  |V_k(y)| (1+|y|/D)^2 / (1+1/dist(y,Z)) <= C for y < 0.
Part 2: the functions E_k = V_k F_k for the data 1/lambda with arbitrary phases on one block, on a finite section of the sequence (mu_n):
        2^(k/2) ||T_k||_2 / A (random phases), sup |T_k| / A (maximum over all phases), the constant of the decay (E_k(lambda+l))_l, errors on Lambda, type."""
import os; os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np
def V(y, k):
    D = 2 ** k; m = np.arange(-D + 1, D); w = 1 - np.abs(m) / D; y = np.atleast_1d(np.asarray(y, float)); out = np.empty(len(y))
    for i in range(0, len(y), 4000):
        Y = y[i:i + 4000, None]; out[i:i + 4000] = (w / (Y + 2 * D + m)).sum(1) * (w / (Y + 5 * D + m)).sum(1)
    return out
def part1():
    rnd = np.random.default_rng(1)
    for k in range(0, 12):
        D = 2 ** k; y = np.r_[0, np.geomspace(1e-3, 1e4 * D, 3000)]; v = V(y, k); lo = (v / (D / (y + 6 * D)) ** 2).min(); up = (v / (D / (y + D)) ** 2).max()
        y = -np.r_[rnd.uniform(0, 9 * D, 6000), np.arange(1, min(7 * D, 3000)) + 1e-4, np.arange(1, min(7 * D, 3000)) + .5, np.geomspace(9 * D, 1e4 * D, 500) + 1e-3]
        d = np.abs(y - np.rint(y)); neg = (np.abs(V(y, k)) * (1 + np.abs(y) / D) ** 2 / (1 + 1 / np.maximum(d, 1e-12))).max()
        print("k=%2d  y>=0: min V/lower = %.3f (>=1), max V/upper = %.3f (<=1);  y<0: constant %.2f" % (k, lo, up, neg), flush=True)
def part2():
    rnd = np.random.default_rng(2)
    for l in (.05, .15, .2, .24):
        A = 1 / (np.cos(np.pi * l) - np.sin(np.pi * l))
        for name in ("random signs", "runs of 4", "one step", "iid, gaps"):
            res = np.zeros(6)
            for k in (0, 1, 2, 3, 4, 5, 6):
                D = 2 ** k; top = 6 * D + 8; X = 9 * D + 40; n = np.arange(1, top + 1)
                if name == "iid, gaps": n = n[np.r_[True, rnd.random(len(n) - 1) < .6]]; de = rnd.uniform(-l, l, len(n))
                elif name == "random signs": de = l * rnd.choice([-1, 1], len(n))
                elif name == "runs of 4": de = l * (-1.) ** (n // 4)
                else: de = np.where(n < 1.5 * D, l, -l)
                keep = [0]
                for i in range(1, len(n)):
                    if n[i] + de[i] - n[keep[-1]] - de[keep[-1]] >= 1 - 1e-12: keep.append(i)
                n, de = n[keep], de[keep]; lam = n + de; z = np.arange(-X, X + top + 1).astype(float); pos = n + X; z[pos] = lam
                J = np.flatnonzero((lam >= D) & (lam < 2 * D)) if k else np.flatnonzero(lam < 2)
                if len(J) == 0: continue
                G = np.linalg.inv(np.sinc(z[:, None] - z[None, :])); c = G[:, pos[J]] / V(lam[J], k) / lam[J]
                ev = lambda y: V(y, k)[:, None] * (np.sinc(np.asarray(y)[:, None] - z[None, :]) @ c)
                ys = np.arange(-X, X + top) + .5; E = ev(ys); t = np.linspace(-.5, .5, 801); sup = np.abs(np.exp(-2j * np.pi * np.outer(t, ys)) @ E).sum(1).max()
                nrm = max(np.linalg.norm(E @ np.exp(2j * np.pi * rnd.random(len(J)))) for _ in range(20)); I = np.zeros((len(lam), len(J))); I[J, np.arange(len(J))] = 1 / lam[J]
                err = np.abs(ev(lam + 1e-9) - I).max(); dec = 0
                hi = lam[lam >= 2 * D]
                for y in hi[:: max(1, len(hi) // 6)]:
                    Y = y + np.arange(0, int(X + top - y)) + 1e-9; dec = max(dec, (y / D) ** 2 * 2 ** (k / 2) * max(np.linalg.norm(ev(Y) @ np.exp(2j * np.pi * rnd.random(len(J)))) for _ in range(5)))
                yt = rnd.uniform(-X / 3, X / 3, 30); typ = np.abs(np.sinc(yt[:, None] - ys[None, :]) @ E - ev(yt)).max(); res = np.maximum(res, [2 ** (k / 2) * nrm, sup, dec, err, typ, len(J)])
            print("l=%.2f A=%6.2f %-13s max over k=0..6:  2^(k/2)||T_k||/A = %.2f  sup|T_k|/A = %.2f  decay/A = %.2f   (errors on Lambda %.0e, type %.0e)" % (l, A, name, res[0] / A, res[1] / A, res[2] / A, res[3], res[4]), flush=True)
part1(); part2()
