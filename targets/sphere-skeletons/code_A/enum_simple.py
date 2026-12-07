"""Enumerate connected simple plane maps on n vertices (n<=5), return canonical codes of their duals
(= predicted skeleton types under Conjecture C) and compare with observed types."""
import sys, json, itertools
import numpy as np
import networkx as nx
from networkx.generators.atlas import graph_atlas_g
from skel import canonical_code
from analyze import faces_of

def maps_of_graph(G):
    nodes = list(G.nodes()); edges = list(G.edges())
    nd = 2 * len(edges)
    alpha = np.arange(nd) ^ 1
    darts_at = {v: [] for v in nodes}
    for k, (u, v) in enumerate(edges):
        darts_at[u].append(2 * k); darts_at[v].append(2 * k + 1)
    choices = []
    for v in nodes:
        ds = darts_at[v]
        if len(ds) <= 2:
            choices.append([ds])
        else:
            first = ds[0]
            choices.append([[first] + list(p) for p in itertools.permutations(ds[1:])])
    out = set()
    for combo in itertools.product(*choices):
        sigma = np.zeros(nd, dtype=int)
        for ds in combo:
            for i, d in enumerate(ds):
                sigma[d] = ds[(i + 1) % len(ds)]
        face, nf = faces_of(nd, sigma, alpha)
        if len(nodes) - len(edges) + nf != 2:
            continue
        # dual map: vertices = faces; rotation at a face = phi = sigma o alpha
        phi = sigma[alpha]
        out.add(canonical_code(nd, phi, alpha))
    return out

n = int(sys.argv[1])
pred = set()
for G in graph_atlas_g():
    if G.number_of_nodes() != n or not nx.is_connected(G) or not nx.check_planarity(G)[0]:
        continue
    if G.number_of_edges() == 0:
        continue
    pred |= maps_of_graph(G)
print('n', n, 'predicted types (duals of simple connected plane maps):', len(pred))
obs = {}
for f in sys.argv[2:]:
    r = json.load(open(f))
    for k, T in r['types'].items():
        c = tuple(json.loads(k))
        obs[c] = obs.get(c, 0) + T['count']
print('observed types:', len(obs), ' observed not predicted:', sum(1 for c in obs if c not in pred))
print('predicted not observed:', len(pred - set(obs)))

def nverts(code):
    nd = len(code) // 2
    sigma = np.array(code[0::2]); seen = set(); nv = 0
    for d in range(nd):
        if d in seen: continue
        nv += 1; e = d
        while e not in seen:
            seen.add(e); e = sigma[e]
    return nv
from collections import Counter
print('predicted by M:', sorted(Counter(nverts(c) for c in pred).items()))
print('observed by M :', sorted(Counter(nverts(c) for c in obs).items()))
print('unobserved by M:', sorted(Counter(nverts(c) for c in pred - set(obs)).items()))
