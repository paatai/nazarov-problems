# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, Lemma 4 with P: targeted search. V is placed at the interior local maximum along the line V_+P (V_+=E), P is placed between V and E
# such that V is a local maximum in all directions, and R is chosen with small room eta1 (slope), eta2 (radius) around V.  Then M1 (fine DP, vertices on dR + P) is compared with M2.
import numpy as np, sys
from scipy.optimize import brentq
from lemma4_example import M1, I
MU, MS = .56, np.sqrt(np.pi ** 2 / 4 - 1)
rng = np.random.default_rng(int(sys.argv[1])); T = int(sys.argv[2]); real = int(sys.argv[3])   # real=1: the slope bound and |P| of the note are respected
hits = 0; done = 0; best = -9
for _ in range(T):
    r0, re, lam = rng.uniform(.8, MS), rng.uniform(MU, 1.1), rng.uniform(.6, 2.4); b = rng.uniform(.3, 1.45); sig = re * np.tan(b)
    if sig <= r0 * 1.0001 or np.hypot(r0, re) > np.pi / 2: continue
    f = lambda a: lam * np.cos(a) * np.tan((a + b) / 2) - 1
    aa = np.linspace(.01, min(np.pi / 2, np.pi - b) - .01, 400); v = f(aa); k = np.where((v[:-1] > 0) & (v[1:] <= 0))[0]
    if len(k) == 0: continue
    a = brentq(f, aa[k[-1]], aa[k[-1] + 1]); zV = (sig - r0) / (np.tan(a) + np.tan(b)); V = np.array([zV, r0 + zV * np.tan(a)])
    if zV >= re or np.hypot(*V) > MS: continue
    q = lambda z: z / (z - zV) * np.log(z / zV) - 1 - np.cos(b) / np.cos(a)
    if q(re) < 0: continue
    zc = brentq(q, zV * 1.0001, re) if q(zV * 1.0001) < 0 else None
    if zc is None: continue
    zP = zV + (zc - zV) * rng.uniform(.02, 1); P = np.array([zP, (re - zP) * np.tan(b)]); done += 1
    tmax = min(np.sqrt(r0 ** 2 / MU ** 2 - 1), r0 / re)
    if real: t0 = tmax
    else: t0 = np.tan(min(a + 10 ** rng.uniform(-3, -.7), 1.5))
    if t0 <= np.tan(a): continue
    R = max(np.hypot(*V) * (1 + 10 ** rng.uniform(-4, -1)), r0, re); te = rng.uniform(-.9, .9) * min(np.sqrt(re ** 2 / MU ** 2 - 1), re / r0)
    if real and R > MS: continue
    m2 = -r0 * np.log(V[0] / (2 * r0)) + lam * np.hypot(V[0], V[1] - r0) - I(*V, re, 0.) + lam * np.hypot(V[0] - re, V[1])
    ze = (sig - r0) / (t0 + np.tan(b)); m1, ch = M1(r0, re, t0, te, R, lam, P, 160, True, (np.arctan2(ze, r0 + t0 * ze), np.arctan2(*V))); hits += 1   # graded nodes, exact exit point of the line through P
    if m2 - m1 > best:
        best = m2 - m1; print('M2-M1 = %.6f  rho0 %.4f rhoe %.4f lam %.3f a %.1f b %.1f slope bound %.1f deg R %.4f |V| %.4f P (%.4f,%.4f) |P| %.4f V (%.4f,%.4f) M1 chain %s' % (best, r0, re, lam, np.degrees(a), np.degrees(b), np.degrees(np.arctan(t0)), R, np.hypot(*V), *P, np.hypot(*P), *V, [(float(x), float(y)) for x, y in ch][:4]), flush=True)
print('tested', hits, 'configurations with a full local maximum; largest M2-M1 = %.6f' % best)
