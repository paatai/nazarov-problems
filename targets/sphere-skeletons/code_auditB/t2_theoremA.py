"""Audit B, test 2: Theorem A (regions), Lemma 6.1, Corollary 8.2 (separatrix endpoints), table of types.
Usage: python3 t2_theoremA.py MODE n seed   (MODE in uniform | cluster | omega). Evidence only."""
import sys
import numpy as np
from alib import *

mode = sys.argv[1] if len(sys.argv) > 1 else "uniform"
n = int(sys.argv[2]) if len(sys.argv) > 2 else 200
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rng = np.random.default_rng(seed)
LBL = {0: "1", 1: "w", 2: "w2"}


def lab_of_w(w):
    k = int(np.argmin(abs(ZW - w)))
    assert abs(ZW[k] - w) < 1e-6, w
    return LBL[k]


def gamma_point(w, tau):
    P = sig(w); Q = sig(1 / w ** 2)
    p = np.concatenate([[1.0], P]); q = np.concatenate([[1.0], Q])
    ip = -p[0] * q[0] + p[1:] @ q[1:]
    return (np.exp(-tau) * p + np.exp(tau) * q) / np.sqrt(-2 * ip)


def tau_star(w):
    r = abs(w)
    return -0.5 * np.log(2 * r * (1 + r * r) / (1 + r ** 4))


def sample_omega(rng):
    while True:
        r = np.sqrt(rng.uniform()); th = rng.uniform(0, np.pi / 3)
        w = r * np.exp(1j * th)
        if r < 1e-3 or r > 1 - 1e-4 or th < 1e-4 or th > np.pi / 3 - 1e-4:
            continue
        ts = tau_star(w)
        if not in_Ch0(ball_from_X(gamma_point(w, ts))):
            raise RuntimeError("key lemma failed")
        lo = ts - 1.0
        while in_Ch0(ball_from_X(gamma_point(w, lo))):
            lo -= 1.0
        a, b = lo, ts
        for _ in range(60):
            m = 0.5 * (a + b)
            if in_Ch0(ball_from_X(gamma_point(w, m))):
                b = m
            else:
                a = m
        t0 = b
        u = rng.uniform()
        u = u ** 2 if rng.uniform() < 0.3 else (1 - (1 - u) ** 2 if rng.uniform() < 0.5 else u)
        tau = t0 + (ts - t0) * min(max(u, 1e-4), 1 - 1e-4)
        xb = ball_from_X(gamma_point(w, tau))
        if in_Ch0(xb):
            return xb, w


stats = dict(n=0, M1=0, M2=0, region_fail=0, excl_fail=0, s2_150_fail=0, d2_fail=0, d5_fail=0, other=0, nonorm=0)
types = {}
fails = []
for it in range(n):
    if mode == "uniform":
        A = unif_sphere(rng, 3)
    elif mode == "cluster":
        A = unif_sphere(rng, 3)
        eps = 10 ** rng.uniform(-2, -0.3)
        Q = rand_rot(rng)
        # shrink two points towards the first one
        for k in (1, 2):
            if rng.uniform() < 0.7:
                v = A[k] - A[0] * (A[0] @ A[k]); v /= np.linalg.norm(v)
                ang = np.arccos(np.clip(A[0] @ A[k], -1, 1)) * eps
                A[k] = A[0] * np.cos(ang) + v * np.sin(ang)
    else:
        xb, wsamp = sample_omega(rng)
        A, _ = config_from_ball(xb)
    gg, M, xc, xg = normalise(A)
    if gg is None:
        stats["nonorm"] += 1
        continue
    name, g, O = gg
    cps = crit_points(A, rng)
    rec = []
    for x, rp in cps:
        H, _ = hess_U(x, A)
        typ = "max" if np.linalg.det(H) > 0 else "sad"
        w = w_of_x(x, M, g)
        rec.append((typ, w, x, rp))
    stats["n"] += 1
    maxs = [r for r in rec if r[0] == "max"]
    sads = [r for r in rec if r[0] == "sad"]
    Mn = len(maxs)
    ok = True
    # Theorem A regions
    regs = sorted((r[0], region(r[1])) for r in rec)
    if Mn == 1:
        stats["M1"] += 1
        want = sorted([("max", "S0out"), ("sad", "S2in"), ("sad", "S5in")])
    elif Mn == 2:
        stats["M2"] += 1
        want = sorted([("max", "S0out"), ("max", "S0in"), ("sad", "S0in"), ("sad", "S2in"), ("sad", "S5in")])
    else:
        want = None
    if regs != want:
        stats["region_fail"] += 1
        ok = False
        fails.append(("regions", it, regs))
    for r in rec:
        reg = region(r[1])
        if reg[:2] in ("S1", "S3", "S4"):
            stats["excl_fail"] += 1
        if reg[:2] == "S2" and not (150 < np.degrees(np.angle(r[1])) % 360 < 180):
            stats["s2_150_fail"] += 1
    if not ok:
        continue
    # separatrices
    sad_pts = [r[2] for r in sads]
    ends = {}
    for r in sads:
        others = [y for y in sad_pts if np.linalg.norm(y - r[2]) > 1e-9]
        res, lam = desc_separatrices(r[2], A, others)
        labs = []
        for kind, k in res:
            if kind == "zero":
                labs.append(lab_of_w(apply_map(g, ZW[k])))
            else:
                labs.append(kind)
        ends[region(r[1])] = tuple(sorted(labs))
    if ends.get("S2in") != ("w", "w2"):
        stats["d2_fail"] += 1; fails.append(("d2", it, ends))
    if ends.get("S5in") != ("1", "w2"):
        stats["d5_fail"] += 1; fails.append(("d5", it, ends))
    if Mn == 2:
        key = ends.get("S0in")
        types[key] = types.get(key, 0) + 1
        if key != ("1", "w"):
            fails.append(("dsprime", it, ends, xg.tolist()))
print("mode", mode, "n", n, "seed", seed)
print(stats)
print("endpoints of delta(s') for M = 2:", types)
for f in fails[:20]:
    print("FAIL", f)
