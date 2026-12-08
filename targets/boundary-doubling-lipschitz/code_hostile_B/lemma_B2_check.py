"""Hostile audit B: independent numerical check of Lemmas B.1 and B.2 (constructor_B.md, Sec. 2), d = 3.

For Theta = id + phi (phi(0)=0, Lip phi <= beta) and T = {y_3 > g(y')} with g 1-homogeneous and L-Lipschitz:
  * F is computed from the definition F = B o A^{-1} (A^{-1} by fixed-point iteration), grad F by central
    differences of this F (independent of the chain-rule formula), and E_F = F - Y'.grad F;
  * the claimed identity E_F = (-grad F, 1).[phi(G y') - D(phi o G)(y') y'] is evaluated separately;
  * the bound |E_F| <= C beta |Y'| with C = 2 sqrt(1+L^2) sqrt(1+Lam^2)/(1-beta_1) is tested, including
    near the vertex and for an adversarial radial zigzag perturbation designed to approach the bound;
  * Lemma B.1 (Theta(T) is the epigraph of F) is tested on random points.
Run: OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 lemma_B2_check.py > lemma_B2_check_output.txt
"""
import numpy as np

rng = np.random.default_rng(20261208)

# ---------------- cones ----------------
def cone_wedge(L):
    g = lambda y: L * abs(y[0])
    dg = lambda y: np.array([L * np.sign(y[0]), 0.0])
    return g, dg, L

def cone_pl_reentrant(L):
    # g = L*(|y1| - 0.5|y2|): kinks along both axes, concave across y2 = 0
    g = lambda y: L * (abs(y[0]) - 0.5 * abs(y[1]))
    dg = lambda y: np.array([L * np.sign(y[0]), -0.5 * L * np.sign(y[1])])
    return g, dg, L * np.sqrt(1.25)

def cone_smooth(L):
    c = np.array([0.3, 0.7, -0.4, 0.25])
    psi = lambda t: c[0] + c[1] * np.cos(t) + c[2] * np.sin(2 * t) + c[3] * np.cos(3 * t)
    dpsi = lambda t: -c[1] * np.sin(t) + 2 * c[2] * np.cos(2 * t) - 3 * c[3] * np.sin(3 * t)
    tt = np.linspace(0, 2 * np.pi, 200001)
    lip0 = np.max(np.sqrt(psi(tt) ** 2 + dpsi(tt) ** 2))
    s = L / lip0
    def g(y):
        r = np.hypot(y[0], y[1]); t = np.arctan2(y[1], y[0])
        return s * r * psi(t)
    def dg(y):
        t = np.arctan2(y[1], y[0])
        er = np.array([np.cos(t), np.sin(t)]); et = np.array([-np.sin(t), np.cos(t)])
        return s * (psi(t) * er + dpsi(t) * et)
    return g, dg, L

# ---------------- perturbations (value and Jacobian) ----------------
def pert_trig(beta, K=6):
    W = rng.normal(size=(K, 3)) * rng.uniform(0.5, 4.0, size=(K, 1))
    V = rng.normal(size=(K, 3)); V /= np.linalg.norm(V, axis=1, keepdims=True)
    b = rng.uniform(0, 2 * np.pi, size=K)
    c = rng.uniform(-1, 1, size=K)
    c /= np.sum(np.abs(c) * np.linalg.norm(W, axis=1))  # sum |c_k||w_k| = 1  =>  Lip <= beta
    def phi(x):
        return beta * ((c * (np.sin(W @ x + b) - np.sin(b))) @ V)
    def Dphi(x):
        return beta * (V.T * (c * np.cos(W @ x + b))) @ W
    return phi, Dphi

def pert_logper(beta, e):
    e = e / np.linalg.norm(e)
    def phi(x):
        r = np.linalg.norm(x)
        return np.zeros(3) if r == 0 else beta * e * r * np.sin(np.log(r)) / np.sqrt(2)
    def Dphi(x):
        r = np.linalg.norm(x)
        return beta * np.outer(e, (np.sin(np.log(r)) + np.cos(np.log(r))) * x / r) / np.sqrt(2)
    return phi, Dphi

