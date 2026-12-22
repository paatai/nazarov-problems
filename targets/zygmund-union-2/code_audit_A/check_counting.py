# Audit A, Lemma 4.1 (counting step) and its general form, tested on random and on structured spectra.
# T = compression of the multiplication by chi_E to L^2_Lambda; for finite unions of arcs the entries are exact up to rounding.
#  (A) min spec T >= 1 - sum_j (1 - min spec T_jj)                      (general form, every E)
#  (B) #{eigenvalues of T below J m - J + 1 - J eta} <= J R m(1-m)/eta^2   (Lemma 4.1, by min-max)
#  (C) the same for sets E that are adapted to the bottom eigenvector (alternating minimisation)
import numpy as np
from collections import Counter
rng = np.random.default_rng(20261222)

def mult(S):
    c = Counter(a-b for a in S for b in S if a != b)
    return max(c.values()) if c else 0

def random_set(size, M, R, avoid=()):
    S, cnt, avoid = [], Counter(), set(avoid)
    for x in rng.permutation(np.arange(-M, M+1)):
        x = int(x)
        if x in avoid: continue
        d = Counter()
        for y in S: d[x-y] += 1; d[y-x] += 1
        if all(cnt[r]+d[r] <= R for r in d):
            S.append(x); cnt.update(d)
        if len(S) == size: break
    return S

def coeff(E, r):                       # E = list of (a,b), chi_E^(r)
    r = np.asarray(r, float); out = np.zeros(r.shape, complex)
    z = (r == 0)
    for a, b in E:
        out[z] += b-a
        rr = r[~z]
        out[~z] += (np.exp(-2j*np.pi*rr*a)-np.exp(-2j*np.pi*rr*b))/(2j*np.pi*rr)
    return out

def comp(E, S):
    S = np.array(S); return coeff(E, S[:, None]-S[None, :])     # <chi_E e_mu, e_lam> = chi_E^(lam-mu)

def cells_to_arcs(mask):
    G = len(mask); idx = np.flatnonzero(mask); arcs = []
    if len(idx) == 0: return arcs
    s = p = idx[0]
    for i in idx[1:]:
        if i != p+1: arcs.append((s/G, (p+1)/G)); s = i
        p = i
    arcs.append((s/G, (p+1)/G)); return arcs

def random_E(m):
    k = int(rng.integers(1, 12)); G = 4096; w = rng.random(k)
    n = np.maximum(1, (w/w.sum()*m*G).astype(int)); g = rng.random(k); g = np.maximum(0, (g/g.sum()*(G-n.sum())).astype(int))
    mask = np.zeros(G, bool); p = 0
    for a, b in zip(n, g): mask[p:p+a] = True; p += a+b
    return cells_to_arcs(np.roll(mask, int(rng.integers(G))))

def adapted_E(S, m, steps=6, G=2048):
    E = random_E(m); x = (np.arange(G)+.5)/G; F = np.exp(2j*np.pi*np.outer(x, S)); best = (9, None)
    for _ in range(steps):
        w, v = np.linalg.eigh(comp(E, S))
        if w[0] < best[0]: best = (w[0], E)
        o = np.argsort(np.abs(F@v[:, 0]))[:int(round(m*G))]     # the m*G cells on which |f| is smallest; mask = np.zeros(G, bool); mask[o] = True; E = cells_to_arcs(mask)
    return best[1]

def check(pieces, E, R):
    J = len(pieces); S = sum(pieces, []); m = sum(b-a for a, b in E)
    T = comp(E, S); w = np.linalg.eigvalsh(T); lo = [np.linalg.eigvalsh(comp(E, P))[0] for P in pieces]
    marginA = w[0]-(1-sum(1-x for x in lo)); worst = 0.0
    for eta in np.linspace(.01, 1/J, 40):
        c = J*m-J+1-J*eta; cnt = int((w < c-1e-11).sum()); bound = J*R*m*(1-m)/eta**2
        assert cnt <= bound+1e-9, (J, R, m, eta, cnt, bound)
        worst = max(worst, cnt/bound)
    assert marginA > -1e-10
    return marginA, worst, w[0], m

tot = 0; mA = 9; wB = 0; low = {}
for J in (2, 3, 4):
    for R in (1, 2, 3):
        for kind in ('random', 'translates', 'adapted'):
            for rep in range(8):
                if kind == 'translates':
                    G0 = random_set(30, 900, R); sh = [0]+sorted(int(s) for s in rng.choice(np.arange(1, 40), J-1, replace=False))
                    seen, P = set(), []
                    for s in sh:
                        q = [g+s for g in G0 if g+s not in seen]; seen |= set(q); P.append(q)
                else:
                    P = []
                    for _ in range(J): P.append(random_set(30, 900, R, sum(P, [])))
                assert all(mult(q) <= R for q in P)
                m = float(rng.uniform(1-1/J+.02, .98))
                E = adapted_E(sum(P, []), m) if kind == 'adapted' else random_E(m)
                a, b, w0, mm = check(P, E, R); tot += 1; mA = min(mA, a); wB = max(wB, b)
                key = (J, kind); low[key] = min(low.get(key, 9), w0)
print('configurations:', tot, ' smallest margin in (A): %.4f' % mA, ' largest ratio count/bound in (B): %.4f' % wB)
for k in sorted(low): print('  J=%d %-10s smallest eigenvalue seen: %.3e' % (k[0], k[1], low[k]))
print('all checks passed')
