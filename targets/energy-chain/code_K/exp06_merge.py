"""Exp 06: front mergers.  f == 1 (bulk 1 front from boundary); data u_j = b on [0,J), 0 beyond.
Front A (bulk b) runs into zeros at speed 2b; front B (1 into b) is faster and catches A.
Also: three-level staircases 1 > b1 > b2 and repeated mergers."""
import numpy as np
from core import rk4_batch_full

T, dt = 160.0, 0.02
N = int(3.2 * T + 200)
rows = []
bs = np.linspace(0.05, 0.95, 19)
Js = [5, 10, 20, 40, 80]
U0 = []; meta = []
for b in bs:
    for J in Js:
        u0 = np.zeros(N); u0[:J] = b
        U0.append(u0); meta.append((b, J))
U0 = np.array(U0); FV = np.ones((len(U0), 1))
out = rk4_batch_full(U0, FV, 1.0, T, dt, 1, -1)
k = np.argsort(-out[:, 0])
print("two-level staircase (f=1, b on [0,J)): top 10")
for i in k[:10]:
    print(f"  b={meta[i][0]:.3f} J={meta[i][1]}: sup={out[i,0]:.5f} at j={int(out[i,1])} t={out[i,2]:.2f}")
# three-level: b1 on [0,J1), b2 on [J1, J1+J2)
U0 = []; meta = []
for b1 in [0.5, 0.7, 0.85]:
    for b2 in [0.2, 0.35, 0.5]:
        if b2 >= b1: continue
        for J1 in [10, 30]:
            for J2 in [10, 30, 60]:
                u0 = np.zeros(N); u0[:J1] = b1; u0[J1:J1 + J2] = b2
                U0.append(u0); meta.append((b1, b2, J1, J2))
U0 = np.array(U0); FV = np.ones((len(U0), 1))
out = rk4_batch_full(U0, FV, 1.0, T, dt, 1, -1)
k = np.argsort(-out[:, 0])
print("three-level staircase: top 8")
for i in k[:8]:
    print(f"  b1,b2,J1,J2={meta[i]}: sup={out[i,0]:.5f} at j={int(out[i,1])} t={out[i,2]:.2f}")
# geometric staircase of many levels: levels b_k = r^k on blocks of length ell
U0 = []; meta = []
for r in [0.6, 0.75, 0.85, 0.9]:
    for ell in [3, 6, 12, 24]:
        u0 = np.zeros(N)
        for kk in range(0, 400):
            a, bnd = kk * ell, (kk + 1) * ell
            if a >= N - 300: break
            u0[a:bnd] = r ** (kk + 1)
        U0.append(u0); meta.append((r, ell))
U0 = np.array(U0); FV = np.ones((len(U0), 1))
out = rk4_batch_full(U0, FV, 1.0, T, dt, 1, -1)
k = np.argsort(-out[:, 0])
print("geometric staircase b_k=r^k, block length ell: top 8")
for i in k[:8]:
    print(f"  r,ell={meta[i]}: sup={out[i,0]:.5f} at j={int(out[i,1])} t={out[i,2]:.2f}")
