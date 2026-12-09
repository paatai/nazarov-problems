"""Hostile audit C: independent checks of the algebraic identities of constructor_C.md.

1. Lemma 1.1(d): (|y|^2 Lap v)(Phi) = D^2 u + D u + Lap_S u,  |grad v|^2(Phi) = e^{-2t}((Du)^2 + |grad_S u|^2),
   and D^2 w - B w = e^{t/2} (|y|^2 Lap v)(Phi) for w = e^{t/2} u, with Phi(t, w) = e^t R_{beta t} w, D = d_t - beta d_phi.
   Checked symbolically-numerically (sympy, 30 digits) for a non-harmonic test function v.
2. Lemma 4.5(c): 1 + tau^2 = (1 + u^2) a_frak, the Cauchy-Schwarz sup identity, and the q-form used by certify_gauge.py
   (chart formula) against the orthonormal-frame formula, at random points.
3. Lemma 4.3: log|(1+z) e^{-z+z^2/2}| <= 9 |z|^q for 2 <= q <= 3 (grid search for the worst ratio).
4. Theorem S(a): l_mu(phi,phi) = (mu - z+)(mu - z-) for a random finite-dimensional skew J (sanity check of the algebra).
5. Prop. P: oscillation range of N from the reported eigen-data (P1: mu = 3.4047 + 0.6412i, |int phi^2| = 0.615).
"""
import numpy as np
import sympy as sp

rng = np.random.default_rng(1)

# ---------- 1. conjugation ----------
t, th, ph, beta = sp.symbols("t theta phi beta", real=True)
y1, y2, y3 = sp.symbols("y1 y2 y3", real=True)
v = y1 ** 3 * y2 + sp.exp(y3 / 2) * y1 + y2 ** 2 * y3 ** 2 + sp.sin(y1 + 2 * y3)  # not harmonic
lap_v = sum(sp.diff(v, s, 2) for s in (y1, y2, y3))
grad2_v = sum(sp.diff(v, s) ** 2 for s in (y1, y2, y3))
Phi = (sp.exp(t) * sp.sin(th) * sp.cos(ph + beta * t), sp.exp(t) * sp.sin(th) * sp.sin(ph + beta * t), sp.exp(t) * sp.cos(th))
sub = dict(zip((y1, y2, y3), Phi))
u = v.subs(sub)
D = lambda f: sp.diff(f, t) - beta * sp.diff(f, ph)
lapS = lambda f: sp.diff(sp.sin(th) * sp.diff(f, th), th) / sp.sin(th) + sp.diff(f, ph, 2) / sp.sin(th) ** 2
gradS2 = lambda f: sp.diff(f, th) ** 2 + sp.diff(f, ph) ** 2 / sp.sin(th) ** 2
lhs1 = (sp.exp(2 * t) * lap_v).subs(sub)
rhs1 = D(D(u)) + D(u) + lapS(u)
lhs2 = grad2_v.subs(sub)
rhs2 = sp.exp(-2 * t) * (D(u) ** 2 + gradS2(u))
w = sp.exp(t / 2) * u
lhs3 = D(D(w)) - (-lapS(w) + w / 4)
rhs3 = sp.exp(t / 2) * lhs1
err = [0.0, 0.0, 0.0]
for _ in range(20):
    vals = {t: sp.Float(rng.uniform(-1, 0.5), 30), th: sp.Float(rng.uniform(0.2, 2.9), 30),
            ph: sp.Float(rng.uniform(0, 6.28), 30), beta: sp.Float(rng.uniform(-2, 2), 30)}
    for k, (a, b) in enumerate([(lhs1, rhs1), (lhs2, rhs2), (lhs3, rhs3)]):
        A, B = a.evalf(30, subs=vals), b.evalf(30, subs=vals)
        err[k] = max(err[k], float(abs(A - B) / (1 + abs(A))))
print("1. Lemma 1.1(d) at 20 random points (relative errors, 30-digit arithmetic):")
print(f"   |y|^2 Lap v = D^2u + Du + Lap_S u: {err[0]:.1e};  |grad v|^2 = e^-2t((Du)^2+|grad_S u|^2): {err[1]:.1e};"
      f"  D^2w - Bw = e^(t/2)|y|^2 Lap v: {err[2]:.1e}")

# ---------- 2. gauge identities ----------
worst = [0.0, 0.0, 0.0, 0.0]
for _ in range(200000):
    x = rng.uniform(0, 1)
    b = rng.uniform(-3, 3)
    p1, p2 = rng.normal(0, 2, 2)
    u_ = b * x
    a_ = 1 - u_ * p1
    afr = a_ ** 2 + p1 ** 2 + p2 ** 2
    tau2_frame = (u_ - (1 + u_ ** 2) * p1) ** 2 + (1 + u_ ** 2) * p2 ** 2
    worst[0] = max(worst[0], abs((1 + tau2_frame) - (1 + u_ ** 2) * afr) / (1 + tau2_frame))
    V = np.array([a_ * u_ - p1, -p2])  # V = a beta X - grad g, X = x e1
    lhs = V[0] ** 2 / (1 + u_ ** 2) + V[1] ** 2
    rhs = afr * tau2_frame / (1 + tau2_frame)
    worst[1] = max(worst[1], abs(lhs - rhs) / (1 + abs(rhs)))
    # random xi: |V.xi|^2 <= tau^2/(1+tau^2) a (|xi|^2 + u^2 xi1^2)
    xi = rng.normal(size=2)
    worst[2] = max(worst[2], (V @ xi) ** 2 - rhs * ((1 + u_ ** 2) * xi[0] ** 2 + xi[1] ** 2))
