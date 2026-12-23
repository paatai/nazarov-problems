"""Curated by Paata Ivanisvili
The dual function T = sum_j F_j G_j of Section 2 of the report for the sets of Corollary 2, F_j built from the junctions in a window [2^j/w, w 2^j) of FIXED width only, as in the proof.
Difference to the proof (to have small constants): at junctions outside of [N/2,4N] the exponent -beta (only if beta<=1/2) or 1-beta is chosen so that the partial sums stay small; m=1; few auxiliary points.
Printed: C1 = max_j ||F_j||_inf, L2 = max_j sqrt(N)||F_j||_2, the linear leakage max lam|sum_j E_j(lam) - u/lam|, then for some eta: sup|T|, total relative error, and the resulting lower bound
(1-err)/sup|T| for int|f| / sum_{lam>=2^j0}|a_lam|/lam, for coefficients with these phases and support in {lam >= 2^j0}.
The last column is a control: the same error if the outer functions G_j have the frequencies -k in place of +k; it grows with the number of blocks."""
import numpy as np, sys
from lib import *
from all_junctions import natural
rng = np.random.default_rng(4); G = 2 ** 20; t = -.5 + np.arange(G) / G


def build(th, pat, w=8, m=1, j0=4, s0=.5, s1=.5, dec=2.):
    mb = len(th); lam = np.concatenate([th[i] + np.arange(2 ** (i + 1), 2 ** (i + 2) - 1) for i in range(mb)]); lam = lam - lam[0] + 1
    st = np.cumsum([0] + [2 ** (i + 1) - 1 for i in range(mb)])[:-1]; al = lam[st[1:]]; be = np.array([(lam[s] - lam[s - 1]) % 1 for s in st[1:]]); be[be > 1 - 1e-9] = 0
    u = {'rand': np.exp(2j * np.pi * rng.random(len(lam))), 'one': np.ones(len(lam)), 'alt': (-1.) ** np.arange(len(lam)), 'altj': np.exp(1j * np.pi * lam)}[pat]; F = []; n2 = 0.
    for j in range(j0, int(np.log2(lam[-1])) + 1):
        N = 2 ** j; I = [l for l in range(len(al)) if N / w <= al[l] < w * N]; low = max([0] + [l + 1 for l in range(len(al)) if al[l] < N / w]); c0 = lam[st[low]]
        ex = []; sig = {}; near = [l for l in I if N / 2 <= al[l] <= 4 * N]
        for l in near: ex += [l] if be[l] > .25 else []; sig[l] = (1 - be[l]) if be[l] > .25 else -be[l]
        tot = sum(sig.values())
        for l in sorted([l for l in I if l not in near], key=lambda l: abs(np.log(al[l] / N))):
            up = be[l] > .5 + 1e-9 or (be[l] > 1e-9 and abs(tot + 1 - be[l]) < abs(tot - be[l])); ex += [l] if up else []; sig[l] = 1 - be[l] if up else -be[l]; tot += sig[l]
        M = max(4, int(np.ceil(4 * (tot + m + dec)))); nus = [(c0 - (a - 1) / 4 + np.round(-N * (s0 + s1 * (a - 1)) - 2 * a), .25) for a in range(M, 0, -1)]
        f = S([q for q, _ in nus] + [al[l] for l in I], [.25] * M + [be[l] for l in I], [M + i for i, l in enumerate(I) if l in ex], m); q = (lam >= N) & (lam < 2 * N); mu = lam[q]; K = min(128 * N, G // 4)
        x, E = interpolate(f, mu, u[q] / mu, .1234567, K); _, Fj = synth(E, .1234567, K, G); F.append(Fj); n2 = max(n2, np.sqrt(N * (abs(E) ** 2).sum()))
    return lam, u, st, F, max(abs(v).max() for v in F), n2, j0


def error(T, lam, u, st, j0):
    err = 0.
    for i, s in enumerate(st):
        r = lam[s:st[i + 1]] if i + 1 < len(st) else lam[s:]; h = np.fft.ifft(T * np.exp(2j * np.pi * r[0] * t)); k = np.round(r - r[0]).astype(int)
        e = abs(h[k] * (-1.) ** (k % 2) - u[s:s + len(r)] / r) * r; e = e[r >= 2 ** j0]; err = max(err, e.max() if len(e) else 0.)
    return err


if __name__ == '__main__':
    for mb in (6, 8, 10, 12):
        for name, th in (('alternating 0,1/2', np.array([(i % 2) / 2 for i in range(mb)])), ('random', rng.random(mb))):
            for pat in ('rand', 'one', 'alt', 'altj'):
                lam, u, st, F, C1, n2, j0 = build(th, pat, **eval('dict(%s)' % (sys.argv[1] if len(sys.argv) > 1 else ''))); lin = error(sum(F), lam, u, st, j0); out = []
                for e in (.3, .1, .03, .01):
                    T = np.zeros(G, complex); tail = np.zeros(G)
                    for Fj in F[::-1]: T += Fj * np.exp(-e / C1 * natural(tail)); tail += abs(Fj)
                    sup, er = abs(T).max(), error(T, lam, u, st, j0); out.append((max(0, 1 - er) / sup, e, sup, er))
                b = max(out); T = np.zeros(G, complex); tail = np.zeros(G)
                for Fj in F[::-1]: T += Fj * np.exp(-b[1] / C1 * natural(tail, -1)); tail += abs(Fj)
                ctl = error(T, lam, u, st, j0); print(f'blocks={mb:2d} N={len(lam):5d} theta {name:18s} {pat:5s} C1={C1:7.2f} L2={n2:7.2f} linear leakage={lin:.3f} | best: eta C1={b[1]:4.2f} sup|T|={b[2]:7.2f} err={b[3]:.3f} bound {b[0]:.5f} | control {ctl:.3f}', flush=True)
