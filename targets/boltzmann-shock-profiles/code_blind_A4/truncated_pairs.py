# Curated by Paata Ivanisvili
# Sanity checks (Monte Carlo, not part of any proof) for the cut-off of Section 2 of
# blind_reconstruction_A4.md: V_n = {|v| <= n, |xi| >= 1/n}, chi_n = 1 iff v, v_*, v', v'_* in V_n.
# (A) E_sigma[chi_n] >= x_0 - 4/(n|w|), x_0 = min(1,(n^2-A)/B), and x_0 >= 3/5 if |v_*| <= n/2.
# (B) Povzner: E_sigma[chi_n(|v'|^q+|v'_*|^q-|v|^q-|v_*|^q)] / |v|^q for |v_*| <= lam|v|.
# (C) Lemma 2 for a truncated Maxwellian: alpha_n(v)/|v| on the cone |xi| <= |v|/100.
# (D) Step 4 of the proof of Lemma 1: from every point w of the closed half ball two orthogonal
#     directions point into {|p-c|<r, xi>0}.
import numpy as np

rng = np.random.default_rng(1)


def sphere(m):
    z = rng.normal(size=(m, 3))
    return z / np.linalg.norm(z, axis=1)[:, None]


def in_V(v, n):
    return (np.linalg.norm(v, axis=-1) <= n) & (np.abs(v[..., 0]) >= 1.0 / n)


def random_in_V(m, n, radius):
    out = []
    while len(out) < m:
        v = sphere(4 * m) * (radius * rng.random((4 * m, 1)) ** rng.choice([1 / 3, 1.0]))
        out.extend(v[in_V(v, n)])
    return np.array(out[:m])


def pair_statistics(v, vs, n, sig, q=None):
    w = np.linalg.norm(v - vs)
    c = (v + vs) / 2
    vp, vsp = c + w / 2 * sig, c - w / 2 * sig
    chi = in_V(vp, n) & in_V(vsp, n)
    if q is None:
        return w, chi.mean()
    inc = np.linalg.norm(vp, axis=1) ** q + np.linalg.norm(vsp, axis=1) ** q
    inc -= np.linalg.norm(v) ** q + np.linalg.norm(vs) ** q
    return w, (chi * inc).mean()


sig = sphere(200000)
noise = 4 / np.sqrt(len(sig))

print("(A) min of E[chi] - (x0 - 4/(n|w|)) and min of x0 for |v_*| <= n/2; allowed noise", round(noise, 4))
for n in (5.0, 20.0, 100.0):
    worst, x0min, low = 9.0, 9.0, 9.0
    for _ in range(400):
        v = random_in_V(1, n, n)[0]
        vs = random_in_V(1, n, n * rng.choice([1.0, 0.5, 0.1]))[0]
        w, e = pair_statistics(v, vs, n, sig)
        A = (v @ v + vs @ vs) / 2
        B = np.linalg.norm(v + vs) * w / 2
        x0 = min(1.0, (n * n - A) / B)
        worst = min(worst, e - (x0 - 4 / (n * w)))
        if np.linalg.norm(vs) <= n / 2:
            x0min = min(x0min, x0)
            if w >= 40 / n:
                low = min(low, e)
    text = f"{low:.4f}" if low < 9 else "no such pair (40/n is too large)"
    print(f"  n={n:6.1f}  min diff {worst:+.4f}   min x0 {x0min:.4f}   min E[chi] for |w|>=40/n: {text}")

print("(B) max over sampled pairs of E[chi*increment]/|v|^q for |v|>=1, |v_*|<=lam|v|")
for q in (2.5, 3.0):
    for lam in (0.02, 0.1):
        for n in (50.0, 200.0):
            worst = -9.0
            for _ in range(300):
                v = random_in_V(1, n, n * rng.choice([1.0, 0.2, 0.05]))[0]
                if np.linalg.norm(v) < 1:
                    continue
                vs = random_in_V(1, n, max(lam * np.linalg.norm(v), 2 / n))[0]
                if np.linalg.norm(vs) > lam * np.linalg.norm(v):
                    continue
                _, e = pair_statistics(v, vs, n, sig, q)
                worst = max(worst, e / np.linalg.norm(v) ** q)
            print(f"  q={q}  lam={lam}  n={n:5.0f}  max {worst:+.4f}   (untruncated, lam=0: {-(q-2)/(q+2):+.4f})")

print("(C) min of alpha_n(v)/|v| over |xi|<=|v|/100 for a truncated Maxwellian with u=2, T")
for n, T in ((15.0, 1.0), (15.0, 10.0), (40.0, 1.0), (40.0, 40.0)):
    vs = np.array([2.0, 0, 0]) + np.sqrt(T) * rng.normal(size=(4000, 3))
    vs = vs[in_V(vs, n)]
    s2 = sphere(4000)
    worst = 9.0
    for _ in range(150):
        length = n * rng.choice([1.0, 0.999, 0.9, 0.3, 100 / n**2 * 1.01])
        length = max(length, 100 / n * 1.0001)
        if length > n:
            continue
        xi = max(1 / n, length / 100 * rng.random())
        phi = 2 * np.pi * rng.random()
        perp = np.sqrt(length**2 - xi**2)
        v = np.array([xi * rng.choice([-1, 1]), perp * np.cos(phi), perp * np.sin(phi)])
        ww = np.linalg.norm(v - vs, axis=1)
        c = (v + vs) / 2
        vp, vsp = c + ww[:, None] / 2 * s2[: len(vs)], c - ww[:, None] / 2 * s2[: len(vs)]
        alpha = (ww * (in_V(vp, n) & in_V(vsp, n))).mean()
        worst = min(worst, alpha / length)
    print(f"  n={n:5.0f}  T={T:4.0f}  min {worst:.3f}")

print("(D) smallest inner product of e, e' with the inner normal and with e_1 (must be > 0)")
worst, orth = 9.0, 0.0
for _ in range(100000):
    c = np.array([rng.random() * 3 + 1e-3, rng.normal(), rng.normal()])
    r = 0.1 + 5 * rng.random()
    w = c + r * sphere(1)[0]
    if w[0] < 0:
        t = c[0] / (c[0] - w[0])
        w = c + t * (w - c)
        r = np.linalg.norm(w - c)
        w[0] = 0.0
    nu = (c - w) / np.linalg.norm(c - w)
    e1 = np.array([1.0, 0, 0])
    if w[0] > 0:
        b, e1 = nu, nu
    else:
        b = nu + e1
        b /= np.linalg.norm(b)
    h = np.cross(nu, e1)
    if np.linalg.norm(h) < 1e-9:
        h = np.cross(nu, sphere(1)[0])
    h /= np.linalg.norm(h)
    e, f = (b + h) / np.sqrt(2), (b - h) / np.sqrt(2)
    worst = min(worst, e @ nu, f @ nu, e @ e1, f @ e1)
    orth = max(orth, abs(e @ f))
print(f"  min {worst:.4f}, max |e.e'| {orth:.1e}")
