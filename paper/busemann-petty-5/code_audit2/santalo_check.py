"""Independent checks of numbers in Sections 5.4-5.5 (Conjecture S evidence and Banach-Mazur distances).

(i)   The thin band rho = 1 + eps exp(-(cos psi / w)^2), eps = 2e-4, w = 0.08, in R^3 and R^4 (the case with the smallest
      margin, 3.8e-7).  Volumes by Gauss-Jacobi rules on the analytic radial function (m = 800, 1600, 3200 nodes),
      support functions by Newton's method, rho_IK by the section integral; plus the second-order prediction of
      Proposition D from the Gegenbauer coefficients of exp(-(t/w)^2).  The two methods share no code.
(ii)  Cylinder B^2 x [-1,1] in R^3: Psi(K)/Psi(B) = 3/4 exactly; Psi(IK)/Psi(B) from the closed-form section function
      with adaptive quadrature (compared with 0.8962440 from the revolution code and 0.89638 from the 3-d code).
(iii) Cube and octahedron in R^3 (non-revolution code of the paper uses spherical Fibonacci grids): here IK is
      approximated from inside by the convex hull P_m of the points A(xi) xi on cube-sphere grids, and
      Psi(P_m) = vol(P_m) vol(P_m^o) is extrapolated in the grid size.
(iv)  Banach-Mazur distances of the band and of its intersection body in the positions diag(1,..,1,lam).
Run: python3 santalo_check.py > santalo_check.txt
"""
import numpy as np
from math import comb
from scipy.special import roots_jacobi, eval_gegenbauer
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.spatial import ConvexHull

out = []


def say(s=""):
    print(s, flush=True)
    out.append(s)


def jac(m, a):
    x, w = roots_jacobi(m, a, a)
    return x, w / w.sum()


def support(rfun, drfun, alpha, iters=80):
    psi = alpha.copy()
    for _ in range(iters):
        hh = 1e-6
        f = lambda p: drfun(p) * np.cos(p - alpha) - rfun(p) * np.sin(p - alpha)
        step = f(psi) / ((f(psi + hh) - f(psi - hh)) / (2 * hh))
        psi = psi - step
        if np.max(np.abs(step)) < 1e-15:
            break
    return rfun(psi) * np.cos(psi - alpha)


def psi_pair(n, R, dR, m):
    """Psi(K)/Psi(B), Psi(IK)/Psi(B) for the zonal body with rho(psi) = R(cos psi)."""
    tv, tw = jac(m, (n - 3) / 2)
    sv, sw = jac(m, (n - 4) / 2)
    rho = lambda p: R(np.cos(p))
    drho = lambda p: -dR(np.cos(p)) * np.sin(p)
    ang = np.arccos(tv)
    pk = np.sum(tw * R(tv) ** n) * np.sum(tw * support(rho, drho, ang) ** (-n))

    def rIK(a):
        z = np.outer(np.sin(np.atleast_1d(a)), sv)
        return (R(z) ** (n - 1)) @ sw

    def drIK(a):
        a = np.atleast_1d(a)
        z = np.outer(np.sin(a), sv)
        return ((n - 1) * R(z) ** (n - 2) * dR(z) * np.outer(np.cos(a), sv)) @ sw

    pik = np.sum(tw * rIK(ang) ** n) * np.sum(tw * support(rIK, drIK, ang) ** (-n))
    return pk, pik, rIK


EPS, W = 2e-4, 0.08
Rb = lambda t: 1 + EPS * np.exp(-(t / W) ** 2)
dRb = lambda t: -2 * EPS * t / W ** 2 * np.exp(-(t / W) ** 2)

say("(i) band eps = 2e-4, w = 0.08")
paper = {3: (0.9999995488, 0.9999999303), 4: (0.999999244, 0.9999999695)}
for n in (3, 4):
    res = []
    for m in (800, 1600, 3200):
        pk, pik, _ = psi_pair(n, Rb, dRb, m)
        res.append((m, 1 - pk, 1 - pik, pik - pk))
    for m, dK, dI, mg in res:
        say(f"  n={n} m={m:5d}: deficit(K) = {dK:.6e}  deficit(IK) = {dI:.6e}  margin Psi(IK)-Psi(K) = {mg:.6e}")
    say(f"  n={n} change of the margin from m=1600 to m=3200: {abs(res[2][3] - res[1][3]):.1e}")
    # second-order prediction from Gegenbauer coefficients
    lamg = (n - 2) / 2
    tv, tw = jac(4000, (n - 3) / 2)
    phi = np.exp(-(tv / W) ** 2)
    dK2 = dI2 = 0.0
    for k in range(2, 801, 2):
        Pk = eval_gegenbauer(k, lamg, tv) / eval_gegenbauer(k, lamg, 1.0)
        Nk = (2 * k + n - 2) * comb(k + n - 3, k) / (n - 2)
        nrm = Nk * np.sum(tw * phi * Pk) ** 2
        qk = n / 2 * (k * (k + n - 2) - 2 * n)
        lk = eval_gegenbauer(k, lamg, 0.0) / eval_gegenbauer(k, lamg, 1.0)
        dK2 += qk * nrm
        dI2 += qk * (n - 1) ** 2 * lk ** 2 * nrm
    say(f"  n={n} Proposition D (second order): deficit(K) = {EPS**2*dK2:.6e}  deficit(IK) = {EPS**2*dI2:.6e}  "
        f"margin = {EPS**2*(dK2-dI2):.6e}")
    say(f"  n={n} paper's code (lyapunov_test.json): deficit(K) = {1-paper[n][0]:.6e}  margin = {paper[n][1]-paper[n][0]:.6e}")

