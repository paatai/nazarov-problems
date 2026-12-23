# Curated by Paata Ivanisvili
# Theorem 1 and Theorem 2: integrate both descending separatrices of every saddle; compare the end
# points with the two nearest points of A; build the graph G on A (one edge per saddle).
# usage: gcc -O2 -shared -fPIC -o /tmp/separatrix.so separatrix.c -lm; python3 check_theorem1.py seed N
import ctypes
import sys
from collections import Counter
import numpy as np
from common import critical_points, normal_form, stereo, random_sphere, chord

lib = ctypes.CDLL("/tmp/separatrix.so")
lib.endpoint.argtypes = [ctypes.c_double] * 3 + [ctypes.POINTER(ctypes.c_double), ctypes.c_int,
                                                 ctypes.c_double, ctypes.POINTER(ctypes.c_long)]


def end(w, g, d, sign, rtol=1e-10):
    rr = (ctypes.c_double * 6)(*np.stack([w.real, w.imag], axis=1).ravel())
    n = ctypes.c_long(0)
    k = lib.endpoint(g, d.real, d.imag, rr, sign, rtol, ctypes.byref(n))
    return None if k < 0 else k

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
rng = np.random.default_rng(seed)


def rot(a):
    q, r = np.linalg.qr(rng.normal(size=(3, 3)))
    return a @ (q * np.sign(np.diag(r))).T


def unit(a):
    return a / np.linalg.norm(a, axis=1)[:, None]


def family(name):
    a = random_sphere(rng)
    e = 10 ** rng.uniform(-6, -1)
    if name == "uniform":
        return a
    if name == "small":                    # small triangle
        return unit(a[0] + 10 ** rng.uniform(-3, -0.5) * (a - a[0]))
    if name == "near isosceles":           # a_2, a_3 almost symmetric about a plane through a_1
        b = a.copy(); b[0, 2] = 0; b[2] = b[1] * np.array([1, 1, -1])
        return rot(unit(unit(b) + e * rng.normal(size=(3, 3))))
    if name == "near great circle":
        b = a.copy(); b[:, 2] = 0
        return rot(unit(unit(b) + e * rng.normal(size=(3, 3))))
    if name == "near equilateral circle":
        th = np.array([0, 2, 4]) * np.pi / 3
        b = np.stack([np.cos(th), np.sin(th), 0 * th], axis=1)
        return rot(unit(b + 10 ** rng.uniform(-6, -0.3) * rng.normal(size=(3, 3))))
    if name == "two close points":
        return rot(unit(np.stack([a[0], a[1], a[1] + e * a[2]])))
    if name == "near antipodal pair":
        return rot(unit(np.stack([a[0], a[1], -a[1] + e * a[2]])))
    if name == "near isosceles, great circle":
        t = rng.uniform(0.05, 3.1)
        b = np.stack([np.cos([0, t, -t]), np.sin([0, t, -t]), np.zeros(3)], axis=1)
        return rot(unit(b + e * rng.normal(size=(3, 3))))


names = ["uniform", "small", "near isosceles", "near great circle", "near equilateral circle",
         "two close points", "near antipodal pair", "near isosceles, great circle"]
total_bad = 0
for name in names:
    stat, bad, unresolved, sadd = Counter(), 0, 0, 0
    for _ in range(N):
        al = stereo(family(name))
        cp = critical_points(al)
        sad = [w for w, r in cp if r > 1]
        nmax = len(cp) - len(sad)
        if len(sad) != nmax + 1 or min(abs(r - 1) for _, r in cp) < 1e-9:
            unresolved += 1
            continue
        G = []
        for s in sad:
            w, g, d = normal_form(al, s)
            order = np.argsort([chord(s, x) for x in al])
            e1, e2 = end(w, g, d, 1), end(w, g, d, -1)
            sadd += 1
            if e1 is None or e2 is None or {e1, e2} != {order[0], order[1]}:
                bad += 1
                print("   deviation:", name, "g=%.6g d=%s" % (g, d), "ends", e1, e2, "order", order)
            if e1 is not None and e2 is not None:
                G.append(tuple(sorted((int(e1), int(e2)))))
        if len(G) == len(sad):
            if any(x == y for x, y in G):
                kind = "loop in G"
            elif nmax == 1 and len(set(G)) == 2:
                kind = "1 max, G = path (figure-eight)"
            elif nmax == 2 and len(set(G)) == 3:
                kind = "2 max, G = triangle (theta)"
            else:
                kind = "%d max, G = %s" % (nmax, G)
            stat[kind] += 1
    total_bad += bad
    print("%-30s saddles %5d  deviations %d  unresolved %d  %s" % (name, sadd, bad, unresolved, dict(stat)), flush=True)
print("total deviations:", total_bad)
