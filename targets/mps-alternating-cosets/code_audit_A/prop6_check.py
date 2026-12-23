# Curated by Paata Ivanisvili
"""Proposition 6 of constructor_A.md: T_k from samples of E_k on one coset theta + Z (Parseval and sampling theorem on an interval of length 1).  Evidence only.
Checked: (1) the samples on theta + Z reproduce E_k at other points, in particular E_k = b on J_k and 0 on the rest of Lambda: this tests that E_k has type exactly pi;
(2) sup over flat data |b| <= 2^-k of 2^(k/2) ||T_k||_2 (ascent) and max|T_k|; (3) the decay constant in (4.1)."""
import numpy as np, sys
from genfun import *
rng = np.random.default_rng(2)
def run(kind, s, ks, A0=32.0):
    L, G = dyadic(s, kind, rng); c = Chain(L, G, A0); lam, rk = c.lam, c.rank
    for k in ks:
        c.setk(k); J = (rk >= 2**k) & (rk < 2**(k + 1)); lj = lam[J]
        if not len(lj): continue
        h = 1e-5; ls, ss = c.S(lj + h); dS = ss*np.exp(ls)/h                                    # S_k'(lambda)
        N = 40*2**(k + 1); th = .37; y = np.arange(-N, N) + th; y = y[y > -.9*c.M] if N > .9*c.M else y; lS, sS = c.S(y); Sy = sS*np.exp(lS)
        A = Sy[:, None]/(y[:, None] - lj[None])/dS[None]                                        # b -> samples of E_k
        Q = A.T@A; best = 0
        for tr in range(6):
            b = np.exp(2j*np.pi*rng.random(len(lj))) if tr else 1.0*np.sign(dS) + 0j
            for it in range(60): b = Q@b; b /= np.maximum(np.abs(b), 1e-300)
            v = np.sqrt(np.real(b.conj()@Q@b))
            if v > best: best, bb = v, b
        E = A@(bb*2.0**-k); t = np.fft.ifft(np.concatenate([E, np.zeros(7*len(E))]))*8*len(E)         # |T_k| on a grid of I
        lt = lam[lam < N/2]; x = np.concatenate([lt, rng.uniform(-3*2**k, 3*2**k, 40)]); rec = np.array([np.sum(E*np.sinc(q - y)) for q in x])
        target = np.concatenate([np.where((rk[:len(lt)] >= 2**k) & (rk[:len(lt)] < 2**(k + 1)), 0, 0) + 0j, np.zeros(40)]); target[:len(lt)][J[:len(lt)]] = bb*2.0**-k
        xr = x[len(lt):]; lx, sx = c.S(xr); target[len(lt):] = sx*np.exp(lx)*((bb*2.0**-k/dS)[None]/(xr[:, None] - lj[None])).sum(1)
        Y = 4*(c.lam[-1] + 1)/len(c.lam)*2.0**(k + 1); tail = [np.sqrt(np.sum(np.abs(E[y >= R])**2))*R**2.5*4.0**-k for R in (Y, 2*Y, 4*Y) if R < N/2]
        print(f"{kind:7s} s={s:2d} k={k}: |J_k|={len(lj):4d}  2^(k/2)||T_k||_2 = {best*2.0**(-k/2):9.2f}  max|T_k| = {np.abs(t).max():9.2f}  interpolation and type: largest error {np.abs(rec - target).max()/2.0**-k:.1e} * 2^-k  decay constants "
              + " ".join(f"{q:.0f}" for q in tail), flush=True)
if __name__ == "__main__":
    for kind in ('half', 'plus', 'minus', 'random'): run(kind, 10, (3, 4, 5, 6, 7))
    run('short', 9, (4, 6, 8))
    # the exact chain of Corollary 2 with theta = 1/2, 0, 1/2, ... (the constructor reports 7025, 6604, 6390 for k = 6, 7, 8 with A0 = 16), and the same chain with all exponents near 3/4
    dy = dyadic; print("--- blocks theta_i + {2^i,...,2^(i+1)-2}, theta_i alternating (gaps 3/2, 5/2), A0 = 16")
    dyadic = lambda s, kind, rng: ([2**i - 1 for i in range(1, s + 1)], [2.5 - (i % 2) for i in range(1, s)])
    for s in (9, 11): run('alt', s, (4, 6, 7, 8) if s == 9 else (8, 9), 16.0)