# ---------------------------------------------------------------- (ii) cylinder in R^3
say()
say("(ii) cylinder B^2 x [-1,1] in R^3")


def A_cyl(a):
    a = min(a, np.pi - a)
    if a <= np.pi / 4:
        return np.pi / np.cos(a)
    c = 1 / np.tan(a)
    return 2 / np.cos(a) * (c * np.sqrt(1 - c * c) + np.arcsin(c)) if a < np.pi / 2 - 1e-12 else 4.0


def h_IK(b):
    f = lambda a: -A_cyl(a) * np.cos(a - b)
    r = minimize_scalar(f, bounds=(max(0.0, b - 0.8), min(np.pi, b + 0.8)), method="bounded",
                        options={"xatol": 1e-13, "maxiter": 500})
    best = -r.fun
    for a0 in (np.pi / 4, 3 * np.pi / 4, b):
        best = max(best, -f(a0))
    return best


vI = 2 * np.pi / 3 * sum(quad(lambda a: A_cyl(a) ** 3 * np.sin(a), lo, hi, epsabs=1e-13, epsrel=1e-13, limit=200)[0]
                         for lo, hi in ((0, np.pi / 4), (np.pi / 4, np.pi / 2)))
vIo = 2 * np.pi / 3 * quad(lambda b: h_IK(b) ** -3 * np.sin(b), 0, np.pi / 2, epsabs=1e-12, epsrel=1e-12, limit=400,
                            points=[np.pi / 4])[0]
vI, vIo = 2 * vI, 2 * vIo
psiB = (4 * np.pi / 3) ** 2
say(f"  Psi(K)/Psi(B) = (2 pi)(2 pi/3)/(4 pi/3)^2 = {2*np.pi*2*np.pi/3/psiB:.10f}")
say(f"  Psi(IK)/Psi(B) = {vI*vIo/psiB:.8f}   (paper: 0.8962440 revolution code, 0.89638 3-d code)")

# ---------------------------------------------------------------- (iii) cube and octahedron
say()
say("(iii) cube and octahedron: inner hull approximations of IK on cube-sphere grids")


