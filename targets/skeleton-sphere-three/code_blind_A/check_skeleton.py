# Curated by Paata Ivanisvili
# Theorem 2 without the graph G: follow both ascending separatrices of every saddle up to a local
# maximum and read off the skeleton K_A (vertices = maxima, one edge per saddle).
import sys
from collections import Counter
import numpy as np
from scipy.integrate import solve_ivp
from common import critical_points, stereo, random_sphere, chord

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 21)
N2 = int(sys.argv[2]) if len(sys.argv) > 2 else 150      # wanted number of triples with two maxima


def ascend(w, g, d, sign, targets):
    """From infinity along the ascending direction (z = 1/w = i*sign*eta0), spherical unit speed times
    distance to the nearest critical point other than the start; returns index in targets."""
    z = 1j * sign * 1e-5 / (1 + abs(d) + np.max(abs(w)))
    w0 = 1 / z

    def rhs(t, y):
        x = y[0] + 1j * y[1]
        N = x * x - g + 2 * g * abs(x) ** 2 - d * np.conj(x)
        P = x ** 3 - 3 * g * x + d
        V = P * np.conj(N)
        q = (1 + abs(x) ** 2) / 2
        V = V / abs(V) * q / sum(1 / chord(x, c) for c in targets)
        return [V.real, V.imag]

    sep = min(chord(a, b) for i, a in enumerate(targets) for b in targets[:i])
    hits = []
    for c in targets:
        def ev(t, y, c=c):
            return chord(y[0] + 1j * y[1], c) - 1e-2 * sep
        ev.terminal = True
        hits.append(ev)
    sol = solve_ivp(rhs, (0, 400), [w0.real, w0.imag], method="DOP853", rtol=1e-10,
                    atol=1e-12 * min(abs(w[i] - w[j]) for i in range(3) for j in range(i)), events=hits)
    for i, te in enumerate(sol.t_events):
        if len(te):
            return i
    return None


stat = Counter()
tried = 0
while sum(v for k, v in stat.items() if k[0] == 2) < N2:
    a = random_sphere(rng)
    if tried % 3:                          # enrich triples with two maxima
        th = np.array([0, 2, 4]) * np.pi / 3
        a = np.stack([np.cos(th), np.sin(th), 0 * th], axis=1) + 10 ** rng.uniform(-1.5, 0) * rng.normal(size=(3, 3))
        a /= np.linalg.norm(a, axis=1)[:, None]
    tried += 1
    al = stereo(a)
    cp = critical_points(al)
    sad = [w for w, r in cp if r > 1]
    mx = [w for w, r in cp if r < 1]
    if len(mx) == 1 and stat[(1, "two loops")] >= N2:
        continue
    edges = []
    for s in sad:
        w = (1 + np.conj(s) * al) / (al - s)
        ph = np.exp(-0.5j * np.angle(np.sum(w ** 2)))
        w = w * ph
        tg = [(1 + np.conj(s) * m) / (m - s) * ph for m in mx] + [(1 + np.conj(s) * t) / (t - s) * ph for t in sad if t != s]
        g = abs(np.sum(w ** 2)) / 6
        ends = [ascend(w, g, -np.prod(w), sg, tg) for sg in (1, -1)]
        edges.append(tuple(sorted(-1 if e is None or e >= len(mx) else e for e in ends)))
    if any(-1 in e for e in edges):
        kind = "unresolved " + str(edges)
    elif len(mx) == 1:
        kind = "two loops"
    elif all(e == (0, 1) for e in edges):
        kind = "three edges between the two maxima (theta)"
    else:
        kind = "OTHER " + str(edges)
    stat[(len(mx), kind)] += 1
print("triples tried:", tried)
for k, v in sorted(stat.items(), key=str):
    print("maxima %d: %-50s %d" % (k[0], k[1], v))
