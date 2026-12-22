# Curated by Paata Ivanisvili
"""Test of Lemma 4.1 of constructor_A6.md (the count along a path u_t = (1-t)u_0 + t u_1).

u_0, u_1: random trigonometric sums minus a level.  Domains: open square and open disc in the plane, open cube in space.
All events are found by Newton's method from many starting points: interior events (u_t = 0, grad u_t = 0), boundary events
(tangential gradient on the faces / on the circle), and also the points that the lemma claims to be harmless: tangencies to the
edges of the cube (d = 3) and passages of the zero set through a corner.  Between two consecutive times the count has to be
constant; at each time the jump is compared with the rule of the lemma:
   maximum: sgn(d_t u) for LS and ES;   minimum: |j| = 1 for LS, 0 for ES;   saddles and boundary events: |j| <= 1;
   edges and corners: 0.
Counts: d = 2: closed contour lines (contourpy) contained in the domain; d = 3: labelled components on a grid; the number of
components of {u=0} is the number of adjacent pairs of components of {u>0} (6-neighbours) and {u<0} (26-neighbours).
"""
import sys
import numpy as np
import contourpy
from scipy import ndimage

rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
kind = sys.argv[1]            # square | disc | cube
nsamples = int(sys.argv[3]) if len(sys.argv) > 3 else 6
d = 3 if kind == "cube" else 2
A = 2.6 if d == 3 else 4.5    # half side / radius


class Trig:
    def __init__(self, m, level):
        v = rng.normal(size=(m, d))
        self.xi = v / np.linalg.norm(v, axis=1)[:, None] * rng.uniform(0.6, 1.8, m)[:, None] * (1.0 if d == 3 else 1.5)
        self.a = rng.normal(size=m) / np.sqrt(m) * np.sqrt(2)
        self.ph = rng.uniform(0, 2 * np.pi, m)
        self.level = level

    def jet(self, x):
        th = x @ self.xi.T + self.ph
        c, s = np.cos(th) * self.a, np.sin(th) * self.a
        return c.sum(1) - self.level, -s @ self.xi, -np.einsum("nm,mi,mj->nij", c, self.xi, self.xi)

    def grid(self, axes):
        out = 0
        for a, xi, ph in zip(self.a, self.xi, self.ph):
            e = np.exp(1j * ph) * a
            f = [np.exp(1j * xi[i] * axes[i]) for i in range(d)]
            out = out + (e * (f[0][:, None] * f[1][None, :] if d == 2 else
                              f[0][:, None, None] * f[1][None, :, None] * f[2][None, None, :])).real
        return out - self.level


def solve(F, z, box, it=40):
    """vectorized Newton; F returns (values, jacobian); keeps converged points inside box, removes duplicates"""
    with np.errstate(all="ignore"):
        for _ in range(it):
            f, J = F(z)
            J = J + 1e-13 * np.eye(J.shape[-1])
            step = np.linalg.solve(J, f[..., None])[..., 0]
            nrm = np.linalg.norm(step, axis=1, keepdims=True)
            z = z - step * np.minimum(1, 0.5 / np.maximum(nrm, 1e-300))
            z = np.where(np.isfinite(z) & (np.abs(z) < 1e3), z, 1e3)
        f, _ = F(z)
    ok = (np.abs(f).max(1) < 1e-10) & np.all((z >= box[0] - 1e-9) & (z <= box[1] + 1e-9), axis=1)
    out = []
    for p in z[ok]:
        if not any(np.linalg.norm(p - q) < 1e-6 for q in out):
            out.append(p)
    return out


def starts(box, n):
    g = np.meshgrid(*[np.linspace(a, b, k) for a, b, k in zip(box[0], box[1], n)], indexing="ij")
    return np.stack([x.ravel() for x in g], 1)


