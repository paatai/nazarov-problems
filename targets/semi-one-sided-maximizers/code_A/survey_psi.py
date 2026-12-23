# Curated by Paata Ivanisvili
"""Quotient max|v|^2 / Psi_n(|v|^2) at the 96 maximizers of survey.py (read from survey.txt; numerical evidence only)."""
import re, numpy as np
from smin_climb import E, psi
rows = []
for l in open('survey.txt'):
    m = re.match(r'K=(\[.*?\]) M=(\S+): U=(\S+) .*logcost-logD=(\S+)', l)
    if m:
        K = eval(m[1]); M = float(m[2]); n = len(K); c = np.exp(2 * float(m[4])) * sum(x * x for x in E(M, n)); rows.append((float(m[3]) * c / psi(c, n), K, M))
rows.sort(key=lambda r: -r[0]); eq = sorted({str(r[1]) for r in rows if r[0] > .9999})
print('%d maximizers: quotient between %.4f and %.4f; equality (up to rounding of the stored digits) for the heads %s' % (len(rows), rows[-1][0], rows[0][0], ', '.join(eq)))
print('largest quotient for other heads: %.4f, K=%s, M=%g' % next(r for r in rows if str(r[1]) not in eq))
