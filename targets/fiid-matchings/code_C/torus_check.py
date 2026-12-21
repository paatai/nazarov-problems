"""Finite-torus sanity check of the odd-coset contraction (constructor_C.md, Theorem C4).

For a generating set U of p31m containing a rotation r of order 3 and otherwise only glides,
take the finite quotient Gamma_n = Gamma / nZ^2 and check:
  * the site graph (cosets x<r>, joined by the glide edges) is bipartite via det and regular;
  * a perfect matching of the site graph, completed inside each triangle x<r>, is a perfect
    matching of Cay(Gamma_n, U).
This checks only the finite combinatorics of the reduction, not the measurable step.

Run: python3 -B torus_check.py
"""

import networkx as nx

import wallpaper as W

D = W.D


def reduce(g, n):
    M, v = g
    return (M, (v[0] % (n * D), v[1] % (n * D)))


def check(name, U, n):
    assert W.generates(name, U), "U does not generate"
    S = sorted(set(U) | {W.inv(u) for u in U})
    rots = [s for s in S if W.kind(s) == 'rot3']
    assert len(rots) == 2 and W.mul(rots[0], rots[0]) == rots[1]
    r = rots[0]
    others = [s for s in S if s not in rots]
    assert all(W.kind(s) == 'glide' for s in others)
    elems = sorted({reduce(x, n) for x in W.quotient_elements(name, n)})
    assert len(elems) == len(W.GROUPS[name]) * n * n
    index = {x: i for i, x in enumerate(elems)}
    cay = nx.Graph()
    cay.add_nodes_from(range(len(elems)))
    for x in elems:
        for s in S:
            cay.add_edge(index[x], index[reduce(W.mul(x, s), n)])
    site = {}
    for x in elems:
        coset = frozenset(index[reduce(W.mul(x, a), n)] for a in (W.IDENT, r, W.mul(r, r)))
        site[index[x]] = coset
    sites = sorted(set(site.values()), key=min)
    assert all(len(c) == 3 for c in sites)
    lam = nx.MultiGraph()
    lam.add_nodes_from(sites)
    for x in elems:
        for s in others:
            y = reduce(W.mul(x, s), n)
            if index[x] < index[y]:
                lam.add_edge(site[index[x]], site[index[y]], corners=(index[x], index[y]))
    side = {c: W.det(elems[min(c)][0]) for c in sites}
    assert all(W.det(elems[i][0]) == side[c] for c in sites for i in c)
    bip = all(side[a] != side[b] for a, b in lam.edges())
    degs = {lam.degree(c) for c in sites}
    simple = nx.Graph(lam)
    sdegs = {simple.degree(c) for c in sites}
    top = [c for c in sites if side[c] == 1]
    match = nx.bipartite.hopcroft_karp_matching(simple, top_nodes=top)
    pm_sites = len(match) == len(sites)
    chosen = set()
    for a in top:
        b = match[a]
        data = lam.get_edge_data(a, b)
        u, v = next(iter(data.values()))['corners']
        chosen.add((min(u, v), max(u, v)))
    covered = {}
    for (u, v) in chosen:
        covered[u] = v
        covered[v] = u
    for c in sites:
        rest = [i for i in c if i not in covered]
        assert len(rest) == 2
        u, v = rest
        assert cay.has_edge(u, v)
        chosen.add((min(u, v), max(u, v)))
    is_pm = (len(chosen) * 2 == len(elems)
             and len({i for e in chosen for i in e}) == len(elems)
             and all(cay.has_edge(u, v) for u, v in chosen))
    cay_bip = nx.is_bipartite(cay)
    print(f"{name} n={n:2d} |Gamma_n|={len(elems):4d} sites={len(sites):4d} site-bipartite={bip} "
          f"site-degree(multi)={sorted(degs)} site-degree(simple)={sorted(sdegs)} "
          f"site-PM={pm_sites} lifted-PM={is_pm} Cayley-bipartite={cay_bip}")
    return bip and pm_sites and is_pm


if __name__ == '__main__':
    examples = [
        [(((-1, 1), (-1, 0)), (-2, 2)), (((-1, 0), (-1, 1)), (-2, -2))],
        [(((-1, 1), (-1, 0)), (-4, 2)), (((-1, 0), (-1, 1)), (-4, -4)),
         (((-1, 0), (-1, 1)), (-4, 4))],
    ]
    ok = True
    for U in examples:
        for n in (2, 3, 4, 6):
            ok &= check('p31m', U, n)
    print('ALL OK' if ok else 'FAILURE')