def pert_zigzag(beta, e, r0):
    # zeta(r) = r (r <= r0), 2 r0 - r (r >= r0): Lip 1; just above r0, zeta - r zeta' = 2 r0 ~ 2 r
    e = e / np.linalg.norm(e)
    z = lambda r: r if r <= r0 else 2 * r0 - r
    dz = lambda r: 1.0 if r <= r0 else -1.0
    phi = lambda x: beta * e * z(np.linalg.norm(x))
    def Dphi(x):
        r = np.linalg.norm(x)
        return beta * np.outer(e, dz(r) * x / r)
    return phi, Dphi

# ---------------- graph machinery ----------------
def make(g, dg, phi, Dphi):
    G = lambda y: np.array([y[0], y[1], g(y)])
    a = lambda y: phi(G(y))[:2]
    bfun = lambda y: phi(G(y))[2]
    def Ainv(Y):
        y = Y.copy()
        for _ in range(400):
            yn = Y - a(y)
            if np.linalg.norm(yn - y) <= 1e-16 * max(np.linalg.norm(Y), 1e-300):
                y = yn; break
            y = yn
        return y
    F = lambda Y: (lambda y: g(y) + bfun(y))(Ainv(Y))
    def E_fd(Y, hrel=1e-6):
        h = hrel * np.linalg.norm(Y)
        gr = np.array([(F(Y + h * np.eye(2)[i]) - F(Y - h * np.eye(2)[i])) / (2 * h) for i in range(2)])
        return F(Y) - Y @ gr, gr
    def E_formula(Y, gradF):
        y = Ainv(Y)
        DG = np.vstack([np.eye(2), dg(y)[None, :]])
        w = phi(G(y)) - Dphi(G(y)) @ DG @ y
        n = np.array([-gradF[0], -gradF[1], 1.0])
        return n @ w
    def gradF_chain(Y):
        y = Ainv(Y)
        DG = np.vstack([np.eye(2), dg(y)[None, :]])
        J = Dphi(G(y)) @ DG          # 3x2 : rows (Da; Db)
        M = np.eye(2) + J[:2, :]
        gB = dg(y) + J[2, :]
        return np.linalg.solve(M.T, gB)
    return F, Ainv, E_fd, E_formula, gradF_chain, G

def Cbound(L, beta):
    b1 = beta * np.sqrt(1 + L * L)
    Lam = (L + b1) / (1 - b1)
    return 2 * np.sqrt(1 + L * L) * np.sqrt(1 + Lam * Lam) / (1 - b1), b1, Lam

lines = []
def report(s):
    lines.append(s)

report("Lemma B.2 check: ratio = |E_F(Y')| / (beta |Y'|); C = proved constant; idres = |E_fd - E_identity|/(beta|Y'|);")
report("chain = |grad F (finite differences) - grad F (chain rule)|.  Sample points avoid kinks of g and of the zigzag.\n")

def sample_points(kind, n, rmin, rmax):
    pts = []
    while len(pts) < n:
        r = np.exp(rng.uniform(np.log(rmin), np.log(rmax)))
        t = rng.uniform(0, 2 * np.pi)
        y = r * np.array([np.cos(t), np.sin(t)])
        if kind in ("wedge", "pl") and min(abs(y[0]), abs(y[1]) if kind == "pl" else 1e9) < 0.05 * r:
            continue
        pts.append(y)
    return pts

