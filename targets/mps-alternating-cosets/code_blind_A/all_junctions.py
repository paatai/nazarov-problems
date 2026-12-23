"""Curated by Paata Ivanisvili
The complete dual function T = sum_j F_j G_j of Section 2 of the report for the sets of Corollary 2 (first element moved to 1), blocks i=1..mb.
F_j as in Section 3 with all junctions (so there is no linear leakage), an additional zero at every junction outside of [N/2,4N] with beta>0 and at the near ones with beta>1/4,
and M auxiliary points -N/2, -3N/4, ... with M/4 >= sum of the exponents + 2.   Quadrature on a grid of G points.
Printed: max_j sqrt(N)||F_j||_2, max_j ||F_j||_inf =: C1, eta, sup|T|, eta sup|T|, the largest relative error  lam |int e_lam T - u_lam/lam|  for lam >= 2^j0."""
import numpy as np, sys
from lib import *
rng = np.random.default_rng(4)


def natural(psi, side=1):
    """hat psi(0)+2 sum_{k>=1} hat psi(k) e(kt) for real psi on the grid t_i=-1/2+i/G; side=-1: the conjugate function (frequencies -k), used as a control only"""
    a = np.fft.fft(psi); G = len(psi); a[1:G // 2] *= 2; a[G // 2:] = 0; h = np.fft.ifft(a); return h if side == 1 else h.conj()


def build(th, pat, j0=2, G=2 ** 19):
    mb = len(th); lam = np.concatenate([th[i] + np.arange(2 ** (i + 1), 2 ** (i + 2) - 1) for i in range(mb)]); lam = lam - lam[0] + 1
    st = np.cumsum([0] + [2 ** (i + 1) - 1 for i in range(mb)])[:-1]; al = lam[st[1:]]; be = np.array([(lam[s] - lam[s - 1]) % 1 for s in st[1:]]); be[be > 1 - 1e-9] = 0
    coset = lambda x: lam[st[np.searchsorted(lam[st], x + 1e-9, side='right') - 1]]
    u = {'rand': np.exp(2j * np.pi * rng.random(len(lam))), 'one': np.ones(len(lam)), 'alt': (-1.) ** np.arange(len(lam)), 'altj': np.exp(1j * np.pi * lam)}[pat]
    t = -.5 + np.arange(G) / G; F = []; n2 = []; J = range(j0, int(np.log2(lam[-1])) + 1)
    for j in J:
        N = 2 ** j; mu = lam[(lam >= N) & (lam < 2 * N)]; uu = u[(lam >= N) & (lam < 2 * N)]
        ex = [l for l, (q, b) in enumerate(zip(al, be)) if b > 1e-9 and (b > .25 or not N / 2 <= q <= 4 * N)]; sig = sum(1 - be[l] if l in ex else -be[l] for l in range(len(al)))
        M = int(np.ceil(4 * (max(sig, 0) + 2))); nus = [(1 - (a - 1) / 4 + np.round(-N * (1 + a) / 4) - 8 * a, .25) for a in range(M, 0, -1)]
        f = S([q for q, _ in nus] + list(al), [b for _, b in nus] + list(be), [M + l for l in ex]); K = min(256 * N, G // 4)
        tau = .1234567; x, E = interpolate(f, mu, uu / mu, tau, K); tt, Fj = synth(E, tau, K, G); F.append(Fj); n2.append(np.sqrt(N * (abs(E) ** 2).sum()))
    C1 = max(abs(v).max() for v in F); return lam, th, u, t, F, C1, max(n2), j0, st


def test(D, eta):
    lam, th, u, t, F, C1, n2, j0, st = D; T = np.zeros(len(t), complex); tail = np.zeros(len(t))
    for Fj in F[::-1]: T += Fj * np.exp(-eta * natural(tail)); tail += abs(Fj)
    err = 0.; G = len(t)
    for i, s in enumerate(st):
        r = lam[s:st[i + 1]] if i + 1 < len(st) else lam[s:]; c = r[0]; h = np.fft.ifft(T * np.exp(2j * np.pi * c * t)) ; k = np.round(r - c).astype(int)
        val = h[k] * (-1.) ** (k % 2); uu = u[s:s + len(r)]; e = abs(val - uu / r) * r; e = e[r >= 2 ** j0]; err = max(err, e.max() if len(e) else 0.)
    return abs(T).max(), err


def main():
  for mb in (5, 7, 9):
      for name, th in (('alternating 0,1/2', np.array([(i % 2) / 2 for i in range(mb)])), ('random', rng.random(mb))):
          for pat in ('rand', 'one', 'alt', 'altj'):
              D = build(th, pat); C1 = D[5]; out = []
              for e in (.5, .1, .02): sup, err = test(D, e / C1); out.append(f'eta C1={e:4.2f}: sup|T|/C1={sup/C1:6.3f} err={err:.3f}')
              print(f'blocks={mb} N={len(D[0]):5d} theta {name:18s} {pat:5s} L2={D[6]:9.2f} C1={C1:9.2f} | ' + ' | '.join(out), flush=True)


if __name__ == '__main__': main()
