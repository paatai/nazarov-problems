"""Cross-block Gram operator at a single junction: Lambda = {0..M-1} U {M-1+1+beta, ...} (jump beta).
B_{x,y} = int_I e(lam_x - mu_y) = sinc, lam in block 1, mu in block 2.  ||B||_2 -> |sin(pi beta)| (Hilbert's constant),
so the Gram matrix I + [[0,B],[B*,0]] has smallest eigenvalue 1 - ||B|| -> 0 exactly at beta = 1/2."""
import numpy as np
for M in [64, 256, 1024, 2048]:
    row = []
    for beta in [0.1, 0.25, 0.4, 0.5]:
        lam = np.arange(M, dtype=float)
        mu = M - 1 + 1 + beta + np.arange(M)
        D = lam[:, None] - mu[None, :]
        B = np.sin(np.pi * D) / (np.pi * D)
        row.append("beta=%.2f ||B||=%.4f (|sin pi beta|=%.4f)" % (beta, np.linalg.norm(B, 2), abs(np.sin(np.pi * beta))))
    print("M=%5d  " % M + "  ".join(row), flush=True)
