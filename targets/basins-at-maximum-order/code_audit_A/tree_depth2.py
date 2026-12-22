# Curated by Paata Ivanisvili
"""Two levels of branching: where do the crest points that miss p lie, and does a larger spacing cure it?"""
import sys
import numpy as np
from tree_flow import build, analyse, flow

h, n = 2.0, 1.5
CASES = {
    "C: root 12, 2 children (8) at +-8, 4 grandchildren (4) at +-4": ([(12, .06, [-8, 8]), (8, .06, [-4, 4]), (4, .06, [])], 15, 12),
    "C3: root 12, 2 children (14) at +-9, 4 grandchildren (5) at +-10": ([(12, .06, [-9, 9]), (14, .06, [-10, 10]), (5, .06, [])], 17, 17),
    "C2: root 15, 2 children (11) at +-10, 4 grandchildren (5) at +-7": ([(15, .06, [-10, 10]), (11, .06, [-7, 7]), (5, .06, [])], 18, 15),
}
for name, (lev, Rx, Ry) in list(CASES.items()):
    if len(sys.argv) > 1 and not name.startswith(sys.argv[1] + ":"):
        continue
    print(name)
    dec = 0.0 if 'plain' in sys.argv else 0.45
    tr, a, nrm = build(lev, n, h, corr=True, decay=dec)
    print('  correction P: decay %.2f, norm %.3f, adverse gradients %.4f %.4f' % (dec, nrm, *a))
    for lam in (1e-5, 1e-4, 1e-3):
        R = analyse(tr, lam, 7, Rx, Ry, name="with P")
        tot = bad = 0
        for (c0, u, ell, amp) in tr.bars:
            t = np.arange(-ell + 1.5, ell - 1.5 + 1e-9, 0.25)
            z = np.concatenate([c0 + u * (t + 1j * o) for o in (-.15, 0, .15)])
            e = flow(R["F"], z, +1)
            f = np.abs(e - R["p"]) > 0.25
            tot += len(z)
            bad += f.sum()
            if f.any():
                tt = np.concatenate([t, t, t])[f]
                g = [complex(np.round(q, 2)) for q in np.unique(np.round(e[f], 1))][:4]
                print("      bar centre %s dir %s level %.2f: %d of %d points miss p, s in [%.2f, %.2f], end points %s" % (
                    np.round(c0, 2), np.round(u, 2), np.log(amp), f.sum(), len(z), tt.min(), tt.max(), g))
        print("      share of crest points that ascend to p: %.3f" % (1 - bad / tot), flush=True)
