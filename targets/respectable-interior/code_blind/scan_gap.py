"""Scan the weirdness gap 1 - ||H_U|| of the BNP construction over the parameters (a, b) of B and over p (evidence only)."""
import sys
import numpy as np
import warnings
warnings.filterwarnings("ignore")
import bnp_weird as bw
from hankel import HankelProblem

M = 4096
ps = [float(x) for x in sys.argv[1:]] or [3.0, 4.0]
for (a, b) in [(0.2, 0.2), (0.3, 0.2), (0.2, 0.3), (0.3, 0.3), (0.35, 0.2), (0.2, 0.4), (0.1, 0.45), (0.4, 0.25), (0.34, 0.34)]:
    if a * a + b * b >= 0.25:
        continue
    d = bw.build_U(a=a, b=b, M=M, verbose=False)
    U = d["U"]
    err = np.max(np.abs(np.conj(np.transpose(U, (0, 2, 1))) @ U - np.eye(2)))
    cU = np.fft.fft(U, axis=0) / M
    tail = np.max(np.abs(cU[M // 4: 3 * M // 4]))
    out = []
    for p in ps:
        q = 2 * p / (p - 2)
        h, _, vals = HankelProblem(U, q, 128).maximize(restarts=8, seed=3)
        out.append(f"p={p:g}: ||H_U||={h:.6f} (gap {1 - h:.4f}, spread {vals.max() - vals.min():.1e})")
    print(f"a={a}, b={b}: unitarity err {err:.1e}, Fourier tail {tail:.1e} | " + " | ".join(out), flush=True)
