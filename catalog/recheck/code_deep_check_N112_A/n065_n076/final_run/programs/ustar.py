# Curated by Paata Ivanisvili
"""closed windows whose printed score is 1.000000: is the final bound of p/a the threshold u_* itself (Phi_Q(u_*)<1 by construction)?"""
import sys, json, re; H = '/tmp/final/repaired/final_65_76'; sys.path.insert(0, H+'/interior/code'); import prove
from entry import Q as D
from flint import arb
k = m = 0; gap = []
for n in range(65, 77):
    J = json.load(open(H+'/certs/n%d_interior.json' % n)); st = {(z[0], z[1]): [s[0] for s in z[2]] for z in J['intervals']}
    for l in open(H+'/results/check_n%d.txt' % n):
        z = re.search(r'a in \[([^,]*),([^\]]*)\] closed: p/a<=(\S+) score (\S+),', l)
        if not z or float(z[4]) < .999999: continue
        k += 1; us = prove.ustar(n, D(z[1])); ph = prove.Phi(n, D(z[1]), arb(us)); ok = abs(float(us)-float(z[3])) < 1.1e-5 and bool(ph < 1); m += ok; gap.append(float((1-ph).lower()))
        if not ok: print('other reason:', n, z[1], z[2], z[3], float(us), st[(z[1], z[2])])
print('windows with printed score 1.000000:', k, '; final bound equal to u_* with Phi_Q(u_*)<1 proved in balls:', m, '; 1-Phi_Q(u_*) between %.3g and %.3g' % (min(gap), max(gap)))
