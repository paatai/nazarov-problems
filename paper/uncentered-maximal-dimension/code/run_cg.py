import sys, json, time
import numpy as np
import fpl_diff_lp as F
import fpl_continuum_cg as C
L, g, h = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
iters = int(sys.argv[4]) if len(sys.argv) > 4 else 25
k = int(sys.argv[5]) if len(sys.argv) > 5 else 1
V = F.two_holes(L, g, h)
if k > 1:
    V = np.kron(V, np.ones((k, k), bool))
tag = f"L{L}_g{g}_h{h}_k{k}"
cg, w, hist = C.run(V, iters=iters, log=sys.stdout, tag=tag)
np.save(f"/tmp/consB_wcont_{tag}.npy", w)
import pickle
pickle.dump([c for c in cg.cols[cg.n_lat:]], open(f"/tmp/consB_contcols_{tag}.pkl", "wb"))
