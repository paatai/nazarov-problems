"""Random polynomials g = prod (z - a_j), n zeros uniform in D(0,R0).  For every saddle, trace both descending
separatrices; a loop saddle = both terminate at the same zero (escapes to infinity are discarded).  Evidence only."""
import numpy as np, sys
from poly_model import PModel


def check(zs, verbose=False):
    m = PModel(zs, [0.0])
    cps = m.critical_points(0.0, R=max(3.0, 1.6 * np.max(np.abs(zs)) + 1.5), h=0.06)
    loops = []
    for (s, typ, w) in cps:
        if typ != 'saddle':
            continue
        d, a = m.directions(s)
        ends = []
        for v in (d, -d):
            hit, zend, path = m.trace(s + 1e-5 * v, sign=-1, targets=list(m.zeros), smax=30, Rmax=12)
            ends.append(hit)
        if ends[0] is not None and ends[1] is not None and abs(ends[0] - ends[1]) < 1e-9:
            loops.append((s, ends[0], w))
    return loops, cps


if __name__ == "__main__":
    seed = int(sys.argv[1]); ntr = int(sys.argv[2])
    rng = np.random.default_rng(seed)
    nl = 0
    for it in range(ntr):
        n = rng.integers(2, 7)
        R0 = rng.uniform(0.8, 2.5)
        r = R0 * np.sqrt(rng.uniform(size=n)); th = rng.uniform(0, 2 * np.pi, size=n)
        zs = r * np.exp(1j * th)
        try:
            loops, cps = check(zs)
        except Exception as e:
            continue
        for L in loops:
            nl += 1
            print("LOOP it=%d n=%d zeros=%s saddle=%s zero=%s" % (it, n, np.array2string(zs, precision=5, separator=','), L[0], L[1]), flush=True)
    print("done", ntr, "loops", nl)
