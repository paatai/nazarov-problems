"""Cross-checks: w-picture critical points vs direct computation; fold formula; K1(a) formula."""
import numpy as np
from core import *

rng = np.random.default_rng(1)
maxerr = 0.0
cnt = {}
for trial in range(2000):
    X = rng.normal(size=(3, 3)); X /= np.linalg.norm(X, axis=1)[:, None]
    a = np.array([s2_to_chart(x) for x in X])
    zc, t = c_of_config(a)
    cw = crit_w(zc, t)
    cd = crit_direct(a)
    phi = mobius_from_three(ZETA, a)
    # map w-critical points by phi to the chart; compare as sets with |R'| = |G'|
    imgs = [(mob(phi, w), m) for (w, m) in cw]
    if len(imgs) != len(cd):
        cnt['count_mismatch'] = cnt.get('count_mismatch', 0) + 1
        continue
    for z, m in imgs:
        j = np.argmin([abs(z - u[0]) for u in cd])
        e = abs(z - cd[j][0]) / (1 + abs(z)) + abs(m - cd[j][1])
        maxerr = max(maxerr, e)
    M = sum(1 for (_, m) in cw if m < 1)
    S = sum(1 for (_, m) in cw if m > 1)
    cnt[(M, S)] = cnt.get((M, S), 0) + 1
print('max discrepancy (position + multiplier):', maxerr)
print('counts (M,S):', cnt)

# fold formula: |G'(w)| == |h0'(w)| |c-w|^2/|c-h0(w)|^2 (upper half-space Euclidean distances)
mx = 0
for trial in range(500):
    zc = complex(*rng.normal(size=2)); t = abs(rng.normal()) + 0.05
    for (w, m) in crit_w(zc, t):
        wp = 1 / w ** 2
        val = (2 / abs(w) ** 3) * (abs(w - zc) ** 2 + t * t) / (abs(wp - zc) ** 2 + t * t)
        mx = max(mx, abs(val - m) / m)
print('fold formula rel. error:', mx)

# K1(a): X(x) = (N/2) cot(d/2) e(x -> h(x)), random points, N = 3,4,5
mx = 0
for N in (2, 3, 4, 5):
    for trial in range(300):
        X = rng.normal(size=(N, 3)); X /= np.linalg.norm(X, axis=1)[:, None]
        al = np.array([s2_to_chart(x) for x in X])
        p = np.poly(al)
        z = complex(*rng.normal(size=2))
        hz = z - N * np.polyval(p, z) / np.polyval(np.polyder(p), z)
        x = chart_to_s2(z); y = chart_to_s2(hz)
        d = np.arccos(np.clip(np.dot(x, y), -1, 1))
        tang = y - np.dot(x, y) * x; tang /= np.linalg.norm(tang)
        pred = (N / 2) / np.tan(d / 2) * tang
        Xv = -gradU(x, X)
        mx = max(mx, np.linalg.norm(pred - Xv) / np.linalg.norm(Xv))
print('K1(a) rel. error:', mx)
