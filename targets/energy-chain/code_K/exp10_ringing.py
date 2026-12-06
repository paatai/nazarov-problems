"""Exp 10: ringing of the per-site peak sequence M_j during front development after a lattice-scale
initial perturbation; zeros ahead. Also a perturbation placed at a developed front (data block of ones)."""
import numpy as np
from exp05_persite import persite

T, dt, N = 150.0, 0.01, 500
cases = {
    "zeros": "",
    "101": "101",
    "1": "1",
    "11": "11",
    "1001": "1001",
    "10101": "10101",
    "best_refined_prefix": None,
}
for name, pat in cases.items():
    u0 = np.zeros(N)
    if pat is None:
        u0[:22] = [1.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.4119, 0.0001, 0.9784, 0.0, 0.9999, 0.0659, 0.9965, 0.0785, 0.9607, 0.189]
    else:
        u0[:len(pat)] = [float(c) for c in pat]
    M, tM = persite(u0, np.array([1.0]), 1.0, T, dt, 1)
    dev = M[:80] - 1.400677
    print(f"{name:>20}: max={M[:250].max():.5f} at j={np.argmax(M[:250])}")
    print("   M_j-1.400677 (x1e3), j=0..79:", " ".join(f"{1e3*x:.1f}" for x in dev))
# perturbation of a developed front: block of ones [0,60) with f=1 (front develops from j=60),
# then a structure placed d sites ahead of the block end.
print("structures ahead of a block-front (block [0,60), f=1):")
for struct in ["", "1", "01", "001", "101", "0101", "00101", "1010101"]:
    for d in [0, 1, 2, 4]:
        u0 = np.zeros(N); u0[:60] = 1.0
        for i, c in enumerate(struct):
            u0[60 + d + i] = float(c)
        M, tM = persite(u0, np.array([1.0]), 1.0, T, dt, 1)
        print(f"   struct='{struct}' d={d}: max_j>=55 M_j={M[55:250].max():.5f} at j={55+np.argmax(M[55:250])}")
        if struct == "":
            break
