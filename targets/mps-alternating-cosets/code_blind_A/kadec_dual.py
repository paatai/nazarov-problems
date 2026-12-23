"""Curated by Paata Ivanisvili
Blind reconstruction A2 (second result), Lemma 2 and the dual function T: frequencies mu_n = n + delta_n, |delta_n| <= ell < 1/4 (evidence only).
E = (D/D_*) E0[w] at x in 1/2+Z, S_0 = sin(pi x) prod (x-mu_n)/(x-n), D (evaluated at x+1e-7, to avoid the poles of single Gamma factors) from 8 auxiliary points -(1+a)N/2 on the negative axis (in the proof: points in [-4N,-2N]).
Part 1: one block, delta = random / step at 1.4N (both signs) / two residues with random runs.   Part 2: all blocks together, T = sum F_j G_j."""
import numpy as np
from lib import *
from all_junctions import natural
rng = np.random.default_rng(3)


class K:
    def __init__(s, d, Kx):                                                 # d[n-1] = delta_n, n=1..len(d)
        s.n = np.arange(1, len(d) + 1); s.mu = s.n + d; s.x = .5 + np.arange(-Kx, Kx); s.Kx = Kx; B = np.flatnonzero(d != 0); L = np.zeros(2 * Kx)
        for c in np.array_split(np.arange(2 * Kx), max(1, 2 * Kx * len(B) // 2 ** 25)): L[c] = np.log(np.abs((s.x[c, None] - s.mu[B]) / (s.x[c, None] - s.n[B]))).sum(1)
        s.lS = L; A = np.abs(s.mu[:, None] - s.mu[B]); C = np.abs(s.mu[:, None] - s.n[B]); A[B, np.arange(len(B))] = 1; C[B, np.arange(len(B))] = 1
        s.lSp = (np.log(A) - np.log(C)).sum(1) + np.log(np.where(d != 0, np.abs(np.sin(np.pi * s.mu)) / np.where(d != 0, np.abs(d), 1), np.pi))   # log|S_0'(mu_n)|, sign (-1)^n

    def F(s, N, val, G):                                                    # val on R = {N <= mu_n < 2N}
        R = np.flatnonzero((s.mu >= N) & (s.mu < 2 * N)); nus = [-(a - 1) / 4 + np.round(-N * (1 + a) / 2) for a in range(8, 0, -1)]; f = S(nus, [.25] * 8, [])
        xe = s.x + 1e-7; lb, sb = f.logB(xe); D = sb * np.exp(lb) * f.sine(xe) / np.sin(np.pi * s.x); l2, s2 = f.logB(np.array([2. * N])); D *= s2[0] / np.exp(l2[0]) * np.sign(np.sin(np.pi * (2 * N - nus[-1] + .5)))
        lm, sm = f.logB(s.mu[R]); w = val * np.exp(l2[0] - lm); m0 = s.lSp[R].min(); c = w * (-1.) ** s.n[R] * np.exp(m0 - s.lSp[R]); tot = np.zeros(len(s.x), complex)
        for q in np.array_split(np.arange(len(s.x)), max(1, len(s.x) * len(R) // 2 ** 24)): tot[q] = (c / (s.x[q, None] - s.mu[R])).sum(1)
        E0 = tot * np.exp(s.lS - m0) * np.sin(np.pi * s.x); E = D * E0; return R, E, E0, synth(E, .5, s.Kx, G)[1]


def pattern(name, ell, nmax, N):
    n = np.arange(1, nmax + 1)
    if name == 'random': return rng.uniform(-ell, ell, nmax)
    if name == 'step+': return ell * np.sign(n - 1.4 * N)
    if name == 'step-': return -ell * np.sign(n - 1.4 * N)
    d = np.empty(nmax); i = 0; sg = 1
    while i < nmax: k = int(rng.integers(1, 12)); d[i:i + k] = sg * ell; i += k; sg = -sg
    return d


if __name__ == '__main__':
    print('Part 1. entries: sqrt(N)||F0||_2, ||F0||_inf | sqrt(N)||F||_2, ||F||_inf, error of (b)')
    for ell in (.1, .2, .24):
        for name in ('random', 'step+', 'step-', 'runs'):
            out = []
            for N in (64, 256, 512):
                Kx = 24 * N; k = K(pattern(name, ell, 3 * N, N), Kx); G = 4 * Kx; R = np.flatnonzero((k.mu >= N) & (k.mu < 2 * N)); best = np.zeros(5)
                for pat in ('alt', 'one', 'rand'):
                    u = {'alt': (-1.) ** R, 'one': np.ones(len(R)), 'rand': np.exp(2j * np.pi * rng.random(len(R)))}[pat]; _, E, E0, F = k.F(N, u / k.mu[R], G); F0 = synth(E0, .5, Kx, G)[1]
                    t = -.5 + np.arange(G) / G; T = rng.choice(len(k.mu), 40, replace=False); v = np.zeros(len(k.mu), complex); v[R] = u / k.mu[R]
                    er = max(abs((F * np.exp(2j * np.pi * k.mu[i] * t)).mean() - v[i]) * k.mu[i] for i in T)
                    best = np.maximum(best, [np.sqrt(N * (abs(E0) ** 2).sum()), abs(F0).max(), np.sqrt(N * (abs(E) ** 2).sum()), abs(F).max(), er])
                out.append('N=%4d: %5.2f %7.2f | %6.2f %6.2f (%.0e)' % ((N,) + tuple(best)))
            print(f'ell={ell:4.2f} {name:7s}', '   '.join(out), flush=True)
    print('Part 2. blocks 2^4..2^J: C1, linear error, then sup|T|, total relative error for eta C1 = 0.1, and the control with frequencies -k in G_j')
    G = 2 ** 19; t = -.5 + np.arange(G) / G
    for J in (7, 8, 9, 10):
        for ell, name in ((.2, 'random'), (.2, 'runs'), (.24, 'runs')):
            nmax = 2 ** (J + 1); k = K(pattern(name, ell, nmax, 2 ** 6), 24 * 2 ** J); u = {0: (-1.) ** k.n}[0]; Fs = [k.F(2 ** j, (u / k.mu)[(k.mu >= 2 ** j) & (k.mu < 2 ** (j + 1))], G)[3] for j in range(4, J + 1)]; C1 = max(abs(f).max() for f in Fs)
            I = np.flatnonzero((k.mu >= 16) & (k.mu < 2 ** (J + 1))); I = rng.choice(I, min(len(I), 150), replace=False)

            def err(T): return max(abs((T * np.exp(2j * np.pi * k.mu[i] * t)).mean() * k.mu[i] - u[i]) for i in I)
            res = [err(sum(Fs))]
            for side in (1, -1):
                T = np.zeros(G, complex); tail = np.zeros(G)
                for f in Fs[::-1]: T += f * np.exp(-.1 / C1 * natural(tail, side)); tail += abs(f)
                res += [abs(T).max(), err(T)]
            print(f'J={J:2d} ell={ell:.2f} {name:7s} C1={C1:7.2f} linear={res[0]:.4f} sup|T|={res[1]:7.2f} err={res[2]:.3f} control={res[4]:.3f}', flush=True)
