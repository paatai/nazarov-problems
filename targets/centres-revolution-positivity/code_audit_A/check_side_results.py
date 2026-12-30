# Curated by Paata Ivanisvili
# Hostile audit A: the side results of Part A (N121).
# (1) max |s(P)-a|/R for P = conv(cap of the unit ball in R^3, opposite pole a): 1+x-x^2-x^3+x^4 with x = sin(psi0/2)
# (2) the tetrahedron conv{(0,+-b,0),(1,0,+-eps)}: p = (x0,0,0) is in the minimal unfolded region iff no reflection in a plane through p maps
#     the part of K beyond the plane into K.  (The reflected cap lies in K iff the reflected vertices beyond the plane lie in K.)
# (3) the remark on d -> infinity: K = conv((0, r0*B) u {(1, +-r e_i)}): s_u by simulation, c_u from an upper bound of the section volumes is not computed here.
import numpy as np, sympy as sp
x = sp.symbols('x', positive=True); f = 1 + x - x ** 2 - x ** 3 + x ** 4
psi, p0 = sp.symbols('psi p0', positive=True)
s1 = sp.integrate((1 + sp.cos(psi)) * sp.sin(psi), (psi, 0, p0)); X = sp.sin(p0 / 2); val = (s1 + (1 + sp.cos(p0)) * (sp.cos(p0) + X)) / 2
print("(1) formula against the integral:", max(abs(float((val - f.subs(x, X)).subs(p0, v))) for v in (0.2, 0.8, 1.5, 2.4)))
xs = (-1 + sp.sqrt(17)) / 8; print("    f'(x*) =", sp.simplify(sp.diff(f, x).subs(x, xs)), " f(x*) =", sp.nsimplify(sp.simplify(f.subs(x, xs))), "=", float(f.subs(x, xs)), " text:", float((405 + 51 * sp.sqrt(17)) / 512))

rng = np.random.default_rng(4)
def inside(P, b, e, tol=1e-12):
    X, Y, Z = P[..., 0], P[..., 1], P[..., 2]
    return (X >= -tol) & (X <= 1 + tol) & (np.abs(Y) <= b * (1 - X) + tol) & (np.abs(Z) <= e * X + tol)
def in_heart(x0, b, e, n=400000):
    V = np.array([[0, b, 0], [0, -b, 0], [1, 0, e], [1, 0, -e]]); w = rng.normal(size=(n, 3)); w[: n // 2, 0] *= 10 ** rng.uniform(-3, 0, n // 2); w[: n // 4, 1] *= 10 ** rng.uniform(-3, 0, n // 4)
    w /= np.linalg.norm(w, axis=1)[:, None]; good = np.ones(n, bool)                     # good = reflection works in the direction w
    for v in V:
        s = (v - np.array([x0, 0, 0])) @ w.T; R = v - 2 * s[:, None] * w; good &= (s <= 1e-9) | inside(R, b, e)
    return not good.any()
for b, e in ((.1, .1), (.05, .02), (.01, .01), (.2, .05)):
    lo, hi = np.sqrt(2 + 2 * e * e) * b, 1 - np.sqrt(2 + 2 * b * b) * e; ok = all(in_heart(t, b, e) for t in np.linspace(lo + 1e-3, hi - 1e-3, 7)); D = max(np.hypot(1, np.hypot(b, e)), 2 * b, 2 * e)
    print(f"(2) b={b}, eps={e}: claimed interval ({lo:.4f},{hi:.4f}) in the heart: {ok};  quotient >= {(hi - lo) / D:.4f};  outside, x0=0.3*b: in heart? {in_heart(.3 * b, b, e)}")
for d in (10 ** 3, 10 ** 5, 10 ** 7):
    n = d - 1; M = (2 * np.log(d)) ** .25; r0, r = M / np.sqrt(d), 2 * M / np.sqrt(2 * np.log(d)); m = 40; top = 0
    for _ in range(m): g = rng.normal(size=n); top += rng.normal() + r * np.abs(g).max() > r0 * np.linalg.norm(g)
    print(f"(3) d={d}: M={M:.2f}, bottom radius {r0:.4f}, top radius {r:.3f}, fraction of directions with the support point on top (= s_u): {top / m:.2f}")