def section_areas(V, E, TH):
    """Vectorized: areas of conv(V) cap theta^perp for unit vectors TH (m x 3)."""
    d = TH @ V.T  # m x nv
    pts, valid = [], []
    for i, j in E:
        di, dj = d[:, i], d[:, j]
        cross = di * dj < 0
        s = np.where(cross, di / np.where(cross, di - dj, 1), 0)
        P = V[i][None, :] + s[:, None] * (V[j] - V[i])[None, :]
        pts.append(P)
        valid.append(cross)
    for i in range(len(V)):
        on = np.abs(d[:, i]) < 1e-14
        pts.append(np.repeat(V[i][None, :], len(TH), 0))
        valid.append(on)
    P = np.stack(pts, 1)            # m x k x 3
    M = np.stack(valid, 1)          # m x k
    a = np.where(np.abs(TH[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    b1 = a - np.sum(a * TH, 1, keepdims=True) * TH
    b1 /= np.linalg.norm(b1, axis=1, keepdims=True)
    b2 = np.cross(TH, b1)
    x = np.einsum("mkd,md->mk", P, b1)
    y = np.einsum("mkd,md->mk", P, b2)
    cnt = M.sum(1, keepdims=True)
    cx = np.where(M, x, 0).sum(1, keepdims=True) / cnt
    cy = np.where(M, y, 0).sum(1, keepdims=True) / cnt
    ang = np.where(M, np.arctan2(y - cy, x - cx), np.inf)
    order = np.argsort(ang, 1)
    xs = np.take_along_axis(x, order, 1)
    ys = np.take_along_axis(y, order, 1)
    idx = np.arange(P.shape[1])[None, :]
    nxt = np.where(idx + 1 < cnt, idx + 1, 0)
    xn = np.take_along_axis(xs, nxt, 1)
    yn = np.take_along_axis(ys, nxt, 1)
    term = np.where(idx < cnt, xs * yn - ys * xn, 0.0)
    return 0.5 * np.abs(term.sum(1))


def cube_sphere(N):
    g = np.tan(np.pi / 4 * (2 * (np.arange(N) + 0.5) / N - 1))
    U, Vv = np.meshgrid(g, g)
    U, Vv = U.ravel(), Vv.ravel()
    faces = []
    for ax in range(3):
        for sg in (1, -1):
            X = np.zeros((len(U), 3))
            X[:, ax] = sg
            X[:, (ax + 1) % 3] = U
            X[:, (ax + 2) % 3] = Vv
            faces.append(X)
    X = np.concatenate(faces)
    return X / np.linalg.norm(X, axis=1, keepdims=True)


def psi_inner(V, E, N, rot):
    TH = cube_sphere(N) @ rot.T
    A = np.concatenate([section_areas(V, E, TH[i:i + 20000]) for i in range(0, len(TH), 20000)])
    pts = A[:, None] * TH
    hull = ConvexHull(pts)
    eq = hull.equations                          # a.x + c <= 0, c < 0
    dual = eq[:, :3] / (-eq[:, 3:4])
    return hull.volume * ConvexHull(dual).volume / psiB


Vc = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)], float)
Ec = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(np.abs(Vc[i] - Vc[j])) == 2]
Vo = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float)
Eo = [(i, j) for i in range(6) for j in range(i + 1, 6) if abs(Vo[i] @ Vo[j]) < 0.5]
q, _ = np.linalg.qr(np.random.default_rng(3).normal(size=(3, 3)))
tests = np.array([[0.0, 0.0, 1.0], [1, 1, 0], [1, 1, 1]]) + 1e-9 * np.array([[0.31, 0.17, 0.05]])
tests = tests / np.linalg.norm(tests, axis=1, keepdims=True)
say("  sanity: cube sections at e3, (1,1,0), (1,1,1): " + ", ".join(f"{a:.8f}" for a in section_areas(Vc, Ec, tests[:3]))
    + f"  (exact 4, {4*np.sqrt(2):.8f}, {3*np.sqrt(3):.8f}); octahedron: "
    + ", ".join(f"{a:.8f}" for a in section_areas(Vo, Eo, tests[:3])) + f"  (exact 2, {np.sqrt(2):.8f}, {3*np.sqrt(3)/4:.8f})")
res = {}
for name, V, E, base in (("cube", Vc, Ec, 32 / 3), ("octahedron", Vo, Eo, 32 / 3)):
    vals = []
    for N in (64, 128, 256):
        vals.append(psi_inner(V, E, N, q))
    r1 = (4 * vals[1] - vals[0]) / 3
    r2 = (4 * vals[2] - vals[1]) / 3
    res[name] = (base / psiB, r2)
    say(f"  {name}: Psi(K)/Psi(B) = {base/psiB:.6f};  Psi(P_m)/Psi(B) for N = 64, 128, 256: "
        f"{vals[0]:.6f}, {vals[1]:.6f}, {vals[2]:.6f};  Richardson (N^-2): {r1:.6f}, {r2:.6f}")
ratio = (1 - res["octahedron"][1]) / (1 - res["octahedron"][0])
say(f"  deficit ratio of the octahedron (1 - Psi(IK))/(1 - Psi(K)) = {ratio:.4f}  (paper: 0.670); "
    f"cube: {(1 - res['cube'][1]) / (1 - res['cube'][0]):.4f}")
say("  paper (santalo_3d): cube 0.60792 -> 0.81033, octahedron 0.60792 -> 0.73721")

# ---------------------------------------------------------------- (iv) Banach-Mazur distances
say()
say("(iv) Banach-Mazur distance to the ball in the positions diag(1,..,1,lam), band eps = 2e-4, w = 0.08")


def bm(rfun):
    p = np.linspace(0, np.pi / 2, 200001)
    r = rfun(p)

    def ratio(l):
        rr = r * np.sqrt(np.sin(p) ** 2 + l ** 2 * np.cos(p) ** 2)
        return rr.max() / rr.min()

    sol = minimize_scalar(ratio, bounds=(0.99, 1.01), method="bounded", options={"xatol": 1e-14})
    return sol.fun - 1


say(f"  K: d - 1 = {bm(lambda p: Rb(np.cos(p))):.4e}  (paper 1.92e-4)")
for n in (3, 4):
    _, _, rIK = psi_pair(n, Rb, dRb, 1600)
    say(f"  IK, n={n}: d - 1 = {bm(lambda p: rIK(p)):.4e}  (paper {'3.04e-4' if n == 3 else '4.1e-4'})")

open("santalo_check.txt", "w").write("\n".join(out) + "\n")
