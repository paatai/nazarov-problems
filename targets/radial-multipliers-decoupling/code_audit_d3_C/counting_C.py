"""Curated by Paata Ivanisvili
Independent checks for Section 4.
(1) Lemma 4.1(b): constant of |z| <= C sigma^-5 max |pi_i(z)| through the determinant, over adversarial (nearly degenerate) quadruples.
(2) Lemma 4.2, Step 3: for P_0 and four approximate light-like contacts, all other common contacts found by a direct search lie near P_0 or near
    P_0 + (H/q(z_1)) z_1 (z_1 as in the text).
(3) Contested directions per point, divided by A^2, for structured sets of about H points in a cube of side H (4 values of H)."""
import numpy as np
rng = np.random.default_rng(3); unit = lambda x: x/np.linalg.norm(x, axis=-1, keepdims=True)
q = lambda z: (z[..., :3]**2).sum(-1) - z[..., 3]**2
def spread(o):
    d = min(np.linalg.norm(o[i]-o[j]) for i in range(3) for j in range(i)); nu = np.cross(o[1]-o[0], o[2]-o[0]); m = np.linalg.norm(nu)
    if m < 1e-14: return 0.
    nu /= m; h = o[0] @ nu; a = o[3] @ nu; return min(d, np.hypot(a-h, np.linalg.norm(o[3]-a*nu) - np.sqrt(max(0, 1-h*h))))
w = np.inf
for _ in range(60000):
    s = 10**rng.uniform(-3, 0); b = unit(rng.normal(size=3)); o = unit(b + s*rng.normal(size=(4, 3)))
    if rng.random() < .5:                                 # fourth point close to the circle through the first three
        nu = unit(np.cross(o[1]-o[0], o[2]-o[0])); h = o[0] @ nu; e = unit(np.cross(nu, rng.normal(size=3)))
        t = h + s**2*rng.normal(); 
        if abs(t) < 1: o[3] = t*nu + np.sqrt(1-t*t)*e
    sg = spread(o)
    if sg > 1e-6: w = min(w, abs(np.linalg.det(np.c_[o, np.ones(4)]))/sg**5)
print("(1) min |det|/sigma^5 =", round(w, 4), " (Lemma 4.1: >= 0.125)")
H = 4000.; tol = 3.; rows = []; trials = found = 0
for _ in range(300):
    o = unit(rng.normal(size=(4, 3)))
    if spread(o) < .25: continue
    t = rng.choice([-1, 1], 4)*rng.uniform(.25, .9, 4)*H
    D = np.c_[-t[:, None]*o*(1 + rng.uniform(-tol, tol, 4)[:, None]/H), t]          # P_0 - P_i'
    M = np.c_[o, np.ones(4)]; z1 = np.linalg.solve(M, H/(2*t)); c2 = H/q(z1)*z1; trials += 1
    # search: start points on a coarse net of [-H,H]^4, Newton iteration for |v|-|t| = random offsets in [-tol,tol]
    z = rng.uniform(-1, 1, size=(400, 4))*H; off = rng.uniform(-tol, tol, size=(400, 4))
    for it in range(40):
        E = z[:, None, :] + D[None]; nv = np.linalg.norm(E[..., :3], axis=-1); f = nv**2 - E[..., 3]**2 - off*2*np.abs(E[..., 3])
        Jm = 2*np.concatenate([E[..., :3], -E[..., 3:]], -1); z = z - np.linalg.solve(Jm + 1e-9*np.eye(4), f[..., None])[..., 0]
    E = z[:, None, :] + D[None]; g = np.abs(np.linalg.norm(E[..., :3], axis=-1) - np.abs(E[..., 3])).max(1)
    s = z[(g < 1.5*tol) & (np.abs(z).max(1) < 2*H)]
    if len(s): found += len(s); rows.append((abs(np.linalg.det(M)), np.minimum(np.linalg.norm(s, axis=1), np.linalg.norm(s - c2, axis=1)).max()))
rows = np.array(rows); print(f"(2) {trials} quadruples, {found} common contacts found (H = {H:.0f}, tolerance {tol}); largest distance from the two predicted points:")
for a, b in ((1, 9), (.5, 1), (.2, .5), (0, .2)):
    m = (rows[:, 0] >= a) & (rows[:, 0] < b)
    if m.any(): print(f"      {a} <= |det| < {b}: {rows[m, 1].max():7.1f}   ({m.sum()} quadruples)")
def fib(m): i = np.arange(m) + .5; ph = np.arccos(1-2*i/m); th = np.pi*(1+5**.5)*i; return np.c_[np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)]
def contested(X, H, sample=60):
    A = H**.5; Th = fib(int(4*np.pi*H)); idx = rng.choice(len(X), min(sample, len(X)), replace=False); c = []
    for p in idx:
        d = X[p] - X; far = np.linalg.norm(d, axis=1) > H/8; d = d[far]; v = np.linalg.norm(d[:, :3], axis=1); d = d[np.abs(v - np.abs(d[:, 3])) < 6]; hit = np.zeros(len(Th), bool)
        for e in d:
            s = Th @ e[:3]; hit |= (np.abs(s + e[3]) < 2) & (np.maximum(e[:3] @ e[:3] - s*s, 0) < (2*A)**2)
        c.append(hit.sum()/len(Th))
    return np.mean(c)
print("(3) mean fraction of contested directions (contacts at distance > H/8):")
for H in (64, 256, 1024):
    n = np.arange(H); W = np.cumsum(rng.normal(size=(H, 2)), 0); walk = np.c_[n, W, n]
    a = 2*np.pi*np.arange(H//2)/(H//2); Rr = H/(4*np.pi)*1.; s = np.linspace(-1, 1, H//2)*H/2; Rr = H/4
    circ = np.r_[np.c_[Rr*np.cos(a), Rr*np.sin(a), 0*a, 0*a], np.c_[0*s, 0*s, s, np.sqrt(Rr**2+s**2)]]
    o = unit(rng.normal(size=(H, 3))); t = rng.uniform(-.5, .5, H)*H; cone = np.c_[t[:, None]*o, np.abs(t)]                      # points on one light cone
    k = int(H**.5); ap = np.c_[rng.uniform(-1, 1, (k, 3))*3, rng.uniform(-1, 1, k)*3]; thick = np.r_[cone[:H-k], ap]
    rnd = rng.uniform(-.5, .5, (H, 4))*H
    print(f"   H={H:5d}: random walk {contested(walk,H):.4f}  circle+hyperbola {contested(circ,H):.4f}  cone+apex cluster {contested(thick,H):.4f}  random {contested(rnd,H):.4f}   (H^-1/2 = {H**-.5:.4f})")
