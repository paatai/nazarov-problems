"""Degree statistics of maxima / loops / double edges in GEF samples (numerical evidence only)."""
import sys
import numpy as np
from collections import Counter
from fastms import Field, gef, morse_smale

def analyse(seed, K=170, B=6.0, inner=4.0):
    rng = np.random.default_rng(seed)
    F = Field(gef(K, rng))
    ms = morse_smale(F, B, B + 0.5)
    crit, sad = ms["crit"], ms["sad"]
    maxidx = np.nonzero(~sad)[0]
    deg = Counter()
    loops, pairs, conn, unf = [], {}, 0, 0
    for i, s in enumerate(ms["S"]):
        for e in ms["asc"][i]:
            if e[0] == "c":
                deg[e[1]] += 1
        e1, e2 = ms["desc"][i]
        inn = abs(s.real) < inner and abs(s.imag) < inner
        if not inn:
            continue
        if e1[0] == "z" and e2[0] == "z":
            if e1[1] == e2[1]:
                loops.append(s)
            else:
                pairs.setdefault(tuple(sorted((e1[1], e2[1]))), []).append(s)
        elif e1[0] == "c" or e2[0] == "c":
            conn += 1
        else:
            unf += 1
    doubles = {k: v for k, v in pairs.items() if len(v) > 1}
    degs = [deg[j] for j in maxidx if abs(crit[j].real) < inner and abs(crit[j].imag) < inner]
    nsad = sum(1 for s in ms["S"] if abs(s.real) < inner and abs(s.imag) < inner)
    return nsad, degs, loops, doubles, conn, unf

if __name__ == "__main__":
    s0, n = int(sys.argv[1]), int(sys.argv[2])
    D = Counter(); NS = 0; NL = 0; ND = 0; NC = 0; NU = 0
    for seed in range(s0, s0 + n):
        nsad, degs, loops, doubles, conn, unf = analyse(seed)
        NS += nsad; D.update(degs); NL += len(loops); ND += len(doubles); NC += conn; NU += unf
        if loops or doubles:
            print("FOUND seed", seed, "loops", loops, "doubles", doubles, flush=True)
    print("RESULT", s0, n, "saddles", NS, "loops", NL, "doubles", ND, "conn", NC, "unfinished", NU,
          "degs", sorted(D.items()), flush=True)
