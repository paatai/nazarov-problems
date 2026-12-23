# Curated by Paata Ivanisvili
# Independent test of Lemma 1 (exact solid angles, no sampling).
# For z in Z the set Omega_z = {w : T_z(w) < oo, y in B_z(w)} is, for y in the interior of conv(Z), the polyhedral cone
#   { w : w.(y-z) > 0,  w.v_{z'} < 0 for all z' in Z\{z} },   v_{z'} = |y-z|^2 (z'-z) - |z'-z|^2 (y-z)
# (tau_0(w) < |z'-z|^2/(2 w.(z'-z)) whenever w.(z'-z) > 0; if w.(z'-z) <= 0 the inequality holds automatically).
# n = 2: the cone is an arc, its length is computed from the finitely many end points; n = 3: the solid angle of the
# spherical polygon is computed by Girard's formula after clipping. The definition of Omega_z is also checked at random directions.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def halfspaces(Z, i, y):
    z = Z[i]; e = y - z; d2 = e @ e
    N = [-e]                                   # condition N.w < 0
    for j in range(len(Z)):
        if j != i:
            u = Z[j] - z; N.append(d2 * u - (u @ u) * e)
    return np.array(N)

def arc(N):                                    # n = 2: measure of {w: N w < 0} / (2 pi)
    lo, hi = -np.pi / 2, np.pi / 2             # relative to the direction -N[0]
    c = -N[0] / np.linalg.norm(N[0]); a0 = np.arctan2(c[1], c[0])
    for v in N[1:]:
        m = -v; a = np.arctan2(m[1], m[0]) - a0; a = (a + np.pi) % (2 * np.pi) - np.pi
        lo, hi = max(lo, a - np.pi / 2), min(hi, a + np.pi / 2)
        if hi <= lo: return 0.0
    return (hi - lo) / (2 * np.pi)

def clip(poly, v):                             # clip a spherical polygon (list of unit vectors) with {w: v.w <= 0}
    out = []; m = len(poly)
    for k in range(m):
        a, b = poly[k], poly[(k + 1) % m]; sa, sb = v @ a, v @ b
        if sa <= 0: out.append(a)
        if (sa < 0 < sb) or (sb < 0 < sa):
            c = a * (sb / (sb - sa)) - b * (sa / (sb - sa)); c = c / np.linalg.norm(c); out.append(c)
    return out

def area(poly):
    m = len(poly)
    if m < 3: return 0.0
    tot = 0.0; a = poly[0]                     # sum of signed solid angles of triangles (Van Oosterom-Strackee)
    for k in range(1, m - 1):
        b, c = poly[k], poly[k + 1]
        num = a @ np.cross(b, c); den = 1 + a @ b + b @ c + c @ a
        tot += 2 * np.arctan2(num, den)
    return abs(tot)

def cone3(N):
    c = -N[0] / np.linalg.norm(N[0]); t = np.array([1.0, 0, 0]) if abs(c[0]) < .9 else np.array([0, 1.0, 0])
    u = np.cross(c, t); u /= np.linalg.norm(u); w = np.cross(c, u)
    poly = [np.cos(a) * u + np.sin(a) * w for a in np.arange(8) * np.pi / 4]     # the great circle bounding the half-sphere
    # start with the half-sphere cut into 4 spherical quadrants to keep all sides shorter than pi
    tot = 0.0
    for q in range(4):
        P = [c, np.cos(q * np.pi / 2) * u + np.sin(q * np.pi / 2) * w, np.cos((q + 1) * np.pi / 2) * u + np.sin((q + 1) * np.pi / 2) * w]
        for v in N[1:]:
            P = clip(P, v / np.linalg.norm(v))
            if len(P) < 3: break
        tot += area(P) if len(P) >= 3 else 0.0
    return tot / (4 * np.pi)

def in_ball(Z, i, y, w):                       # the definition itself
    z = Z[i]; T = np.inf
    for j in range(len(Z)):
        if j != i:
            u = Z[j] - z; s = w @ u
            if s > 0: T = min(T, (u @ u) / (2 * s))
    return T < np.inf and np.linalg.norm(z + T * w - y) < T

worst = {2: 0.0, 3: 0.0}; mism = 0; tests = 0
for n in (2, 3):
    for trial in range(400 if n == 2 else 200):
        m = int(rng.integers(n + 1, 40))
        kind = trial % 4
        if kind == 0: Z = rng.normal(size=(m, n))
        elif kind == 1:
            Z = rng.normal(size=(m, n)); Z /= np.linalg.norm(Z, axis=1)[:, None]; Z *= 1 + 1e-3 * rng.normal(size=(m, 1))
        elif kind == 2: Z = rng.integers(-3, 4, size=(m, n)).astype(float) + 1e-7 * rng.normal(size=(m, n))
        else: Z = rng.normal(size=(m, n)) * np.array([1, .02] + [1] * (n - 2))
        Z = np.unique(Z, axis=0)
        lam = rng.dirichlet(np.ones(len(Z)) * rng.choice([.1, 1, 5])); y = lam @ Z
        if np.min(np.linalg.norm(Z - y, axis=1)) < 1e-9: continue
        s = 0.0
        for i in range(len(Z)):
            N = halfspaces(Z, i, y); s += arc(N) if n == 2 else cone3(N)
        worst[n] = max(worst[n], abs(s - 1))
        for _ in range(20):                    # cone description versus the definition
            i = int(rng.integers(len(Z))); w = rng.normal(size=n); w /= np.linalg.norm(w)
            N = halfspaces(Z, i, y); val = (N @ w).max()
            if abs(val) > 1e-9:
                tests += 1; mism += (val < 0) != in_ball(Z, i, y, w)
    print("n = %d: largest |sum - 1| = %.2e" % (n, worst[n]), flush=True)
print("cone description against the definition of Omega_z: %d directions, %d mismatches" % (tests, mism))
