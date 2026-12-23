"""Formula (5.3): for the same polytopes |grad G|/|grad h| is computed in two independent ways,
(1) from h_{Pi N} and 2 R h_N by faces, edges and arcs (check_prop8.py, mean over random points),
(2) from the measure mu = S_N - 2S(N,B) + S_B and the multipliers of the cosine transform (check_measure.py, degrees <= K)."""
import numpy as np
a = open('check_prop8.py').read(); b = open('check_measure.py').read(); A = {}; B = {}
exec(a[:a.index("print('polytopes conv")], A); exec(b[:b.index("a = 3/8; k = ")], B)
rng = np.random.default_rng(11)
print('  M    K    |grad h| (1), (2)     ratio (1), (2)')
for M in (20, 60, 200):
    X = rng.normal(size=(M, 3)); X /= np.linalg.norm(X, axis=1)[:, None]; r = A['poly'](X, nX=20000 if M < 100 else 6000)
    for K in (120, 300):
        q = B['norms'](X, K=K, q=8); print('%4d %4d   %.4f  %.4f      %.4f  %.4f' % (M, K, r[1]*np.sqrt(4*np.pi), q[1], r[2], q[4]), flush=True)
