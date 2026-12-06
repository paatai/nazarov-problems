"""Find maxima whose ascending-separatrix count is <= 2 (fast tracer), then re-check with the
stiff-safe tracer (exploration only)."""
import sys
import numpy as np
from collections import Counter
from fastms import Field, gef, morse_smale, morse_smale2


def degrees(ms, inner):
    crit, sad = ms["crit"], ms["sad"]
    deg = Counter()
    for i in range(len(ms["S"])):
        for e in ms["asc"][i]:
            if e[0] == "c":
                deg[e[1]] += 1
    out = {}
    for j in np.nonzero(~sad)[0]:
        if abs(crit[j].real) < inner and abs(crit[j].imag) < inner:
            out[j] = deg[j]
    return out


if __name__ == "__main__":
    s0, n = int(sys.argv[1]), int(sys.argv[2])
    for seed in range(s0, s0 + n):
        rng = np.random.default_rng(seed)
        F = Field(gef(170, rng))
        ms = morse_smale(F, 6.0, 6.5)
        d = degrees(ms, 4.0)
        low = [j for j, k in d.items() if k <= 2]
        if not low:
            continue
        ms2 = morse_smale2(F, 6.0, 6.5, ds=0.01, rz=0.02, rc=0.01)
        d2 = degrees(ms2, 4.0)
        for j in low:
            m = ms["crit"][j]
            j2 = int(np.argmin(np.abs(ms2["crit"] - m)))
            print("seed %d max %s fastdeg %d robustdeg %d" % (seed, np.round(m, 4), d[j], d2.get(j2, -1)), flush=True)
    print("DONE", s0, n, flush=True)
