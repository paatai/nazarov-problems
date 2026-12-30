# Curated by Paata Ivanisvili
"""compares the result lines of the second hostile reader's run of the package (second_interior/results/final_package) with run 1 and run 2 of this folder; the CPU seconds are left out"""
import re, os
EX = '/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/n112_middle'; D = {'second reader': EX+'/second_interior/results/final_package', 'run 1': '/tmp/final/repaired/final_65_76/results', 'run 2': '/tmp/final/asis/final_65_76/results'}
def lines(d, n):
    f = '%s/check_n%d.txt' % (d, n)
    if not os.path.exists(f): return None
    L = [re.sub(r"cpu \d+|\d+ CPU s", '', l.strip()) for l in open(f) if l.strip() and 'Curated' not in l]; return sorted(re.sub(r"\{[^}]*\}", lambda m: str(sorted(eval(m[0]).items())), l) for l in L)
for n in range(65, 77):
    X = {k: lines(d, n) for k, d in D.items()}; r = X['run 1']
    print(n, len(r), 'lines in run 1;', '; '.join('%s: %s' % (k, 'not there' if X[k] is None else 'identical' if X[k] == r else 'different: '+str([z for z in X[k] if z not in r][:2])[:300]) for k in ('second reader', 'run 2')))
