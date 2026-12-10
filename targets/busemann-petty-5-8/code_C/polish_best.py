"""[numerical] Long undeflated Levenberg-Marquardt polish of the best random-start results of search_conv.py (convex class).
Question: do the near-ball local minima (defect ~1e-3..1e-4) converge to the ball (|c| -> 0) or stall at positive defect?
Run: nice -n 10 python3 polish_best.py N seed nbest   (writes polish_best_N{N}_s{seed}.txt)
"""
import sys, json
import numpy as np
from scipy.optimize import least_squares

N, seed, nb = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
sys.argv = ["search_conv.py", "import-only", str(N)]
import search_conv as sc                      # mode 'import-only': definitions only
diag, line, bp = sc.diag, sc.line, sc.bp
d = json.load(open(f"search_conv_rand_N{N}_s{seed}.json"))
d = sorted(d, key=lambda e: e["polished"]["eps"])[:nb]
out = []
for e in d:
    c = np.array(e["c_pol"])
    out.append(f"trial {e['trial']}: start " + line(diag(c)))
    print(out[-1], flush=True)
    for rnd in range(5):
        s = least_squares(bp.residual, c, jac=bp.jac, method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=300)
        c = s.x
        out.append(f"   round {rnd}: nfev={s.nfev} " + line(diag(c)))
        print(out[-1], flush=True)
open(f"polish_best_N{N}_s{seed}.txt", "w").write("\n".join(out) + "\n")
