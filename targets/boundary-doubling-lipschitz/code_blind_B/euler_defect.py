"""Numerical test of the Euler-defect lemma (Lemma 1(iv) of blind_reconstruction_B.md); evidence only.

d = 3.  T = {y3 > g(y')}, g(y') = |y'| psi(theta) (positively homogeneous, Lipschitz constant L computed numerically).
Theta = id + phi with phi(x) = beta * sum_k c_k sin(w_k.x + p_k) v_k / S, where S = sum |c_k||w_k| so Lip(phi) <= beta,
then phi(x) - phi(0) to get phi(0) = 0.
The boundary Theta(dT) is the graph of F = G o Q^{-1}; at x' = Q(y') the lemma says
   |F - x'.grad F| <= c_* beta |x|,  c_* = 2 sqrt(1+K^2)/(1-beta), K = (L+gamma)/(1-gamma), gamma = beta sqrt(1+L^2).
We compute F - x'.grad F through the exact identity F - x'.gradF = G(y') - (DQ(y')^{-1} x').gradG(y'),
with DQ, gradG by central differences, and also check the identity against finite differences of F itself.
Also checks star-shapedness of epi(F) intersected with B(x1, sigma') about x1 = (0, a), a = 5 c_* beta, sigma' = 4 + 2a,
by testing random segments.
"""
import numpy as np

rng = np.random.default_rng(12345)


def make_psi(L0, nmodes=4):
    a = rng.normal(size=nmodes) / (1 + np.arange(nmodes)) ** 1.5
    b = rng.normal(size=nmodes) / (1 + np.arange(nmodes)) ** 1.5
    base = L0 * rng.uniform(-1, 1)

    def psi(t):
        s = base + 0 * t
        for k in range(nmodes):
            s = s + L0 * 0.5 * (a[k] * np.cos((k + 1) * t) + b[k] * np.sin((k + 1) * t))
        return s

    return psi


def make_g(psi):
    def g(yp):
        r = np.hypot(yp[..., 0], yp[..., 1])
        th = np.arctan2(yp[..., 1], yp[..., 0])
        return r * psi(th)

    return g


def lip_of_g(g):
    th = np.linspace(0, 2 * np.pi, 4001)
    pts = np.stack([np.cos(th), np.sin(th)], -1)
    h = 1e-6
    best = 0
    for e in [np.array([1, 0]), np.array([0, 1])]:
        pass
    # gradient norm on the unit circle (degree-0 homogeneous)
    gx = (g(pts + [h, 0]) - g(pts - [h, 0])) / (2 * h)
    gy = (g(pts + [0, h]) - g(pts - [0, h])) / (2 * h)
    return np.sqrt(gx**2 + gy**2).max()


def make_phi(beta, nmodes=6, d=3):
    W = rng.normal(size=(nmodes, d)) * rng.uniform(0.5, 6, size=(nmodes, 1))
    P = rng.uniform(0, 2 * np.pi, size=nmodes)
    V = rng.normal(size=(nmodes, d))
    V /= np.linalg.norm(V, axis=1, keepdims=True)
    C = rng.normal(size=nmodes)
    S = np.sum(np.abs(C) * np.linalg.norm(W, axis=1))

    def phi_raw(x):
        s = np.zeros(x.shape)
        for k in range(nmodes):
            s = s + C[k] * np.sin(x @ W[k] + P[k])[..., None] * V[k]
        return beta * s / S

    z0 = phi_raw(np.zeros((1, d)))[0]

    def phi(x):
        return phi_raw(x) - z0

    return phi


