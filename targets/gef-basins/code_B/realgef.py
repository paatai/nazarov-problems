"""Real-coefficient GEF: search for loops / multi-edges (exploration only; NOT a proof).

f(z) = sum xi_k z^k / sqrt(k!) with xi_k real N(0,1).  U is symmetric under z -> conj(z).
"""
import sys
import numpy as np
from collections import Counter
from scipy.special import gammaln
from fastms import Field, morse_smale2


def real_gef(K, rng):
    k = np.arange(K + 1)
    return rng.standard_normal(K + 1) * np.exp(-0.5 * gammaln(k + 1))


def analyse(seed, K=150, B=5.0, inner=3.5):
    rng = np.random.default_rng(seed)
    F = Field(real_gef(K, rng).astype(complex))
    ms = morse_smale2(F, B, B + 0.7, ds=0.01, rz=0.02, rc=0.01)
    crit, sad, zer = ms["crit"], ms["sad"], ms["zeros"]
    deg = Counter()
    for i, s in enumerate(ms["S"]):
        for e in ms["asc"][i]:
            if e[0] == "c":
                deg[e[1]] += 1
    loops, pairs = [], {}
    for i, s in enumerate(ms["S"]):
        if not (abs(s.real) < inner and abs(s.imag) < inner):
            continue
        e1, e2 = ms["desc"][i]
        if e1[0] == "z" and e2[0] == "z":
            if e1[1] == e2[1]:
                loops.append((s, zer[e1[1]]))
            else:
                pairs.setdefault(tuple(sorted((e1[1], e2[1]))), []).append(s)
    multi = {(zer[k[0]], zer[k[1]]): v for k, v in pairs.items() if len(v) > 1}
    maxidx = [j for j in np.nonzero(~sad)[0] if abs(crit[j].real) < inner and abs(crit[j].imag) < inner]
    degs = [deg[j] for j in maxidx]
    return F, ms, loops, multi, degs


if __name__ == "__main__":
    s0, n = int(sys.argv[1]), int(sys.argv[2])
    D = Counter(); NL = 0; NM = 0
    for seed in range(s0, s0 + n):
        F, ms, loops, multi, degs = analyse(seed)
        D.update(degs); NL += len(loops); NM += len(multi)
        for s, a in loops:
            print("LOOP seed %d saddle %s zero %s" % (seed, np.round(s, 5), np.round(a, 5)), flush=True)
        for (a, b), v in multi.items():
            print("MULTI seed %d zeros %s %s saddles %s" % (seed, np.round(a, 5), np.round(b, 5), np.round(v, 5)), flush=True)
    print("RESULT", s0, n, "loops", NL, "multi", NM, "degs", sorted(D.items()), flush=True)