worst_overall = 0.0
for cname, cmaker in [("wedge", cone_wedge), ("smooth", cone_smooth), ("pl", cone_pl_reentrant)]:
    for Lnom in [0.5, 1.0, 3.0, 10.0]:
        g, dg, L = cmaker(Lnom)
        for beta in [1e-3, 1e-2, 1.0 / (68 * (1 + L * L))]:
            C, b1, Lam = Cbound(L, beta)
            for pname in ["trig", "logper"]:
                if pname == "trig":
                    phi, Dphi = pert_trig(beta)
                else:
                    phi, Dphi = pert_logper(beta, rng.normal(size=3))
                F, Ainv, E_fd, E_formula, gradF_chain, G = make(g, dg, phi, Dphi)
                mr = 0.0; mid = 0.0; mch = 0.0
                for y in sample_points(cname, 60, 1e-6, 1.0):
                    Y = y + phi(G(y))[:2]
                    if cname in ("wedge", "pl"):
                        yy = Ainv(Y)
                        if min(abs(yy[0]), abs(yy[1]) if cname == "pl" else 1e9) < 0.02 * np.linalg.norm(yy):
                            continue
                    E1, gr = E_fd(Y)
                    gc = gradF_chain(Y)
                    E2 = E_formula(Y, gc)
                    nY = np.linalg.norm(Y)
                    mr = max(mr, abs(E1) / (beta * nY))
                    mid = max(mid, abs(E1 - E2) / (beta * nY))
                    mch = max(mch, np.linalg.norm(gr - gc))
                worst_overall = max(worst_overall, mr / C)
                report(f"{cname:6s} L={L:7.3f} beta={beta:.2e} {pname:6s}: max ratio={mr:8.4f}  C={C:9.3f}  "
                       f"ratio/C={mr/C:.3f}  idres={mid:.1e}  chain={mch:.1e}")

report(f"\nmax over random/log-periodic runs of (max ratio)/C = {worst_overall:.3f}  (must be <= 1)\n")

# ---------------- adversarial zigzag: approach the bound ----------------
report("Adversarial radial zigzag on the wedge g = L|y1|, sample y' = (y1, 0), |G(y')| = r0 (1 + 1e-4),")
report("direction e = unperturbed normal (-grad g, 1)/|.|.  Prediction: ratio ~ 2 (1+L^2) (1 - O(beta)), C ~ 2 (1+L^2) (1 + O(beta)).")
for L in [1.0, 3.0, 10.0]:
    g, dg, _ = cone_wedge(L)
    for beta in [1e-4, 1e-3, 1.0 / (68 * (1 + L * L))]:
        C, b1, Lam = Cbound(L, beta)
        y1 = 0.37
        Gn = np.sqrt(1 + L * L) * y1
        r0 = Gn / (1 + 1e-4)
        e = np.array([-L, 0.0, 1.0])
        phi, Dphi = pert_zigzag(beta, e, r0)
        F, Ainv, E_fd, E_formula, gradF_chain, G = make(g, dg, phi, Dphi)
        y = np.array([y1, 0.0])
        Y = y + phi(G(y))[:2]
        E1, gr = E_fd(Y, hrel=1e-8)
        E2 = E_formula(Y, gradF_chain(Y))
        ratio = abs(E1) / (beta * np.linalg.norm(Y))
        report(f"L={L:5.1f} beta={beta:.2e}: ratio={ratio:9.4f}  2(1+L^2)={2*(1+L*L):8.3f}  C={C:9.4f}  "
               f"ratio/C={ratio/C:.4f}  idres={abs(E1-E2)/(beta*np.linalg.norm(Y)):.1e}")

# ---------------- Lemma B.1: Theta(T) = epigraph of F ----------------
report("\nLemma B.1 check: for random x, sign(x_3 - g(x')) == sign(X_3 - F(X')) with X = Theta(x).")
bad = 0; tot = 0
for cname, cmaker in [("wedge", cone_wedge), ("smooth", cone_smooth), ("pl", cone_pl_reentrant)]:
    for Lnom in [1.0, 3.0, 10.0]:
        g, dg, L = cmaker(Lnom)
        beta = 0.9 / (np.sqrt(1 + L * L) * (1 + 2 * L + 2))  # beta(1+Lam) < 1 comfortably
        phi, Dphi = pert_trig(beta)
        F, Ainv, E_fd, E_formula, gradF_chain, G = make(g, dg, phi, Dphi)
        for _ in range(300):
            x = rng.normal(size=3) * np.exp(rng.uniform(-6, 1))
            s0 = np.sign(x[2] - g(x[:2]))
            X = x + phi(x)
            s1 = np.sign(X[2] - F(X[:2]))
            tot += 1
            if s0 != s1 and abs(x[2] - g(x[:2])) > 1e-9 * np.linalg.norm(x):
                bad += 1
report(f"mismatches: {bad} / {tot}")
print("\n".join(lines))
