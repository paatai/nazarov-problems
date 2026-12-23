# Curated by Paata Ivanisvili
# test of verify5.cpp: damaged certificates must be rejected
import json, subprocess, copy, sys
L = json.load(open('../code_A2/p8_n5_certificates.json')); V = sys.argv[1]
def run(M):
    json.dump(M, open('/tmp/work/n113_p8n5/m.json', 'w')); t = subprocess.run(['python3', 'convert5.py', '/tmp/work/n113_p8n5/m.json'], capture_output=True, text=True).stdout
    r = subprocess.run([V], input=t, capture_output=True, text=True).stdout.strip().split('\n'); return r[-1], [x for x in r if 'FAILED' in x or 'GAP' in x]
iF = [i for i, c in enumerate(L) if 'final' in c and c['final'][0][0] == 'F']; iD = [i for i, c in enumerate(L) if 'final' in c and c['final'][0][0] != 'F']; iE = [i for i, c in enumerate(L) if 'empty' in c]; iS = [i for i in iF if L[i]['steps']]
def edit(i, f): c = copy.deepcopy(L[i]); f(c); return [L[0]] * 0 + [c]
tests = [('region: B_Q x 0.9', 0, lambda c: c['far'][0].__setitem__(0, .9 * c['far'][0][0])), ('region: B_sigma x 0.9', 0, lambda c: c['far'][2].__setitem__(0, .9 * c['far'][2][0])), ("region: C' - 2%", 0, lambda c: c['region'].__setitem__('C', .98 * c['region']['C'])), ('region: gamma x 1.1', 0, lambda c: c['region']['g'].__setitem__(0, 1.1 * c['region']['g'][0])),
         ('region: lambda_1 = 1.012', 0, lambda c: c['cell'].__setitem__(1, 1.012)), ('region: kappa = 0.9', 0, lambda c: c['region'].__setitem__('kappa', .9)), ("cell F: C' - 1%", iF[10], lambda c: c.__setitem__('C', .99 * c['C'])), ('cell F: m0 x 4', iF[10], lambda c: c['final'][0][2].__setitem__('m0', 4 * c['final'][0][2]['m0'])),
         ('cell F: T x 0.95', iF[10], lambda c: c['T'].__setitem__(0, .95 * c['T'][0])), ('cell F (steps): st + 0.01', iS[5], lambda c: c.__setitem__('st', [t + .01 for t in c['st']])), ('cell F: alpha + 0.001', iF[20], lambda c: c['final'][0][2].__setitem__('al', c['final'][0][2]['al'] + .001)), ('cell D: D1 x 1.1', iD[5], lambda c: c['D1'].__setitem__(0, 1.1 * c['D1'][0])),
         ('cell: K_4 x 0.97', iF[3], lambda c: c['K'].__setitem__(2, .97 * c['K'][2])), ('empty: lambda_a - 0.02', iE[0], lambda c: c['cell'].__setitem__(0, c['cell'][0] - .02)), ('cell: b x 0.8', iF[8], lambda c: c['b'].__setitem__(0, .8 * c['b'][0]))]
for name, i, f in tests: r = run(edit(i, f)); print('%-28s %s' % (name, 'accepted (only coverage missing)' if not any('FAILED' in x for x in r[1]) else 'REJECTED'))
M = [c for c in L if tuple(c['cell'][:2]) != tuple(L[40]['cell'][:2])]; print('one lambda interval removed  ', run(M))
