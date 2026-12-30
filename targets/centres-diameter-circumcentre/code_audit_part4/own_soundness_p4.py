# Curated by Paata Ivanisvili
# N121 audit of Part 4: tests of own_verify_p4.py.  (1) manipulated input must be rejected; (2) the exact bounds B(d) against means over actual convex sets S
import own_verify_p4 as V, struct, numpy as np, math, random
from fractions import Fraction as Fr
from scipy.spatial import ConvexHull
V.ctx.prec = 120
def read_cells(fn, want):
    f = open(fn, 'rb'); rd = lambda k: struct.unpack('<%dd' % k, f.read(8*k)); out = []; cur = None
    while len(out) < want:
        t = f.read(1)
        if t in (b'', b'Z'): break
        if t == b'C': h = rd(12); cur = [h, []]
        elif t == b'N': d = rd(4); n = int(d[3]); st = V.ST.setdefault(n, None) or V.ST.update({n: V.Struct(n)}) or V.ST[n]; cur[1].append((d[:3], np.frombuffer(f.read(8*st.N*4), dtype='<f8').copy()))
        elif t == b'E': out.append(cur)
    return out
def verify(h, certs, shift=0):
    c = V.Cell(int(h[0])+shift, int(h[1])+shift, int(h[2]), int(h[3]), int(h[4]), h[5:11]); st = V.ST[c.n]
    for d, v in certs:
        B = V.check_cert(st, v, c.Q, d)
        if B is None: c.bad += 1
        else: c.B[tuple(Fr(*x.as_integer_ratio()) for x in d)] = B
    return c, c.finish(), c.inside()
random.seed(3); rng = np.random.default_rng(3); cells = read_cells('streams/s0.bin', 9)+read_cells('streams/s3.bin', 3)
h, ce = cells[0]; c, ok, ins = verify(h, ce); print('cell', c.key, 'original:', ok, ins)
ce2 = [(d, v.copy()) for d, v in ce]; ce2[5][1][3] += 1e-3; c2, ok2, _ = verify(h, ce2); print('one Gram entry +1e-3: accepted =', ok2, '(not pd: %d)' % c2.bad)
ce2 = [(d, v.copy()) for d, v in ce]; ce2[5][1][0] *= -1; c2, ok2, _ = verify(h, ce2); print('one diagonal entry negative: accepted =', ok2, '(not pd: %d)' % c2.bad)
ce2 = ce[:-1]; print('one certificate missing: accepted =', verify(h, ce2)[1])
c3 = V.Cell(8160, 8196, int(h[2]), int(h[3]), int(h[4]), h[5:11]); c3.B = c.B; print('a0 lowered (smaller T): accepted =', c3.finish(), '; Q inside for a wrong cell (a1 = 8300):', V.Cell(8192, 8300, 0, 24, 3, h[5:11]).inside())
def mean(S, nu):
    H = ConvexHull(S, qhull_options='QJ'); m = S[H.vertices].mean(0); T = S[H.simplices]; A = T-m; vol = np.abs(np.einsum('ij,ij->i', A[:, 0], np.cross(A[:, 1], A[:, 2])))/6
    P = np.concatenate([T, np.repeat(m[None, None], len(T), 0)], 1); z = P[:, :, 2]; y = P @ nu; w = vol*z.sum(1)/4; return np.sum(vol*((y*z).sum(1)+y.sum(1)*z.sum(1))/20)/w.sum()
worst = -9; rows = []
for h, ce in cells:
    Q = np.array([[h[5], h[6], 0], [h[7], h[8], 0], [h[9], h[10], 0]]); T = .68964*math.sin(math.pi*h[0]/24576); st = V.ST[int(h[4])]; best = -9; tight = -9
    for d, v in random.sample(ce, 14):
        nu = np.array(d); l = np.linalg.norm(nu); B = float(V.check_cert(st, v, h[5:11], d)); 
        for th in np.linspace(.45, .95, 26):
            X = rng.normal(size=(260, 3)); X /= np.linalg.norm(X, axis=1)[:, None]; X[:, 2] = abs(X[:, 2]); X = X[X @ nu/l >= th]
            if len(X) < 4: continue
            m = mean(np.vstack([Q, X]), nu); worst = max(worst, (m-B)/l); tight = max(tight, m/B); best = max(best, m/l/T)
    rows.append((tuple(int(x) for x in h[:4]), round(tight, 4), round(best, 4)))
print('largest (mean over S - B(d))/|d| = %.4f (must be <= 0)' % worst); print('cell, largest mean/B, largest mean/(|d|T):', *rows, sep='\n  ')
