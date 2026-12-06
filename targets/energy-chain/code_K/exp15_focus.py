"""Exp 15: compression waves focusing into a shock (Burgers-type steepening): data u_j = g(j/L) decreasing
ramps of various shapes, with f == 1 and f == 0; also ramps sitting on top of a block of ones."""
import numpy as np
from core import rk4_batch_full

T, dt = 150.0, 0.02
N = int(3.2 * T + 400)
U0 = []; meta = []
for L in [2, 4, 8, 16, 32, 64, 128]:
    x = np.arange(N) / L
    shapes = {
        "linear": np.clip(1 - x, 0, 1),
        "cos": np.where(x < 1, 0.5 * (1 + np.cos(np.pi * np.clip(x, 0, 1))), 0.0),
        "sqrt": np.clip(1 - x, 0, 1) ** 0.5,
        "square": np.clip(1 - x, 0, 1) ** 2,
        # focusing: characteristics x_j + 3 u_j t meet at the same point at t = L/3 -> u = (L - j)/L (linear)
        # in w=u^2 variables the char speed is 3 sqrt(w); use u_j = sqrt(1 - j/L) (concave in u)
        "w-linear": np.sqrt(np.clip(1 - x, 0, 1)),
    }
    for nm, u in shapes.items():
        for fval in [1.0, 0.0]:
            for offset in [0, 20]:
                u0 = np.zeros(N)
                u0[:offset] = 1.0
                u0[offset:] = u[:N - offset]
                U0.append(u0); meta.append((L, nm, fval, offset))
U0 = np.array(U0)
FV = np.array([[m[2]] for m in meta])
out = rk4_batch_full(U0, FV, 1.0, T, dt, 1, -1)
k = np.argsort(-out[:, 0])
print("top 12 (L, shape, f, offset): sup, j, t")
for i in k[:12]:
    print(f"   {meta[i]}: {out[i,0]:.5f} at j={int(out[i,1])} t={out[i,2]:.2f}")
