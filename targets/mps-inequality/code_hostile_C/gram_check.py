"""Hostile audit C: norm of the junction block |sin pi b|/(pi (x+y+b)), x>=1, y>=0, M x M. Output: gram_check.txt"""
import numpy as np
out = open("gram_check.txt", "w")
for M in [256, 1024, 2048]:
    x = np.arange(1, M + 1)[:, None]; y = np.arange(0, M)[None, :]
    for b in [0.5, 0.25]:
        B = np.abs(np.sin(np.pi * b)) / (np.pi * (x + y + b))
        v = np.ones(M)
        for _ in range(3000):
            w = B.T @ (B @ v); w /= np.linalg.norm(w)
            if np.linalg.norm(w - v) < 1e-13: break
            v = w
        nrm = np.sqrt(np.linalg.norm(B.T @ (B @ v)))
        out.write("M=%5d beta=%.2f  ||B|| = %.4f = %.4f |sin pi beta|\n" % (M, b, nrm, nrm / np.sin(np.pi * b)))
out.close()
