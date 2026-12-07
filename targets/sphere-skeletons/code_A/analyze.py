"""Summarise run outputs: per type, the dual zero graph G (vertices = zeros/faces of K, one edge per saddle)
and whether G is simple (no loop saddle, no two saddles joining the same pair of zeros), i.e. whether
K is 3-edge-connected.  usage: python3 analyze.py out/u4.json [...]"""
import sys, json
import numpy as np


def map_from_code(code):
    code = list(code)
    nd = len(code) // 2
    return nd, np.array(code[0::2], dtype=int), np.array(code[1::2], dtype=int)


def faces_of(nd, sigma, alpha):
    face = -np.ones(nd, dtype=int)
    nf = 0
    for d0 in range(nd):
        if face[d0] >= 0:
            continue
        d = d0
        while face[d] < 0:
            face[d] = nf
            d = sigma[alpha[d]]
        nf += 1
    return face, nf


def dual_info(code):
    nd, sigma, alpha = map_from_code(code)
    if nd == 0:
        return dict(G_simple=True, G_loops=0, G_multi=0, nG=1)
    face, nf = faces_of(nd, sigma, alpha)
    pairs = []
    for d in range(nd):
        if d < alpha[d]:
            pairs.append(tuple(sorted((face[d], face[alpha[d]]))))
    loops = sum(1 for a, b in pairs if a == b)
    multi = len(pairs) - len(set(pairs))
    return dict(G_simple=(loops == 0 and multi == 0), G_loops=loops, G_multi=multi, nG=nf,
                G_edges=sorted(pairs))


if __name__ == '__main__':
    for f in sys.argv[1:]:
        r = json.load(open(f))
        tot = sum(T['count'] for T in r['types'].values())
        nonsimple = 0
        print(f"== {f}: N={r['N']} mode={r['mode']} n={r['n']} fails={r['fails']} types={len(r['types'])} "
              f"M-hist={r['Mhist']} loop-saddle samples={r['n_loop_saddle']} deg2 samples={r['n_deg2']} "
              f"ambiguous={r['n_ambiguous']}")
        for k, T in r['types'].items():
            di = dual_info(json.loads(k))
            if not di['G_simple']:
                nonsimple += T['count']
            if len(sys.argv) <= 3 or not di['G_simple']:
                print(f"  {T['count']:6d} M={T['M']} deg={T['deg']} faces={T['face_deg']} loops={T['loops']} "
                      f"Gsimple={di['G_simple']} Gloops={di['G_loops']} Gmulti={di['G_multi']} "
                      f"minmargin={T['min_margin']:.4f}")
        print(f"  samples with non-simple G: {nonsimple} / {tot}")
