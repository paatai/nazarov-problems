# Curated by Paata Ivanisvili
# Audit: smallest a(S) found by search_lower.py (mu_*=0.62 imposed) against L = L_table - 0.02 of PLANAR_INTERFACE.md, version 2.
import re, sys, numpy as np
B = np.array([l.split() for l in open('../code_A4/planar_tables.txt') if l[0] != '#'][1:], float)
for fn in sys.argv[1:]:
    for ln in open(fn):
        m = re.match(r'rho0 (\S+)\s+smallest a\(S\) found (\S+)', ln)
        if m: r, a = float(m[1]), float(m[2]); q = np.interp(r, B[:, 0], B[:, 1]) - .02; print('rho0 %.3f  smallest a(S) found %.4f  L %.4f  room %.4f%s' % (r, a, q, a - q, '  VIOLATION' if a < q else ''))