def test_one(L0, beta_frac):
    psi = make_psi(L0)
    g = make_g(psi)
    L = lip_of_g(g)
    beta = beta_frac / (100 * np.sqrt(1 + L**2))
    phi = make_phi(beta)
    gam = beta * np.sqrt(1 + L**2)
    K = (L + gam) / (1 - gam)
    cst = 2 * np.sqrt(1 + K**2) / (1 - beta)

    def P(yp):
        p = np.concatenate([yp, g(yp)[..., None]], -1)
        return p + phi(p), p

    # sample y' in an annulus/disc, avoid 0
    n = 4000
    rr = 4 * np.sqrt(rng.uniform(0.0001, 1, n))
    tt = rng.uniform(0, 2 * np.pi, n)
    yp = np.stack([rr * np.cos(tt), rr * np.sin(tt)], -1)
    h = 1e-6
    X, p = P(yp)
    xprime = X[:, :2]
    Gv = X[:, 2]
    # DQ and grad G by central differences
    DQ = np.zeros((n, 2, 2))
    gG = np.zeros((n, 2))
    for j in range(2):
        e = np.zeros(2)
        e[j] = h
        Xp, _ = P(yp + e)
        Xm, _ = P(yp - e)
        DQ[:, :, j] = (Xp[:, :2] - Xm[:, :2]) / (2 * h)
        gG[:, j] = (Xp[:, 2] - Xm[:, 2]) / (2 * h)
    sol = np.linalg.solve(DQ, xprime[..., None])[..., 0]
    defect = Gv - np.sum(sol * gG, -1)
    xnorm = np.linalg.norm(X, axis=1)
    ratio = np.abs(defect) / (beta * xnorm)
    # cross-check gradF = DQ^{-T} gradG against finite differences of F(x') via inverting Q
    def Qinv(xp, y0):
        y = y0.copy()
        for _ in range(200):
            Xy, _ = P(y)
            y = y - (Xy[:, :2] - xp)
        return y
    idx = rng.choice(n, 50, replace=False)
    gF_fd = np.zeros((50, 2))
    for j in range(2):
        e = np.zeros(2)
        e[j] = 1e-5
        yp_p = Qinv(xprime[idx] + e, yp[idx])
        yp_m = Qinv(xprime[idx] - e, yp[idx])
        gF_fd[:, j] = (P(yp_p)[0][:, 2] - P(yp_m)[0][:, 2]) / 2e-5
    gF_formula = np.linalg.solve(np.transpose(DQ[idx], (0, 2, 1)), gG[idx][..., None])[..., 0]
    err = np.abs(gF_fd - gF_formula).max()
    # star-shapedness test about x1=(0,0,a)
    a = 5 * cst * beta
    sig = 4 + 2 * a
    x1 = np.array([0, 0, a])
    # F on demand via Qinv from initial guess y'=x'
    def F(xp):
        y = Qinv(xp, xp.copy())
        return P(y)[0][:, 2]
    m = 1500
    # random points in B(x1, sig) above graph
    pts = x1 + sig * rng.normal(size=(m, 3)) * (rng.uniform(0, 1, (m, 1)) ** (1 / 3)) / np.linalg.norm(
        rng.normal(size=(m, 3)), axis=1, keepdims=True)
    pts = pts[np.linalg.norm(pts - x1, axis=1) < sig]
    above = pts[:, 2] > F(pts[:, :2])
    pts = pts[above]
    bad = 0
    ts = np.linspace(0.0, 1.0, 81)[1:-1]
    for t in ts:
        z = x1 + t * (pts - x1)
        bad += np.sum(z[:, 2] <= F(z[:, :2]))
    return dict(L=L, beta=beta, cstar=cst, max_ratio=ratio.max(), grad_err=err, a=a,
                n_seg=len(pts), bad_segment_points=int(bad))


lines = []
for L0 in [0.2, 1.0, 3.0, 10.0]:
    for bf in [0.3, 1.0]:
        r = test_one(L0, bf)
        lines.append(
            f"L={r['L']:.3f} beta={r['beta']:.2e} c_*={r['cstar']:.3f} max|F-x'.gradF|/(beta|x|)={r['max_ratio']:.3f} "
            f"(<= c_*?) {r['max_ratio'] <= r['cstar']}; gradF identity err={r['grad_err']:.1e}; a={r['a']:.4f}; "
            f"segments={r['n_seg']} bad points={r['bad_segment_points']}")
        print(lines[-1], flush=True)
open(__file__.replace("euler_defect.py", "euler_defect_out.txt"), "w").write("\n".join(lines) + "\n")
