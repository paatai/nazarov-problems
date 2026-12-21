"""Prop C(c) on S^3 (evidence only): N_self for f_* = Q_1 Q_4 |x|^(n-4), its random
perturbations, and pure Kostlan polynomials of even degree.

Grid: Hopf coordinates x = (cos e cos a, cos e sin a, sin e cos b, sin e sin b), with
e in (0, pi/2) offset half a step, a, b periodic. The antipodal map is the exact index
shift (a, b) -> (a + pi, b + pi). Clusters: (6,26) digital topology. On S^3 every nodal
component separates, so components <-> adjacent pairs of nodal domains, N = #domains - 1,
and (n even) a component is self-antipodal iff both adjacent domains are.
Usage: python3 clifford_s3.py OUTFILE
"""
import itertools
import json
import sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import gammaln
from scipy.stats import special_ortho_group

NE, NA = 28, 72
e = (np.arange(NE) + 0.5) * (np.pi / 2) / NE
a = (np.arange(NA) + 0.5) * 2 * np.pi / NA
E, A, B = np.meshgrid(e, a, a, indexing='ij')
P = np.stack([np.cos(E) * np.cos(A), np.cos(E) * np.sin(A), np.sin(E) * np.cos(B), np.sin(E) * np.sin(B)], -1)
P = P.reshape(-1, 4)
shape = (NE, NA, NA)
idx = np.arange(P.shape[0]).reshape(shape)
anti = np.roll(np.roll(idx, -NA // 2, axis=1), -NA // 2, axis=2).ravel()


def neighbour_pairs(offsets):
    out = []
    for de, da, db in offsets:
        src = idx
        dst = np.roll(np.roll(idx, -da, axis=1), -db, axis=2)
        if de == 1:
            src, dst = src[:-1], np.roll(np.roll(idx, -da, axis=1), -db, axis=2)[1:]
        elif de == -1:
            src, dst = src[1:], np.roll(np.roll(idx, -da, axis=1), -db, axis=2)[:-1]
        out.append((src.ravel(), dst.ravel()))
    return out


FACE = neighbour_pairs([(1, 0, 0), (0, 1, 0), (0, 0, 1)])
ALL = neighbour_pairs([o for o in itertools.product((-1, 0, 1), repeat=3) if o > (0, 0, 0)])


def analyse(vals):
    s = vals > 0
    rows, cols = [], []
    for src, dst in FACE:
        m = s[src] & s[dst]
        rows.append(src[m]); cols.append(dst[m])
    for src, dst in ALL:
        m = ~s[src] & ~s[dst]
        rows.append(src[m]); cols.append(dst[m])
    r, c = np.concatenate(rows), np.concatenate(cols)
    g = coo_matrix((np.ones(r.size, dtype=np.int8), (r, c)), shape=(vals.size, vals.size))
    nd, lab = connected_components(g, directed=False)
    pairs = set()
    for src, dst in FACE:
        m = s[src] != s[dst]
        la, lb = lab[src[m]], lab[dst[m]]
        pairs.update(zip(np.minimum(la, lb).tolist(), np.maximum(la, lb).tolist()))
    amap = np.full(nd, -1)
    amap[lab] = lab[anti]
    consistent = bool(np.all(amap[lab] == lab[anti]))
    nself = sum(1 for (p, q) in pairs if amap[p] == p and amap[q] == q)
    return {'domains': nd, 'N': len(pairs), 'tree': len(pairs) == nd - 1, 'N_self': nself, 'anti_consistent': consistent}


def monomials(n):
    return [al for al in itertools.product(range(n + 1), repeat=4) if sum(al) == n]


def kostlan_basis(n, X):
    al = np.array(monomials(n))
    logc = 0.5 * (gammaln(n + 1) - gammaln(al + 1).sum(1))
    pw = [X ** k for k in range(n + 1)]
    out = np.empty((X.shape[0], len(al)))
    for j, m in enumerate(al):
        out[:, j] = pw[m[0]][:, 0] * pw[m[1]][:, 1] * pw[m[2]][:, 2] * pw[m[3]][:, 3] * np.exp(logc[j])
    return out


def fstar(n, X):
    Q = lambda c: X[:, 0] ** 2 + X[:, 1] ** 2 - c * (X[:, 2] ** 2 + X[:, 3] ** 2)
    return Q(1.0) * Q(4.0) * (X ** 2).sum(1) ** ((n - 4) // 2)


def perturbation_run(rng, n, eps, trials, base):
    stats = []
    for trial in range(trials):
        R = special_ortho_group.rvs(4, random_state=rng)
        X = P @ R.T
        f0 = base(n, X)
        f0 = f0 / np.abs(f0).max()
        v = f0 + eps * (kostlan_basis(n, X) @ rng.standard_normal(len(monomials(n)))) if eps > 0 else f0
        stats.append(analyse(v))
    return {'n': n, 'eps': eps, 'trials': len(stats),
            'N_self_values': sorted({s['N_self'] for s in stats}),
            'frac_N_self_ge_2': float(np.mean([s['N_self'] >= 2 for s in stats])),
            'N_values': sorted({s['N'] for s in stats}),
            'all_tree': all(s['tree'] for s in stats),
            'all_anti_consistent': all(s['anti_consistent'] for s in stats)}


def main(outfile):
    rng = np.random.default_rng(31)
    out = {'grid': [NE, NA, NA]}
    res = []
    for n in (4, 6):
        for eps in (0.0, 0.02, 0.05, 0.1, 0.2, 0.4):
            res.append(perturbation_run(rng, n, eps, 20 if eps > 0 else 3, fstar))
            print(json.dumps(res[-1]), flush=True)
    out['fstar_perturbations'] = res

    pure = []
    for n, trials in ((4, 3000), (6, 1500), (8, 600)):
        al = monomials(n)
        Bm = kostlan_basis(n, P)
        hist = {}
        trees = 0
        for _ in range(trials):
            st = analyse(Bm @ rng.standard_normal(len(al)))
            hist[st['N_self']] = hist.get(st['N_self'], 0) + 1
            trees += st['tree']
        pure.append({'n': n, 'trials': trials, 'N_self_histogram': {str(k): v for k, v in sorted(hist.items())},
                     'frac_tree': trees / trials})
        print(json.dumps(pure[-1]), flush=True)
    out['pure_kostlan'] = pure
    with open(outfile, 'w') as fh:
        json.dump(out, fh, indent=1)


if __name__ == '__main__':
    main(sys.argv[1])
