"""Hostile checks on the zonotope side (R^3), exact formulas, no discretisation.
Z = sum_i [-a_i, a_i];  |Z| = 8 sum_{i<j<k} |det(a_i,a_j,a_k)|;  Pi Z = sum_{i<j} [-4 a_i x a_j, 4 a_i x a_j]  (Lemma 2.1 / (Z4)).
(1) P(TZ) = P(Z) for random T (GL-invariance used in Prop. 1.5).
(2) class reduction P(Pi Z) <= P(Z), equality only for prisms (Prop. 1.5 mechanism).
(3) prisms: Pi^2 Z = c Z with c = |Pi Z|/|Z| (Prop. 1.3(i)).
(4) Greene/Motzkin: #planes spanned >= #points for random configurations in RP^2 (3 x N), equality only for near-pencils."""
import numpy as np, itertools
rng = np.random.default_rng(11)

def merge(gens, tol=1e-10):
    out = []
    for g in gens:
        n = np.linalg.norm(g)
        if n < tol: continue
        for k, h in enumerate(out):
            if np.linalg.norm(np.cross(g, h)) < tol * n * np.linalg.norm(h):
                out[k] = h + np.sign(g @ h) * g; break
        else:
            out.append(g.copy())
    return out

def vol(gens):
    return 8 * sum(abs(np.linalg.det(np.array(t))) for t in itertools.combinations(gens, 3))

def Pi(gens):
    return merge([4 * np.cross(a, b) for a, b in itertools.combinations(gens, 2)])

def P(gens):
    return vol(Pi(gens)) / vol(gens) ** 2

def hZ(gens, u):
    return sum(abs(g @ u) for g in gens)

print("(1) GL-invariance of P:")
for _ in range(3):
    g = list(rng.normal(size=(5, 3)))
    T = rng.normal(size=(3, 3))
    print(f"   P(Z) = {P(g):.12f}   P(TZ) = {P([T @ x for x in g]):.12f}")

print("(2) class reduction P(Pi Z) <= P(Z):")
cases = {
    "random5": list(rng.normal(size=(5, 3))),
    "random4": list(rng.normal(size=(4, 3))),
    "hex prism": [np.array([np.cos(t), np.sin(t), 0]) for t in (0, np.pi / 3, 2 * np.pi / 3)] + [np.array([0.3, -0.2, 1.4])],
    "cube": [np.eye(3)[i] for i in range(3)],
    "prism+extra": [np.array([np.cos(t), np.sin(t), 0]) for t in (0, 1.0, 2.0)] + [np.array([0, 0, 1.0]), np.array([1.0, 0, 1.0])],
}
for name, g in cases.items():
    p0, p1 = P(g), P(Pi(g))
    print(f"   {name:12s} P(Z) = {p0:.10f}  P(Pi Z) = {p1:.10f}  diff = {p0 - p1:.3e}")

print("(3) prisms: Pi^2 Z = c Z with c = |Pi Z|/|Z|")
for name in ("hex prism", "cube"):
    g = cases[name]
    g2 = Pi(Pi(g)); c = vol(Pi(g)) / vol(g)
    U = rng.normal(size=(200, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
    err = max(abs(hZ(g2, u) - c * hZ(g, u)) / (c * hZ(g, u)) for u in U)
    print(f"   {name:10s} c = {c:.10f}  max rel |h_Pi2Z - c h_Z| = {err:.2e}")

print("(4) Greene/Motzkin counts (points vs spanned planes = generator directions of Pi Z):")
for name, g in list(cases.items()) + [("random7", list(rng.normal(size=(7, 3)))),
                                       ("near-pencil 6", [np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(0, 3, 5)] + [np.array([0.1, 0.2, 1])]),
                                       ("two lines in RP^2 (3+3, not a near-pencil)", [np.array([np.cos(t), np.sin(t), 0]) for t in (0.1, 1.1, 2.1)] + [np.array([np.cos(t), 0, np.sin(t)]) for t in (0.4, 1.4, 2.4)])]:
    pts = merge(g); pl = Pi(pts)
    print(f"   {name:45s} points = {len(pts):3d}  planes = {len(pl):3d}")
