# Curated by Paata Ivanisvili
# Test sets for star_basis.py (eps=1/4, a=1/8: a single point needs about 8 units on each side, so the critical mean gap is about 20-30).
import numpy as np
def cantor(m, ratio, base):
    s = [0.0]
    for k in range(m): s = s+[x+base*ratio**k for x in s]
    return [(x, 1) for x in sorted(s)]
rng = np.random.default_rng(5)
SETS = [('2 clusters 8+8, distance 200', [(-100.0, 8), (100.0, 8)]), ('2 clusters 8+8, distance 128', [(-64.0, 8), (64.0, 8)]), ('0, 2^i (mult 2^i/40), i<=9', [(0.0, 1)]+[(float(2**i), int(round(2**i/40))) for i in range(5, 10)]),
        ('0, 2^i (mult 2^i/20), i<=8', [(0.0, 1)]+[(float(2**i), int(round(2**i/20))) for i in range(4, 9)]),
        ('Cantor 2^4, base 24, ratio 2.2', cantor(4, 2.2, 24.0)), ('Cantor 2^5, base 24, ratio 2.2', cantor(5, 2.2, 24.0)), ('Cantor 2^4, base 32, ratio 3', cantor(4, 3.0, 32.0)),
        ('random N=16, mean gap 24', [(float(x), 1) for x in np.sort(rng.random(16))*16*24]), ('random N=32, mean gap 24', [(float(x), 1) for x in np.sort(rng.random(32))*32*24]),
        ('AP with step 28, N=24', [(28.0*k, 1) for k in range(24)]), ('AP with step 22, N=24', [(22.0*k, 1) for k in range(24)]),
        ('tiny and huge gaps', [(0.0, 1), (1e-6, 1), (2e-6, 1), (3.0, 2), (40.0, 1), (40.0+1e-7, 1), (200.0, 3), (1500.0, 1), (1530.0, 1)])]
