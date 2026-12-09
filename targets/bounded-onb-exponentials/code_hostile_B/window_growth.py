"""Hostile audit B: claim N1 (fixed L, one extra point): growth ~ n^(1/6) of sup_I|g| in the window
D/n in [2/L, 2/(L^2-1)^(1/2)].  code_B/single_point_scan.txt has inf/nan for n = 1024 (underflow of J_{k+1});
here the evaluation of switched_bases.g_data (backward recurrence) is used, for n up to 4096.  Writes window_growth.txt."""
import os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from switched_bases import g_data

out = open(os.path.join(HERE, "window_growth.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n"); out.flush()
for L in (3.0, 1.24):
    lo, hi = 2/L, 2/np.sqrt(L*L - 1)
    say(f"L = {L}: window D/n in [{lo:.4f}, {hi:.4f}]")
    prev = None
    for n in (16, 64, 256, 1024, 4096):
        ng = 6001 if n <= 1024 else 16001
        rs = np.linspace(lo*0.97, hi*1.03, 61)
        vals = [g_data(n, r*n, L, ng)[0] for r in rs]
        i = int(np.argmax(vals))
        rr = np.linspace(rs[max(i - 1, 0)], rs[min(i + 1, len(rs) - 1)], 21)   # refine around the maximiser
        v2 = [g_data(n, r*n, L, ng)[0] for r in rr]
        j = int(np.argmax(v2)); m = v2[j]
        ratio = "" if prev is None else f"  ratio to previous n: {m/prev:.4f} (4^(1/6) = {4**(1/6):.4f})"
        say(f"  n={n:5d}: max sup_I|g| = {m:.4f} at D/n = {rr[j]:.4f};  max/n^(1/6) = {m/n**(1/6):.4f}{ratio}")
        prev = m
out.close()