def events(u0, u1):
    """list of (t, type, x, info)"""
    ev = []

    def mix(t, x):
        f0, g0, h0 = u0.jet(x)
        f1, g1, h1 = u1.jet(x)
        T = t[:, None]
        return (1 - t) * f0 + t * f1, (1 - T) * g0 + T * g1, (1 - T[..., None]) * h0 + T[..., None] * h1, f1 - f0, g1 - g0

    # faces: (free coordinates, fixed values); the interior is the face with all coordinates free
    import itertools
    faces = []
    if kind == "disc":
        faces.append((list(range(d)), {}))
    else:
        for k in range(d, -1, -1):
            for free in itertools.combinations(range(d), k):
                fixed = [i for i in range(d) if i not in free]
                for vals in itertools.product([-A, A], repeat=len(fixed)):
                    faces.append((list(free), dict(zip(fixed, vals))))
    for free, fixed in faces:
        k = len(free)

        def F(z):
            x = np.empty((len(z), d))
            for i, v in fixed.items():
                x[:, i] = v
            for j, i in enumerate(free):
                x[:, i] = z[:, 1 + j]
            f, g, h, ft, gt = mix(z[:, 0], x)
            val = np.concatenate([f[:, None], g[:, free]], 1)
            J = np.empty((len(z), k + 1, k + 1))
            J[:, 0, 0] = ft
            J[:, 0, 1:] = g[:, free]
            J[:, 1:, 0] = gt[:, free]
            J[:, 1:, 1:] = h[np.ix_(range(len(z)), free, free)]
            return val, J
        box = np.array([[0.0] + [-A] * k, [1.0] + [A] * k])
        n = {3: [7, 13, 13, 13], 2: [9, 31, 31] if d == 2 else [9, 17, 17], 1: [15, 60], 0: [3]}[k]
        for z in solve(F, starts(box, n), box):
            x = np.empty(d)
            for i, v in fixed.items():
                x[i] = v
            x[free] = z[1:]
            if kind == "disc" and np.linalg.norm(x) > A:
                continue
            _, _, h, ft, _ = mix(z[:1], x[None])
            if k == d:
                idx = int((np.linalg.eigvalsh(h[0]) < 0).sum())
                ev.append((z[0], "max" if idx == d else "min" if idx == 0 else "sad%d" % idx, x, np.sign(ft[0])))
            else:
                ev.append((z[0], {d - 1: "face", d - 2: "edge" if d == 3 else "corner"}.get(k, "corner"), x, 0))
    if kind == "disc":
        def F(z):
            t, th = z[:, 0], z[:, 1]
            x = A * np.stack([np.cos(th), np.sin(th)], 1)
            e = np.stack([-np.sin(th), np.cos(th)], 1)
            f, g, h, ft, gt = mix(t, x)
            val = np.stack([f, (g * e).sum(1)], 1)
            J = np.empty((len(z), 2, 2))
            J[:, 0, 0] = ft
            J[:, 0, 1] = A * (g * e).sum(1)
            J[:, 1, 0] = (gt * e).sum(1)
            J[:, 1, 1] = A * np.einsum("ni,nij,nj->n", e, h, e) - (g * x).sum(1) / A
            return val, J
        box = np.array([[0.0, 0.0], [1.0, 2 * np.pi]])
        for z in solve(F, starts(box, [15, 160]), box):
            ev.append((z[0], "face", A * np.array([np.cos(z[1]), np.sin(z[1])]), 0))
    return sorted(ev, key=lambda e: e[0])


def count2(U, ax):
    ls = es = 0
    for c in contourpy.contour_generator(ax, ax, U.T).lines(0.0):
        if np.linalg.norm(c[0] - c[-1]) > 1e-12:
            continue
        if kind == "disc" and np.max(np.linalg.norm(c, axis=1)) >= A:
            continue
        ls += 1
        area = 0.5 * np.sum(c[:-1, 0] * c[1:, 1] - c[1:, 0] * c[:-1, 1])
        es += area > 0          # contourpy: higher values on the left, so anticlockwise = maximum side inside
    return ls, es


