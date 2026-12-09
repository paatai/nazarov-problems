"""Paper audit 2 of version 2: sup_I |g| for the basis of Theorem D above the switch (L = 3, D > 1.17(n+1)),
on a fine grid of D, to compare with Remark 6.10(a) ("in the second case sup_I|g| <= 1.21").  Writes scan_g_above_output.txt."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
from scipy.special import jv
HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "scan_g_above_output.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n")
t = np.linspace(-1 / 3, 1 / 3, 6001); ph = np.arccos(t); sp = np.sin(ph)
def supg(n, D):
    Lam = 1.5 * D; k = np.arange(n)
    gam = (2 / Lam) * (1j) ** (k % 4) * (k + 1) * jv(k + 1, Lam)
    S = gam @ (np.sin(np.outer(k + 1, ph)) / sp)
    return np.abs(np.exp(1j * Lam * t) - S).max() / np.sqrt(1 - np.sum(np.abs(gam) ** 2))
say("L = 3, D/(1.17(n+1)) on 4000 points of (1, 8] and 2000 points of (8, 40]; t-grid of 6001 points of [-1/3, 1/3]")
for n in (2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 24, 32):
    qs = np.concatenate([np.linspace(1.0, 8.0, 4001)[1:], np.linspace(8.0, 40.0, 2001)[1:]])
    vals = np.array([supg(n, 1.17 * (n + 1) * q) for q in qs])
    i = int(vals.argmax()); j = int(vals[:4000].argmax())
    say(f"  n = {n:3d}: max sup_I|g| = {vals[i]:.4f} at D/(n+1) = {1.17 * qs[i]:.4f};  restricted to D/(1.17(n+1)) <= 8: {vals[j]:.4f} at D/(n+1) = {1.17 * qs[j]:.4f}")
out.close()
