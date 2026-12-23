# Compare the splitting estimates (runs of split.c) with
#   T(r,m)   = sum_k (log lambda_k - log lambda_m)_+            (deterministic sum; T/r^4 -> Z_p)
#   lead     = Z_p r^4 with p = m/r^2   (alpha=2 form)  and  (2/3)b^3/r^2, b=|m-r^2|
#   bracket  = [ -log(upper bound of Lemma 1-3), -log P(Omega_m) ]
import sys, glob, re, numpy as np
from bracket import loglam, log_lower, log_upper, psi
from constants_check import Z_closed
def T(r, m):
    K = int(8*r*r + 12*m + 100); k = np.arange(0, K+1, dtype=float)
    d = loglam(k, r) - loglam(float(m), r)
    return np.maximum(d, 0).sum(), int((d > 0).sum())
rows = []
for f in sorted(glob.glob((sys.argv[1] if len(sys.argv) > 1 else '/tmp/aud076/runs') + '/r*_m*_mode*.txt')):
    g = re.search(r'r([\d.]+)_m(\d+)_mode(-?1)_s(\d+)', f); r0 = float(g.group(1)); m = int(g.group(2)); mode = int(g.group(3))
    L = [l.split() for l in open(f).read().split('\n')[:-1] if l.startswith('C ')]
    C = np.array([[float(x[1]), float(x[2])] for x in L if len(x) == 3])
    if len(C) == 0: continue
    done = any(l.startswith('RESULT') for l in open(f))
    want = [r0] if done else [C[-1, 0]]
    # intermediate radii: integers and half integers strictly inside the range covered
    lo, hi = min(C[:, 0].min(), C[-1, 0]), C[:, 0].max()
    for t in np.arange(2, 16, 1.0):
        if t != r0 and ((mode > 0 and C[-1, 0] < t < np.sqrt(m)-0.6) or (mode < 0 and t < C[-1, 0] and t > np.sqrt(m)+0.6)): want.append(t)
    for t in sorted(set(want)):
        order = np.argsort(C[:, 0]); lp = np.interp(t, C[order, 0], C[order, 1]) if t != C[-1, 0] else C[-1, 1]
        rows.append((mode, m, t, -lp, g.group(4), done))
print("event           r     p=m/r^2   b/r  | -logP(MC)     T    -logP/T  (-logP-T)/M | Z_p r^4  -logP/(Z_p r^4) | 2b^3/3r^2 | bracket from the lemmas")
for mode, m, t, mlp, seed, done in sorted(rows):
    Tm, M = T(t, m); p = m/t**2; Z = float(Z_closed(p))*t**4; b = abs(m-t*t)
    lo = -log_lower(t, m); up, _ = log_upper(t, m)
    print(f"n{'>=' if mode>0 else '<='}{m:<4d} s{seed:3s} {t:6.3f}  {p:7.4f}  {b/t:5.2f} | {mlp:9.2f} {Tm:9.2f}  {mlp/Tm:7.4f}  {(mlp-Tm)/M:7.3f}   | {Z:9.2f}  {mlp/Z:7.4f} | {2*b**3/(3*t*t):9.2f} | [{-up:8.2f},{lo:9.2f}] {'OK' if -up<=mlp<=lo else 'VIOLATION'} {'' if done else '(running)'}")