def count3(U):
    pos = U > 0
    lp, npos = ndimage.label(pos)
    ln, nneg = ndimage.label(~pos, structure=np.ones((3, 3, 3)))
    bd = np.zeros(U.shape, bool)
    for i in range(3):
        s = [slice(None)] * 3
        for e in (0, -1):
            s[i] = e
            bd[tuple(s)] = True
    es = npos - len(np.setdiff1d(np.unique(lp[bd]), [0]))
    pairs, bpairs = [], []
    M = nneg + 1
    for i in range(3):
        a, b = [slice(None)] * 3, [slice(None)] * 3
        a[i], b[i] = slice(0, -1), slice(1, None)
        a, b = tuple(a), tuple(b)
        for p, q in ((a, b), (b, a)):
            m = pos[p] & ~pos[q]
            code = lp[p][m].astype(np.int64) * M + ln[q][m]
            pairs.append(np.unique(code))
            bpairs.append(np.unique(code[(bd[p] & bd[q])[m]]))
    pairs, bpairs = np.unique(np.concatenate(pairs)), np.unique(np.concatenate(bpairs))
    return len(pairs) - len(bpairs), es


stats, bad, skipped = {}, [], 0
for smp in range(nsamples):
    lev = rng.choice([0.0, 0.5, 1.0])
    u0, u1 = Trig(24, lev), Trig(24, lev)
    n = 1400 if d == 2 else 190
    ext = A if kind != "disc" else A * 1.02
    ax = np.linspace(-ext, ext, n)
    G0, G1 = u0.grid([ax] * d), u1.grid([ax] * d)
    ev = events(u0, u1)
    ts = np.array([0.0] + [e[0] for e in ev] + [1.0])
    gap = 6e-4 if d == 2 else 4e-3
    # clusters of events that are too close to each other for the grid are treated together
    groups, cur = [], []
    for i, e in enumerate(ev):
        cur.append(e)
        if ts[i + 2] - e[0] > gap:
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    N = lambda t: count2((1 - t) * G0 + t * G1, ax) if d == 2 else count3((1 - t) * G0 + t * G1)
    left = 0.0
    prev = None
    for gi, g in enumerate(groups):
        a, b = left, g[0][0]
        right = groups[gi + 1][0][0] if gi + 1 < len(groups) else 1.0
        n1 = N(b - 0.45 * (b - a))
        n1b = N(b - 0.15 * (b - a)) if b - a > 5 * gap else n1
        n2 = N(g[-1][0] + 0.45 * (right - g[-1][0]))
        left = g[-1][0]
        if n1 != n1b or (prev is not None and prev != n1):
            bad.append((smp, "not constant between events", a, b, prev, n1, n1b))
        prev = n2
        jump = (n2[0] - n1[0], n2[1] - n1[1])
        if len(g) > 1:
            skipped += len(g)
            cap = sum(e[1] not in ("edge", "corner") for e in g)
            if max(abs(jump[0]), abs(jump[1])) > cap:
                bad.append((smp, "cluster", [e[:2] for e in g], jump))
            continue
        t, typ, x, s = g[0]
        key = (typ, "LS", int(jump[0])), (typ, "ES", int(jump[1]))
        for k in key:
            stats[k] = stats.get(k, 0) + 1
        ok = {"max": jump == (s, s), "min": jump == (-s, 0), "edge": jump == (0, 0), "corner": jump == (0, 0)}.get(
            typ, max(abs(jump[0]), abs(jump[1])) <= 1)
        if not ok:
            bad.append((smp, typ, float(t), x.round(3).tolist(), s, jump))
print(kind, "samples", nsamples, "| single events:", {("%s %s %+d" % k): v for k, v in sorted(stats.items())},
      "| events in close clusters:", skipped, "| violations:", len(bad))
for b in bad[:12]:
    print("   ", b)
