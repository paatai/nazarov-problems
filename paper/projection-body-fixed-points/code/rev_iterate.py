"""Global behaviour of the normalised Pi-iteration on zonoids of revolution (evidence only).
Starting bodies: mixtures t*ball + (1-t)*cylinder, ball + small disc, ball + small segment, random smooth zonoids,
and near-cylinder bodies.  After each normalised step (h(e1)=h(e3)=1) we record
  dev  = max_psi |h(psi) - 1|      (distance to the unit ball; 0 iff ellipsoid of revolution)
  sing = (A + B) / total mass      (relative singular part: pole atom + equator mass)
Output: rev_iterate.json"""
import numpy as np, json
from rev_zonoid import RevGrid, ball_measure

def kern(psi, th):
    a = np.abs(np.cos(psi)[:, None] * np.cos(th)[None, :])
    b = np.sin(psi)[:, None] * np.sin(th)[None, :]
    with np.errstate(invalid='ignore', divide='ignore'):
        inner = (2 / np.pi) * (np.sqrt(np.clip(b * b - a * a, 0, None)) + a * np.arcsin(np.clip(a / np.where(b > 0, b, 1), -1, 1)))
    return np.where(a >= b, a, inner)

def hfun(G, A, B, m, psi):
    return A * np.abs(np.cos(psi)) + (2 / np.pi) * B * np.sin(psi) + kern(psi, G.th) @ m

G = RevGrid(N=120, Nphi=384, sub=1)
psi = np.linspace(0, np.pi / 2, 91)
rng = np.random.default_rng(1)
_, _, mball = ball_measure(G)
starts = {}
for t in [0.02, 0.1, 0.3, 0.6, 0.9]:
    starts[f"mix_t{t}"] = ((1 - t) * 1.0, (1 - t) * np.pi / 2, t * mball)
starts["ball+0.3disc"] = (0.0, 0.3 * np.pi / 2, mball)
starts["ball+0.3seg"] = (0.3, 0.0, mball)
starts["cyl+1e-3ball"] = (1.0, np.pi / 2, 1e-3 * mball)
for j in range(3):
    w = np.exp(rng.normal(size=G.N).cumsum() * 0.3); w = np.convolve(w, np.ones(9) / 9, mode='same')
    starts[f"random{j}"] = (0.0, 0.0, w / w.sum())
# prolate / oblate non-ellipsoidal shapes: densities concentrated near pole / equator
starts["spindle"] = (0.0, 0.0, np.exp(-((G.th) / 0.3) ** 2) * G.edges[1])
starts["lens"] = (0.0, 0.0, np.exp(-((np.pi / 2 - G.th) / 0.3) ** 2) * G.edges[1])
out = {}
for name, (A, B, m) in starts.items():
    rec = []
    h1, h3 = G.h_e1_e3(A, B, m)
    A, B, m = G.apply_T(A, B, m, 1 / h1, 1 / h3)
    for it in range(40):
        A, B, m, ab = G.normalised_step(A, B, m)
        h = hfun(G, A, B, m, psi)
        tot = A + B + m.sum()
        rec.append(dict(it=it + 1, dev=float(np.max(np.abs(h - 1))), sing=float((A + B) / tot), a=float(ab[0]), b=float(ab[1])))
    out[name] = rec
    print(f"{name:14s}", " ".join(f"{r['dev']:.2e}/{r['sing']:.1e}" for r in rec[::5]))
json.dump(out, open("rev_iterate.json", "w"), indent=0)
