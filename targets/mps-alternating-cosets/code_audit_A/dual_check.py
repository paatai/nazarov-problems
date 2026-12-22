# Curated by Paata Ivanisvili
"""Section 5 of constructor_A.md: the complete dual function F = sum_k T_k G_k for data b = u_j/j with random unimodular u.  Evidence only.
Printed: B = max(sup|T_k|, 2^(k/2)||T_k||_2), sup|F| (claim <= 2B/eps), and C1 = max over lambda of 2^m |F^(lambda) - sum_k T_k^(lambda)| / eps, lambda in J_m (claim: bounded in the number of the blocks)."""
import numpy as np
from genfun import *
rng = np.random.default_rng(6)
def test(kind, s, eps0, A0=32.0):
    L, G = dyadic(s, kind, rng); c = Chain(L, G, A0); lam, rk = c.lam, c.rank; N = len(lam); b = np.exp(2j*np.pi*rng.random(N))/rk; K = int(np.log2(N)); n = 2**15; t = (np.arange(n) - n//2)/n; T = []
    for k in range(K + 1):
        c.setk(k); J = (rk >= 2**k) & (rk < 2**(k + 1)); h = 1e-5; ls, ss = c.S(lam[J] + h); beta = b[J]/(ss*np.exp(ls)/h); W = 60*2**(k + 1); th = .37; y = np.arange(-W, W) + th; l, sg = c.S(y); E = sg*np.exp(l)*(beta[None]/(y[:, None] - lam[J][None])).sum(1)
        a = np.zeros(n, complex); np.add.at(a, (-np.arange(-W, W)) % n, E); T.append(np.fft.ifft(a)*n)                                   # sum_n E(n+th) e(-n t) on t = i/n
        i = (np.arange(n) - n//2) % n; T[-1] = T[-1][i]*np.exp(-2j*np.pi*th*t)
    B = max(max(np.abs(q).max(), 2**(k/2)*np.sqrt(np.mean(np.abs(q)**2))) for k, q in enumerate(T)); eps = min(1, eps0)
    v = [np.abs(q)/B for q in T]; F = np.zeros(n, complex); tail = np.zeros(n, complex)
    for k in range(K, -1, -1):
        F += T[k]*np.exp(-eps*tail); f = np.fft.fft(v[k])/n; f[1:n//2] *= 2; f[n//2:] = 0; tail = tail + np.fft.ifft(f)*n              # h_k: only frequencies >= 0
    U = sum(T); m = np.floor(np.log2(rk)); Th = np.array([np.mean(U*np.exp(2j*np.pi*q*t)) for q in lam]); Fh = np.array([np.mean(F*np.exp(2j*np.pi*q*t)) for q in lam])
    C1 = np.max(2.0**m*np.abs(Fh - Th))/eps                                         # the error of the damping factors alone (the discretization error of T_k, printed last, is proportional to B)
    return B, np.abs(F).max(), 2*B/eps, C1, np.max(rk*np.abs(Th - b))
for kind in ('minus', 'random', 'half'):
    for s in (4, 5, 6, 7, 8):
        B, sF, bd, C1, e0 = test(kind, s, .02); print(f"{kind:7s} blocks={s}: B = {B:9.2f}  sup|F| = {sF:9.2f} (bound {bd:.0f})  C1 = {C1:9.3f}   discretization: rank*|sum T_k^ - b| <= {e0:.1e}", flush=True)
