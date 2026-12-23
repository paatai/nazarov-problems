# Curated by Paata Ivanisvili
# Numerical evidence for Theorem E: mu = (f1 mu + f2 mu)/2 in the plane, f1(z)=lam*R_g z, f2(z)=lam*R_{-g} z + t.
# Correlation integral of the projection onto direction e at scales lam^k, computed from the 2^N atoms f_w(0).
import numpy as np, sys
lam = 0.25; g = 1.0; t = np.array([1.0, 0.0]); N = 20
R = lambda a: np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
# directions: bad direction e perpendicular to (lam R_g - I) t, and generic ones
b = (lam * R(g) - np.eye(2)) @ t; bad = np.array([-b[1], b[0]]) / np.linalg.norm(b)
dirs = {"bad direction": bad, "bad + g (also bad)": R(g) @ bad}
for a in (0.3, 0.9, 1.7, 2.5): dirs[f"angle {a}"] = np.array([np.cos(a), np.sin(a)])
# atoms: Z = sum_k lam^k R_{g S_k} t_{i_{k+1}}, S_k = (#1 - #2) of the first k letters
rot = np.zeros(1); pos = np.zeros((1, 2)); scale = 1.0
for k in range(N):
    c, s = np.cos(g * rot), np.sin(g * rot)
    shift = scale * np.stack([c * t[0] - s * t[1], s * t[0] + c * t[1]], axis=1)   # R_{g rot} t
    pos = np.concatenate([pos, pos + shift]); rot = np.concatenate([rot + 1, rot - 1]); scale *= lam
print("atoms", len(pos), flush=True)
for name, e in dirs.items():
    x = np.sort(pos @ e); out = []
    for k in range(2, N - 6):
        r = lam ** k * 1.0000001
        cnt = np.searchsorted(x, x + r, side="right") - np.searchsorted(x, x - r, side="left")
        out.append(np.log(cnt.mean() / len(x)))
    sl = [(out[i] - out[i + 4]) / (4 * np.log(1 / lam)) for i in range(len(out) - 4)]
    print(f"{name:20s} slopes over 4 levels: " + " ".join(f"{s:.3f}" for s in sl), flush=True)
