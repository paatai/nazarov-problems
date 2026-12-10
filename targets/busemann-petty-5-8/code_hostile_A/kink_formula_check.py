"""Hostile check of Lemma 1.1(b) and Remark 1.3 (constructor_A.md) on polytopes in R^3, independent of formula (3.1).

A(theta) = area(P cap theta^perp) computed exactly (convex hull of the intersections of vertex-pair segments with the plane).
Lemma 1.1(b):  d+/dt A(theta_t) = int_{S^2 cap u^perp} rho^3 ( <xi,w> mbar_u - |<xi,w>| omega_u / 2 ) dsigma,
with theta_t = u cos t + w sin t, m_u^{+-}(xi) = max/min <y,u> over y in the subdifferential of the gauge at xi.
For P = {x : <x, a_i> <= 1}, the gauge is max_i <x, a_i> and its subdifferential at xi is conv{a_i : i active}.
We choose u orthogonal to an edge [v1, v2] of P (u = v1 x v2), so that the edge lies in u^perp and omega_u > 0 on an arc.
"""
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(7)


def section_area(V, theta):
    theta = theta / np.linalg.norm(theta)
    d = V @ theta
    pts = []
    for i in range(len(V)):
        if abs(d[i]) < 1e-15:
            pts.append(V[i])
        for j in range(i + 1, len(V)):
            if d[i] * d[j] < 0:
                lam = d[i] / (d[i] - d[j])
                pts.append(V[i] + lam * (V[j] - V[i]))
    pts = np.array(pts)
    e1 = np.cross(theta, [1.0, 0.3, 0.1]); e1 /= np.linalg.norm(e1)
    e2 = np.cross(theta, e1)
    Q = np.stack([pts @ e1, pts @ e2], 1)
    return ConvexHull(Q).volume


def facets(V):
    hull = ConvexHull(V)
    eq = hull.equations  # a.x + b <= 0
    A = eq[:, :3] / (-eq[:, 3:4])
    A = np.unique(np.round(A, 12), axis=0)
    return A, hull


def lemma_rhs(Aface, u, w, M=400000):
    e = np.cross(u, w)  # with w, an orthonormal basis of u^perp
    phi = (np.arange(M) + 0.5) * 2 * np.pi / M
    xi = np.outer(np.cos(phi), w) + np.outer(np.sin(phi), e)
    vals = xi @ Aface.T  # <xi, a_i>
    gauge = vals.max(1)
    rho = 1 / gauge
    active = vals >= gauge[:, None] - 1e-9 * np.abs(gauge[:, None])
    au = Aface @ u
    mplus = np.where(active, au[None, :], -np.inf).max(1)
    mminus = np.where(active, au[None, :], np.inf).min(1)
    a = xi @ w
    integrand = rho ** 3 * (a * 0.5 * (mplus + mminus) - 0.5 * np.abs(a) * (mplus - mminus))
    hz = np.sum(rho ** 3 * np.abs(a) * (mplus - mminus)) * 2 * np.pi / M
    return np.sum(integrand) * 2 * np.pi / M, hz


def one_sided(V, u, w, hs=(1e-4, 5e-5, 2.5e-5)):
    A0 = section_area(V, u)
    d = []
    for h in hs:
        th = u * np.cos(h) + w * np.sin(h)
        d.append((section_area(V, th) - A0) / h)
    # Richardson (first-order error in h)
    return 2 * d[1] - d[0], 2 * d[2] - d[1]


lines = []
# cube sanity check (Remark 1.3)
C = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float)
Ac, _ = facets(C)
u = np.array([1, 1, 0]) / np.sqrt(2); w = np.array([0, 0, 1.0])
r, hz = lemma_rhs(Ac, u, w)
fd = one_sided(C, u, w)
fdm = one_sided(C, u, -w)
lines.append(f"cube u=(1,1,0)/sqrt2, w=e3: Lemma RHS d+ = {r:.6f} (expect -2), h_Z(e3) = {hz:.6f} (expect 4); "
             f"finite-difference d+ = {fd[1]:.6f}, d+(-w) = {fdm[1]:.6f}; kink sum = {fd[1] + fdm[1]:.6f} (expect -4)")

for trial in range(4):
    X = rng.normal(size=(9, 3)) * rng.uniform(0.5, 1.5, size=3)
    V0 = np.vstack([X, -X])
    hull = ConvexHull(V0)
    V = V0[hull.vertices]
    Aface, hull = facets(V)
    # pick an edge of the hull: two vertices sharing two facets
    simp = hull.simplices
    edges = set()
    for s in simp:
        for i in range(3):
            a_, b_ = sorted((s[i], s[(i + 1) % 3]))
            edges.add((a_, b_))
    # keep a genuine edge (not a diagonal of a coplanar facet): check via facet equations
    eqs = hull.equations
    for (a_, b_) in sorted(edges):
        p, q = hull.points[a_], hull.points[b_]
        act = [k for k in range(len(eqs)) if abs(eqs[k, :3] @ p + eqs[k, 3]) < 1e-9 and abs(eqs[k, :3] @ q + eqs[k, 3]) < 1e-9]
        normals = np.unique(np.round(eqs[act, :3], 9), axis=0)
        if len(normals) == 2:
            break
    u = np.cross(p, q); u /= np.linalg.norm(u)
    for wv in [np.cross(u, p), rng.normal(size=3)]:
        wv = wv - (wv @ u) * u; wv /= np.linalg.norm(wv)
        r, hz = lemma_rhs(Aface, u, wv)
        r2, _ = lemma_rhs(Aface, u, -wv)
        fd = one_sided(V, u, wv)
        fdm = one_sided(V, u, -wv)
        lines.append(f"random polytope {trial}: d+ Lemma = {r:+.6f}, FD = {fd[1]:+.6f} ({fd[0]:+.6f});  "
                     f"d+(-w) Lemma = {r2:+.6f}, FD = {fdm[1]:+.6f};  kink: -h_Z(w) = {-hz:+.6f}, FD sum = {fd[1] + fdm[1]:+.6f}")
print("\n".join(lines))
open("kink_formula_check.txt", "w").write("\n".join(lines) + "\n")
