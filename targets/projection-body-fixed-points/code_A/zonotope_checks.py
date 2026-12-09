"""(1) Prism formula check: K = C x [-h,h], C a random centrally symmetric polygon; compare vol_2(K|u^perp)
    (computed from the zonotope formula 4*sum_{i<j}|det(a_i,a_j,u)|) with |C||u3| + 4h h_C(R u').
(2) Pi on zonotopes in R^3: generators a_i -> 4 a_i x a_j (i<j); count distinct directions (projective points)
    = number of planes spanned by the generators; record points vs planes (Basterfield-Kelly/Greene: planes >= points,
    equality iff the configuration is a direct sum of rank-1 and rank-2 pieces, i.e. a near-pencil in R^3).
Output: zonotope_checks.json"""
import numpy as np, json, itertools
rng = np.random.default_rng(3)
def proj_area(gens, u):
    u = u / np.linalg.norm(u)
    return 4 * sum(abs(np.linalg.det(np.array([a, b, u]))) for a, b in itertools.combinations(gens, 2))
out = {}
# (1)
k = 5
ang = np.sort(rng.uniform(0, np.pi, k)); lens = rng.uniform(0.3, 1.5, k)
gens2 = [np.array([l * np.cos(t), l * np.sin(t), 0.0]) for l, t in zip(lens, ang)]
h = 0.7
gens = gens2 + [np.array([0, 0, h])]
areaC = 4 * sum(abs(a[0] * b[1] - a[1] * b[0]) for a, b in itertools.combinations(gens2, 2))
def hC(x):  # support function of the zonogon C = sum [-a,a]
    return sum(abs(a[0] * x[0] + a[1] * x[1]) for a in gens2)
errs = []
for _ in range(200):
    u = rng.normal(size=3); u /= np.linalg.norm(u)
    lhs = proj_area(gens, u)
    Ru = np.array([-u[1], u[0]])
    rhs = areaC * abs(u[2]) + 4 * h * hC(Ru)
    errs.append(abs(lhs - rhs) / lhs)
out["prism_formula_max_rel_err"] = float(max(errs))
print("prism formula max rel err:", max(errs))
# (2)
def directions(vs, tol=1e-9):
    reps = []
    for v in vs:
        n = np.linalg.norm(v)
        if n < tol: continue
        v = v / n
        if not any(abs(abs(v @ r) - 1) < 1e-9 for r in reps): reps.append(v)
    return reps
def pi_dirs(dirs):
    return directions([np.cross(a, b) for a, b in itertools.combinations(dirs, 2)])
cases = {}
for name, dirs in {
    "cube": [np.eye(3)[i] for i in range(3)],
    "hex_prism": [np.array([np.cos(t), np.sin(t), 0]) for t in (0, np.pi / 3, 2 * np.pi / 3)] + [np.array([0.2, 0.1, 1.0])],
    "rhombic_dodecahedron(4 gen)": [np.array(v, float) for v in [(1, 1, 1), (1, -1, 1), (1, 1, -1), (-1, 1, 1)]],
    "random5": list(rng.normal(size=(5, 3))),
    "prism+1 extra": [np.array([np.cos(t), np.sin(t), 0]) for t in (0, 1.0, 2.0)] + [np.array([0, 0, 1.0]), np.array([1.0, 0, 1.0])],
}.items():
    d0 = directions(dirs); seq = [len(d0)]
    d = d0
    for _ in range(2):
        d = pi_dirs(d); seq.append(len(d))
        if len(d) > 400: break
    cases[name] = seq
    print(f"{name:30s} #directions under Pi: {seq}")
out["direction_counts"] = cases
json.dump(out, open("zonotope_checks.json", "w"), indent=1)
