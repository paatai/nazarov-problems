# Curated by Paata Ivanisvili
# verify_T9: bounds on random boxes against values of the definitions at points of the box (corners and random points)
import subprocess, itertools, numpy as np
src = open('cmp_T9.py').read(); a = src.index("N = 40000"); b = src.index("rng = np.random.default_rng(3)"); ns = {'np': np}; exec("from math import pi, sqrt, gamma\n" + src[a:b].replace("N = 40000", "N = 6000").replace("200001", "8001"), ns); ref = ns['ref']; g8 = ns['g8']
rng = np.random.default_rng(21); B = []
for _ in range(500):
    w = 10**rng.uniform(-3, -.5); t1 = rng.uniform(0, .95); t2 = min(.988, t1 + w*rng.random()); y1 = rng.uniform(0, .98); y2 = min(1, y1 + w*rng.random()); h1 = rng.uniform(0, .98); h2 = min(1, h1 + w*rng.random()); c0 = 1 - (1 + g8 - t1)/7; c1 = rng.uniform(c0, 1); c2 = min(1, c1 + w*rng.random()*.3); B.append((c1, c2, t1, t2, y1, y2, h1, h2))
out = subprocess.run(['./verify_T9', 'b'], input='\n'.join(' '.join('%.17g' % x for x in b) for b in B), capture_output=True, text=True).stdout.split('\n'); O = np.array([[float(z) for z in o.split()] for o in out if o]); lo = 9; hi = 9; n = 0
for b, o in zip(B, O):
    pts = list(itertools.product(b[0:2], b[2:4], b[4:6], b[6:8])) + [tuple(b[2*i] + rng.random()*(b[2*i + 1] - b[2*i]) for i in range(4)) for _ in range(6)]
    for c, t, y, h in pts: r = np.array(ref(c, max(t, 1e-9), max(y, 1e-9), h)); lo = min(lo, (r[:11] - o[:11]).min()); hi = min(hi, (o[11:] - r[11:]).min()); n += 1
print('500 random boxes, %d points: min of (definition - lower bound) = %.2e, min of (upper bound - right side) = %.2e; both must be >= 0 up to the error of the quadrature (1e-7)' % (n, lo, hi))
