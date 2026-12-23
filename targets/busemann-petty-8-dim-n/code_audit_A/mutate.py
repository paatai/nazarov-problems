# Curated by Paata Ivanisvili
# test of verify_audit.cpp: damaged certificates must be rejected.  Usage: mutate.py <binary> <scratch folder>
import json, subprocess, copy, sys
V, S = sys.argv[1], sys.argv[2]; D = {n: json.load(open('../code_A/p8_short_n%d.json' % n)) for n in (3, 4, 5)}
def run(M):
    json.dump(M, open(S + '/mut.json', 'w')); t = subprocess.run(['python3', 'convert.py', S + '/mut.json'], capture_output=True, text=True).stdout
    r = subprocess.run([V], input=t, capture_output=True, text=True).stdout.strip().split('\n'); return any('FAILED' in x or 'ERROR' in x for x in r), any('NOT COVERED' in x for x in r), r[-1]
def one(n, i, f, drop=False):
    M = copy.deepcopy(D[n]); M['cells'] = [M['cells'][i]]; f(M) if f else None; return run(M)[0]
def sc(key, k, fac=1, add=0): return lambda M: M['cells'][0][key].__setitem__(k, M['cells'][0][key][k] * fac + add)
C = lambda fac: (lambda M: M['cells'][0].__setitem__('C', M['cells'][0]['C'] * fac))
iF = {n: [i for i, c in enumerate(D[n]['cells']) if 'final' in c] for n in D}; iE = {n: [i for i, c in enumerate(D[n]['cells']) if 'empty' in c] for n in D}
T = [('n=3 unchanged', 3, 0, None), ('n=3 C - 5%', 3, 0, C(.95)), ('n=3 B1 + 0.002', 3, 0, sc('B1', 0, 1, .002)), ('n=3 eps = 9', 3, 0, sc('near', 0, 0, 9.)), ("n=3 c' + 0.5", 3, 1, sc('near', 2, 1, .5)), ('n=3 lambda_b = 1.3 in the first cell', 3, 0, sc('cell', 1, 0, 1.3)),
     ('n=4 unchanged', 4, iF[4][0], None), ('n=4 C - 5%', 4, iF[4][0], C(.95)), ('n=4 m0 x 2.5', 4, iF[4][0], sc('final', 0, 2.5)), ('n=4 k + 0.05', 4, iF[4][1], sc('z', 1, 1, .05)), ('n=4 empty: lambda_a - 0.05', 4, iE[4][0], sc('cell', 0, 1, -.05)), ('n=4 near, C - 5%', 4, 4, C(.95)),
     ('n=5 unchanged', 5, iF[5][3], None), ('n=5 C - 8%', 5, iF[5][3], C(.92)), ('n=5 m0 x 2.5', 5, iF[5][3], sc('final', 0, 2.5)), ('n=5 B1 + 0.003', 5, iF[5][3], sc('B1', 0, 1, .003)), ('n=5 near, eps = 3', 5, 2, sc('near', 0, 0, 3.)), ('n=5 empty: N_b + 0.02', 5, iE[5][0], sc('cell', 3, 1, .02)),
     ('n=5 A_8 - 0.1', 5, iF[5][3], lambda M: M['joint']['8'][0].__setitem__(0, M['joint']['8'][0][0] - .1)), ('n=5 m1 with the wrong sign', 5, iF[5][3], sc('final', 1, -1)), ('n=5 negative multiplier', 5, iF[5][3], lambda M: M['cells'][0]['final'][2].__setitem__(0, -1e-6))]
print('# Curated by Paata Ivanisvili')
for name, n, i, f in T: print('%-40s %s' % (name, 'REJECTED' if one(n, i, f) else 'accepted'))
for n, i in ((4, iF[4][2]), (4, 2)): M = copy.deepcopy(D[n]); M['cells'].pop(i); r = run(M); print('n=%d cell %d removed: %s, gap found: %s' % (n, i, r[2], r[1]))
