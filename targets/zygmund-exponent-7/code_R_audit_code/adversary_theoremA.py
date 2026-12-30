# Curated by Paata Ivanisvili
# Test of the statement beta* = 1 on examples: for a B_2 set Lambda (R = 1) and given mu we look for the worst set E,
# |E| = mu, i.e. sup_E log C(E,Lambda), by a monotone alternating method:
#   E -> f = eigenvector of the smallest eigenvalue of (hat chi_E(l - l'))  -> E' = {|f|^2 small}, |E'| = mu -> ...
# (int_{E'} |f|^2 <= int_E |f|^2, so the smallest eigenvalue decreases in every step).
# Theorem A: log C(E,Lambda) <= C (1/mu) polylog(1/mu), uniformly in the size of Lambda.  A power beta* > 1 would show up as
# growth of mu*log C when mu -> 0 (with #Lambda >> 1/mu); a failure of the theorem as growth in #Lambda at fixed mu.
import sys
import numpy as np
from scipy.linalg import eigh


def erdos_turan(p):
    return np.array([2*p*k + (k*k) % p for k in range(p)])


def singer_like(rng, size, top):
    """random greedy B_2 set in [0,top)"""
    S = []; D = set()
    for x in rng.permutation(top):
        d = [abs(int(x) - s) for s in S]
        if len(set(d)) == len(d) and not (set(d) & D):
            S.append(int(x)); D |= set(d)
            if len(S) == size: break
    return np.array(sorted(S))


def solve(lam, chi):
    Ng = len(chi)
    F = np.fft.fft(chi)/Ng                      # hat chi(k)
    A = F[(lam[:, None] - lam[None, :]) % Ng]   # int_E e_{l'} conj e_l  = hat chi(l - l')
    A = 0.5*(A + A.conj().T)
    ev, V = eigh(A, subset_by_index=[0, 0])
    c = V[:, 0]
    spec = np.zeros(Ng, complex); spec[lam % Ng] = c
    f = np.fft.ifft(spec)*Ng
    return ev[0], abs(f)**2


def arcs(chi):
    return int((np.diff(np.concatenate([chi[-1:], chi])) > 0).sum())


def search(lam, mu, Ng, rng, starts=8, iters=200):
    k = int(round(mu*Ng)); best = (-1, None, None)
    for st in range(starts):
        chi = np.zeros(Ng)
        if st == 0: chi[:k] = 1
        elif st == 1: chi[rng.permutation(Ng)[:k]] = 1
        elif st % 3 == 2:                         # arc with holes at several scales
            L = min(Ng, int(k*1.5)); chi[:L] = 1
            while chi.sum() > k:
                w = max(1, int(Ng*mu*np.exp(-rng.uniform(1, 7)))); a = rng.integers(0, L); chi[a:a + w] = 0
            z = np.flatnonzero(chi == 0); chi[z[:int(k - chi.sum())]] = 1
        elif st % 3 == 0:                         # several arcs
            q = rng.integers(2, 12); pos = rng.integers(0, Ng, q)
            for a in pos: chi[(a + np.arange(k//q)) % Ng] = 1
            z = np.flatnonzero(chi == 0); chi[z[:max(0, int(k - chi.sum()))]] = 1
        else:                                     # sublevel set of a random f
            spec = np.zeros(Ng, complex); spec[lam] = rng.normal(size=len(lam)) + 1j*rng.normal(size=len(lam))
            g = abs(np.fft.ifft(spec)); chi[np.argpartition(g, k)[:k]] = 1
        old = np.inf
        for it in range(iters):
            ev, a2 = solve(lam, chi)
            if ev < 1e-13 or ev > old*(1 - 1e-6): break
            old = ev
            chi = np.zeros(Ng); chi[np.argpartition(a2, k)[:k]] = 1
        val = -np.log(max(ev, 1e-14))
        if val > best[0]: best = (val, arcs(chi), st)
    return best


def small_mu():
    # smaller mu, more starting sets (called with the argument 'small')
    rng = np.random.default_rng(7)
    for mu in (0.08, 0.05, 0.035):
        out = []
        for p in (7, 11, 17, 23, 31, 43):
            lam = erdos_turan(p); Ng = 2**int(np.ceil(np.log2(16*lam.max())))
            v = search(lam, mu, Ng, rng, starts=14)
            out.append('p=%d: %.2f (%.2f, %d arcs)' % (p, v[0], v[0]*mu, v[1]))
        print('Erdos-Turan, mu=%.3f  log C (mu log C):  ' % mu + ' | '.join(out), flush=True)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'small':
        small_mu(); sys.exit()
    rng = np.random.default_rng(1)
    for mu in (0.6, 0.45, 0.3, 0.22, 0.16, 0.12):
        out = []
        for p in (5, 7, 11, 17, 23, 31, 43, 61):
            lam = erdos_turan(p); Ng = 2**int(np.ceil(np.log2(8*lam.max())))
            v = search(lam, mu, Ng, rng, starts=8 if p < 40 else 5)
            out.append('p=%d: %.2f (%.2f, %d arcs)' % (p, v[0], v[0]*mu, v[1]))
        print('Erdos-Turan, mu=%.2f  log C (mu log C):  ' % mu + ' | '.join(out), flush=True)
    for mu in (0.45, 0.22, 0.12):
        out = []
        for size, top in ((10, 200), (16, 600), (24, 1600), (36, 5000)):
            lam = singer_like(rng, size, top); Ng = 2**int(np.ceil(np.log2(8*lam.max())))
            v = search(lam, mu, Ng, rng)
            out.append('#=%d: %.2f (%.2f, %d arcs)' % (len(lam), v[0], v[0]*mu, v[1]))
        print('random B_2 set, mu=%.2f: ' % mu + ' | '.join(out), flush=True)
