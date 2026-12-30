# Curated by Paata Ivanisvili
"""N121, d = 3: the cover of the parameter set D of Statement (C), tested at points (floating point, not a proof).  Input: the list of all boxes that are not divided further (written by
cert_N121_d3_sb_iv_log.cpp, file boxes_leaves.bin; 21 numbers per box).  For every point of D (corners, ends T = 0, T = 1, T within 1e-12 of an end, small m, random points): there is a box of the
list that contains it; if the box was left out, then (2.9) or (2.17) forbids it; otherwise H > 0, where H is computed from the definition (2.15) by d3_random_boxes.py.
Usage: python3 d3_cover_points.py boxes_leaves.bin libd3.so number_of_points"""
import sys, itertools, numpy as np
fn, lib_, N = sys.argv[1], sys.argv[2], int(sys.argv[3]); sys.argv = ["x", "5", "0", lib_]; src = open(__file__.replace("d3_cover_points", "d3_random_boxes")).read(); exec(src[:src.index("cnt = {}")])
A = np.fromfile(fn).reshape(-1, 21); kind = A[:, 2].astype(int); B = A[:, 3:11].T.copy(); print("%d boxes: accepted %d, left out by (E1) %d, by (E2) %d"%(len(A), (kind == 0).sum(), (kind == 1).sum(), (kind == 2).sum()))
zt = 1/3+.055841; P = [("corner", p) for p in itertools.product((1e-6, 1.6), (0., 4.9), (0., 1.), (1/6, zt))]
for i in range(N):
    m = 10**rng.uniform(-6, .204); k = i%6; T = (0., 1., 10**rng.uniform(-12, -2), 1-10**rng.uniform(-12, -2), rng.random(), rng.random())[k]; a = rng.choice([0, rng.uniform(0, 4.9), min(4.9, abs(rng.normal())*7*np.sqrt(m))]); z = np.clip(rng.choice([rng.uniform(1/6, zt), 1/3+rng.normal()*6*m]), 1/6, zt)
    P.append((("T = 0", "T = 1", "T < 0.01", "T > 0.99", "T random", "T random")[k], (m, a, T, z)))
st = {}; Hm = 9e9; seen = set(); fail = 0
for name, x in P:
    M = (B[0] <= x[0]) & (B[1] >= x[0]); M = np.flatnonzero(M); M = M[(B[2, M] <= x[1]) & (B[3, M] >= x[1]) & (B[4, M] <= x[2]) & (B[5, M] >= x[2]) & (B[6, M] <= x[3]) & (B[7, M] >= x[3])]; s = st.setdefault(name, [0, 0, 0, 0]); s[0] += 1
    if len(M) == 0: fail += 1; print("NOT COVERED", x)
    for j in M:
        if j in seen: continue
        seen.add(j); m1, m2, a1, a2, T1, T2, z1, z2 = b = B[:, j]
        if kind[j]:                                                                                                            # reasons with the constants of the text: (2.9), (e3); (2.17)
            ok = m1 >= 6/pi*(1-z1) or 1+a1*a1 >= 36*(1-z1)**2 or z1 >= zt or (m2 <= 1.1e-3 and (a1*a1 >= 203*m2 or z2 <= 1/3-20*m2 or z1 >= 1/3+3.29*m2 or T1 >= .5)); s[1] += 1
        else:
            p = A[j, 11:]; R = [H(b, p, k) for k in (0, 1)]; h = min(R[0][0], R[0][1], R[1][0], R[1][1])/m2**2; ok = h > 0 and p[0] > 0 and 0 < p[1] <= 1 and (p[1] == 1 or z2 <= 1/3) and min(p[4:]) >= 0; Hm = min(Hm, h); s[2] += 1; s[3] += T2 == 1
        if not ok: fail += 1; print("NO REASON", list(b), kind[j])
for k, s in st.items(): print("%-9s points %5d ; boxes that contain them: left out %5d, accepted %5d (of these with T2 = 1: %d)"%(k, *s))
print("failures: %d ; smallest H/m2^2 = %.5f"%(fail, Hm))
