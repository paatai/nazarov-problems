# Curated by Paata Ivanisvili
"""Audit A, program 5: is there a systematic difference between the simulation and the tree values for the rules of Proposition 3 (J = 100)?
Independent random regular multigraphs; for every quantity the mean, the standard error of the mean and the t-statistic against the tree value.
Usage: seeds_control.py d q N number_of_graphs first_seed"""
import numpy as np, subprocess, sys, re
from math import comb
from formulas_check import Sys
d, q, N, K, s0 = map(int, sys.argv[1:6])
L = open('/tmp/n193aud/par_%d.txt' % d).read().split('\n')[1:101]; F = lambda a, i: (float.fromhex(a[i])+float.fromhex(a[i+1]))/2
num = [(F(a, 1), F(a, 3), F(a, 5), F(a, 7), F(a, 9), F(a, 11)) for a in (l.split() for l in L)]; c = [int(x)/1000 for x in open('thresholds_%d.txt' % d).read().split()]
S = Sys(d, q, c, num); af = '/tmp/n193aud/alpha_%d.txt' % d; open(af, 'w').write(' '.join('%.17g' % t[0] for t in num))
R0 = S.H(np.zeros(S.NC))[1]; T = (.005, .01, .02, .03, .1, .3); tree = [1-S.H(np.ones(S.NC))[1]]
for t in T:
    x = S.solve(t, tol=1e-12); tree.append(sum((-1)**j*(j-1)*comb(q, j)*((1-t)**-2*(S.H((1-t)**3*(1-j/q*(1-x)))[1]-R0)+(1-t)*R0) for j in range(2, q+1)))
rows, conf = [], []
for seed in range(s0, s0+K):
    o = subprocess.run(['nice', '-n', '10', '/tmp/n193aud/mc', str(d), str(q), str(N), str(seed), 'control', af], capture_output=True, text=True).stdout
    dens = float(re.search(r'density_I ([\d.]+)', o).group(1)); un = [float(m) for m in re.findall(r'\d\.\d{4}:([\d.]+)', o)]; assert len(un) == len(T), o
    rows.append([dens]+un); conf.append(int(re.search(r'conflicts (\d+)', o).group(1))); open('/tmp/n193aud/seeds_%d_%d.log' % (d, N), 'a').write('%d %s\n' % (seed, ' '.join(map(str, rows[-1]))))
A = np.array(rows); m, se = A.mean(0), A.std(0, ddof=1)/K**.5
print("d=%d q=%d, %d graphs with N=%d; conflicts %s (mean %.2f)" % (d, q, K, N, conf, np.mean(conf)))
for k, name in enumerate(["density of I"]+["uncoloured in F at t=%.3f" % t for t in T]):
    print("  %-28s tree %.6f  simulation %.6f +- %.6f  t-statistic %5.2f  (standard deviation for one graph %.1e)" % (name, tree[k], m[k], se[k], (m[k]-tree[k])/se[k], A.std(0, ddof=1)[k]), flush=True)
