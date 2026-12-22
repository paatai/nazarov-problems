# Curated by Paata Ivanisvili
# Audit: smallest a(S) found by search_lower.py against the lower bound L = L56 - 0.06 used in constructor_A4.md (mu_* = 0.56). Every polygon is tested again for convexity (turning angles).
import re, sys, ast, numpy as np
T = np.array([l.split()[:2] for l in open('../code_Q2/lower_target_56.txt') if l[0] != '#' and l.strip()], float)
def turn(V, tol=1e-3):
    V = [np.array(v, float) for v in V]; W = [V[0]]
    for v in V[1:]:
        if np.hypot(*(v - W[-1])) > tol: W.append(v)
    W[-1] = -W[0]; F = W[:-1]; F = F + [-v for v in F]; n = len(F); return min(-np.degrees(np.arctan2((F[i] - F[i-1])[0] * (F[(i+1) % n] - F[i])[1] - (F[i] - F[i-1])[1] * (F[(i+1) % n] - F[i])[0], (F[i] - F[i-1]) @ (F[(i+1) % n] - F[i]))) for i in range(n))
for fn in sys.argv[1:]:
    for ln in open(fn):
        m = re.match(r'rho0 (\S+)\s+smallest a\(S\) found (\S+).*?(\[\[.*\]\])', ln)
        if m: r, a = float(m[1]), float(m[2]); q = np.interp(r, T[:, 0], T[:, 1]) - .06; t = turn(ast.literal_eval(m[3])); print('rho0 %.3f  smallest a(S) found %.4f (smallest turning angle %.3f deg)  L %.4f  room %.4f%s' % (r, a, t, q, a - q, '  VIOLATION' if a < q and t > -.05 else ''))
