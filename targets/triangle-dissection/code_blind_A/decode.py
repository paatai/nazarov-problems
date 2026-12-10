#!/usr/bin/env python3
"""Decode a CaDiCaL model of Phi(s,n) (enc.py) into a dissection JSON for check.py.

usage: decode.py CNF OUT.json   (reads CNF.meta.json and CNF.model)
"""
import sys, json


def main(cnf, out):
    meta = json.load(open(cnf + ".meta.json"))
    true = set(json.load(open(cnf + ".model")))
    G = [((tuple(M[0]), tuple(M[1])), tuple(t)) for M, t in meta["G"]]
    Q = [v for v, var in enumerate(meta["X"]) if var in true]
    Z = [G[i] for i, var in enumerate(meta["Z"]) if var in true]
    e = (((1, 0), (0, 1)), (0, 0))
    Z.sort(key=lambda g: g != e)  # identity first, so piece 0 is Q itself
    assert Z[0] == e
    verts = meta["verts"]  # lattice coords * 6

    def act6(g, p):
        M, t = g
        return [M[0][0] * p[0] + M[0][1] * p[1] + 6 * t[0], M[1][0] * p[0] + M[1][1] * p[1] + 6 * t[1]]

    pieces = [[[act6(g, p) for p in verts[v]] for v in Q] for g in Z]
    isos = [[[list(g[0][0]), list(g[0][1])], [g[1][0], g[1][1]]] for g in Z]
    json.dump(dict(s=meta["s"], kind=meta["kind"], n=len(Z), pieces=pieces, isos=isos), open(out, "w"))
    print("decoded: %d pieces of %d units" % (len(Z), len(Q)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