# chart (stereographic) q-form of certify_gauge.py vs the frame formula
for _ in range(200000):
    z = rng.uniform(-1.3, 1.3, 2)
    r2 = z @ z
    if r2 < 1e-6:
        continue
    b = rng.uniform(0.5, 1.5)
    G = rng.normal(0, 2, 2)  # chart components of dg
    lam = 2 / (1 + r2)
    Xe = np.array([-z[1], z[0]])
    x = lam * np.sqrt(r2)  # |X|
    e1 = Xe / (lam * np.sqrt(r2))  # unit (round metric) vector along X, chart components
    e2 = (z / np.sqrt(r2)) / lam  # unit radial vector
    p1, p2 = G @ e1, G @ e2
    u_ = b * x
    tau2_frame = (u_ - (1 + u_ ** 2) * p1) ** 2 + (1 + u_ ** 2) * p2 ** 2
    x2 = 4 * r2 / (1 + r2) ** 2
    f = 4 / ((1 + r2) ** 2 + 4 * b ** 2 * r2)
    q = G - b * f * Xe
    tau2_chart = (1 + b ** 2 * x2) * ((q @ q) * (1 + r2) ** 2 / 4 + b ** 2 * (q @ Xe) ** 2)
    # direct Lemma 4.5(c) form: tan^2 = (1+b^2|X|^2)((1 - b X.grad g)^2 + |grad g|^2) - 1
    Xg = G @ Xe
    gg = (G @ G) / lam ** 2
    tau2_direct = (1 + b ** 2 * x2) * ((1 - b * Xg) ** 2 + gg) - 1
    worst[3] = max(worst[3], abs(tau2_chart - tau2_frame) / (1 + tau2_frame), abs(tau2_direct - tau2_frame) / (1 + tau2_frame))
print("2. Lemma 4.5(c) identities, 2e5 random samples each:")
print(f"   1+tau^2 = (1+u^2) a: {worst[0]:.1e};  sup_xi identity: {worst[1]:.1e};  max(|V.xi|^2 - bound) = {worst[2]:.1e} (<= 0 required);")
print(f"   chart q-form (certify_gauge.py) and direct form vs frame form: {worst[3]:.1e}")

# ---------- 3. scalar inequality of Lemma 4.3 ----------
best = {}
rr = np.concatenate([np.linspace(1e-3, 0.5, 400), np.linspace(0.5, 60, 4000)])
aa = np.linspace(-np.pi, np.pi, 721)
Z = rr[:, None] * np.exp(1j * aa[None, :])
val = np.log(np.abs(1 + Z) + 1e-300) + np.real(-Z + Z ** 2 / 2)
for q in (2.0, 2.01, 2.25, 2.5, 2.75, 3.0):
    best[q] = (val / np.abs(Z) ** q).max()
print("3. Lemma 4.3: max over |z| in [1e-3, 60] of log|(1+z)exp(-z+z^2/2)| / |z|^q:",
      ", ".join(f"q={q}: {m:.4f}" for q, m in best.items()), "(must be <= 9)")

# ---------- 4. Theorem S(a) on a random matrix model ----------
n = 40
Mx = rng.normal(size=(n, n))
Jm = Mx - Mx.T  # real skew
Sx = rng.normal(size=(n, n))
Bm = Sx @ Sx.T + np.eye(n)  # SPD (plays B)
bt = 1.3
e_max = 0.0
for _ in range(1000):
    phi = rng.normal(size=n) + 1j * rng.normal(size=n)
    phi /= np.linalg.norm(phi)
    mu = rng.normal() + 1j * rng.normal()
    lhs = (mu ** 2 * (phi.conj() @ phi) - 2 * bt * mu * (phi.conj() @ (Jm @ phi))
           - bt ** 2 * ((Jm @ phi).conj() @ (Jm @ phi)) - phi.conj() @ (Bm @ phi))
    kappa = (-1j * (phi.conj() @ (Jm @ phi))).real
    j2 = np.linalg.norm(Jm @ phi) ** 2
    bb = (phi.conj() @ (Bm @ phi)).real
    rho = np.sqrt(bb + bt ** 2 * (j2 - kappa ** 2))
    zp, zm = 1j * bt * kappa + rho, 1j * bt * kappa - rho
    e_max = max(e_max, abs(lhs - (mu - zp) * (mu - zm)) / (1 + abs(lhs)))
print(f"4. Theorem S(a) factorization on a 40-dim model (inner product <Jphi,phi> = phi^* J phi): max rel. error {e_max:.1e}")

# ---------- 5. Prop. P oscillation from reported data ----------
for name, a, nu, c in [("P1 beta=0.8", 3.4047, 0.6412, 0.615), ("P2", 2.6253, 0.7461, 0.132), ("P5", 5.0377, 1.0726, 0.380)]:
    A = 1 / (2 + 2 * a)
    C = c / abs(2 + 2 * (a + 1j * nu))
    s = np.linspace(0, 2 * np.pi, 200001)
    N = (2 + 2 * a) * np.log(2) + np.log((A + C * np.cos(s + 2 * nu * np.log(2))) / (A + C * np.cos(s)))
    print(f"5. Prop. P, {name}: N in [{N.min():.3f}, {N.max():.3f}] (mean value (2+2a)log2 = {(2 + 2 * a) * np.log(2):.3f})")
