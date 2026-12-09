"""Paper audit 2 of version 2: min of ||R||^2 = 1 - sum_{k<n} |gamma_k|^2 above the switch (L = 3, Lambda = 1.5 D,
D > 1.17(n+1)) for n in [2, 64] and n in {96, 128, 192, 256, 512, 1024}, D/(1.17(n+1)) on 600 points of (1, 8];
and sup_I|g| for all n in [2, 40] on a grid of D just above the switch.  Writes scan_kappa_output.txt."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
from scipy.special import jv
HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "scan_kappa_output.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n")
qs = np.linspace(1.0, 8.0, 601)[1:]
worst = (2.0, None, None)
for n in list(range(2, 65)) + [96, 128, 192, 256, 512, 1024]:
    Lam = 1.5 * 1.17 * (n + 1) * qs
    nu = np.arange(1, n + 1)
    s = np.zeros_like(Lam)
    for i0 in range(0, n, 128):
        vv = nu[i0:i0 + 128]
        s += ((4 / Lam[:, None] ** 2) * vv[None, :] ** 2 * jv(vv[None, :], Lam[:, None]) ** 2).sum(axis=1)
    kap = 1 - s
    j = int(kap.argmin())
    if kap[j] < worst[0]:
        worst = (kap[j], n, 1.17 * qs[j])
say(f"min ||R||^2 above the switch, n in [2, 64] and {{96, 128, 192, 256, 512, 1024}}, D/(1.17(n+1)) in (1, 8]: "
    f"{worst[0]:.4f} at n = {worst[1]}, D/(n+1) = {worst[2]:.4f}")
t = np.linspace(-1 / 3, 1 / 3, 3001); ph = np.arccos(t); sp = np.sin(ph)
qs2 = np.linspace(1.0, 1.6, 241)[1:]
best = (0.0, None, None)
over = []
for n in range(2, 41):
    k = np.arange(n); Uk = np.sin(np.outer(k + 1, ph)) / sp
    m = 0.0; arg = None
    for q in qs2:
        D = 1.17 * (n + 1) * q; Lam = 1.5 * D
        gam = (2 / Lam) * (1j) ** (k % 4) * (k + 1) * jv(k + 1, Lam)
        v = np.abs(np.exp(1j * Lam * t) - gam @ Uk).max() / np.sqrt(1 - np.sum(np.abs(gam) ** 2))
        if v > m:
            m, arg = v, D / (n + 1)
    if m > 1.21:
        over.append((n, round(m, 4), round(arg, 4)))
    if m > best[0]:
        best = (m, n, arg)
say(f"max sup_I|g| above the switch, n in [2, 40], D/(1.17(n+1)) in (1, 1.6]: {best[0]:.4f} at n = {best[1]}, D/(n+1) = {best[2]:.4f}")
say(f"(n, max, at D/(n+1)) with max > 1.21: {over}")
out.close()
