"""Curated by Paata Ivanisvili
Numerical checks of elementary identities and lemmas (not used in the proofs)."""
import numpy as np
rng = np.random.default_rng(11)
unit = lambda x: x / np.linalg.norm(x, axis=-1, keepdims=True)
q = lambda x: np.sum(x[..., :3] ** 2, -1) - x[..., 3] ** 2
# Lemma 4.1(b): |det(omega_i,1)| >= sigma^5/8 for sigma-spread quadruples
worst = np.inf
for _ in range(200000):
    base = unit(rng.normal(size=3)); sc = 10 ** rng.uniform(-2, 0)
    o = unit(base + sc * rng.normal(size=(4, 3)))
    d = min(np.linalg.norm(o[0]-o[1]), np.linalg.norm(o[0]-o[2]), np.linalg.norm(o[1]-o[2]))
    nu = np.cross(o[1]-o[0], o[2]-o[0]); nn = np.linalg.norm(nu)
    if nn < 1e-12: continue
    nu /= nn; h = o[0] @ nu; a = o[3] @ nu; rho = np.sqrt(max(0, 1-h*h)); pr = o[3] - a*nu; l = np.linalg.norm(pr)
    dc = np.hypot(a-h, l-rho); s = min(d, dc)
    if s > 0: worst = min(worst, abs(np.linalg.det(np.c_[o, np.ones(4)])) / s**5)
print("min |det|/sigma^5 =", round(float(worst), 4), "(lemma: >= 0.125)")
# Lemma 4.2 Step 3: four light-like contacts have exactly one further common light-like neighbour
bad = 0
for _ in range(5000):
    H = 1e3; t = rng.choice([-1, 1], 4) * rng.uniform(.3, 1, 4) * H; om = unit(rng.normal(size=(4, 3)))
    M = np.c_[om, np.ones(4)]
    if abs(np.linalg.det(M)) < .02: continue
    D = np.c_[-t[:, None] * om, t]                    # P0 - P'_i
    w = np.linalg.solve(M, H / (2 * t)); de = H / q(w) * w
    bad = max(bad, np.max(np.abs(q(de + D))) / (1 + de @ de))
print("second solution: relative defect", f"{bad:.1e}")
# (5.4): rho pi_omega(P-P*) = <(rho,w),u> + q
err = 0
for _ in range(2000):
    A = 10 ** rng.uniform(1, 3); th = unit(rng.normal(size=3)); z = 1e4 * rng.normal(size=3); t = 1e4 * rng.normal(); rho = rng.uniform(.5, 2)
    x = rng.normal(size=3); x -= (x @ th) * th; x *= rng.uniform(0, 2) / A / np.linalg.norm(x)
    o = np.sqrt(1 - x @ x) * th + x; w = A * rho * x; zt = z - (z @ th) * th
    err = max(err, abs(rho * (t + z @ o) - (rho * (t + z @ th) + w @ zt / A + rho * (z @ th) * (o @ th - 1))) / 1e4)
print("phase identity: relative error", f"{err:.1e}")
# Lemma 3.2(b): scalar products of half-wave packets near and far from tangency (chi smooth, exact formula)
rho = np.linspace(0.5, 1.5, 4001)[1:-1]; dr = rho[1] - rho[0]; chi2 = np.exp(-2 / (1 - (2 * (rho - 1)) ** 2) + 2)
for D0 in (0, 2, 5, 10, 20, 40):
    r, rp = 50., 3000.; d = rp - r - D0
    G = r * rp * np.sum(chi2 * np.exp(-2j*np.pi*rho*(r-rp)) * 2 * np.sin(2*np.pi*rho*d) / (rho*d)) * dr
    print(f"  Delta={D0:3d}  |G|/r = {abs(G)/r:.3e}")
