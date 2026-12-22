# Curated by Paata Ivanisvili
# test of verify6.cpp: damaged certificates must be rejected.  Usage: mutate6.py <binary> <certificates.json> <scratch folder>
import json, subprocess, copy, sys
V, S = sys.argv[1], sys.argv[3]; D = json.load(open(sys.argv[2]))
def run(M):
    json.dump(M, open(S + '/mut6.json', 'w')); t = subprocess.run(['python3', 'convert6.py', S + '/mut6.json'], capture_output=True, text=True).stdout
    r = subprocess.run([V], input=t, capture_output=True, text=True).stdout.strip().split('\n'); return any('FAILED' in x or 'ERROR' in x or x.endswith('NO') for x in r), [x for x in r if 'GAP' in x], r
def one(i, f): M = [copy.deepcopy(D[i])]; f(M[0]) if f else None; return run(M)[0]
kind = lambda c: 'range' if 'range' in c else 'empty' if 'empty' in c else ('F' if 'F' in c else 'D') + ('b' if c['broad'] else ''); I = {k: [i for i, c in enumerate(D) if kind(c) == k] for k in ('range', 'empty', 'F', 'Fb', 'D', 'Db')}
sc = lambda key, k, fac=1., add=0.: (lambda c: c[key].__setitem__(k, c[key][k] * fac + add)); eta = lambda key, fac: (lambda c: c[key].__setitem__(1, [x * fac for x in c[key][1]])); wts = lambda key, fac: (lambda c: c[key].__setitem__(2, [[i, j, x * fac] for i, j, x in c[key][2]]))
print('# Curated by Paata Ivanisvili'); print({k: len(v) for k, v in I.items()}); g = I['Fb'][len(I['Fb']) // 2]; f = I['F'][0]; d = I['D'][5]; e = I['Db'][0]; z = [i for i in I['empty'] if D[i]['cell'][4]][0]
T = [('unchanged Fb', g, None), ('unchanged F', f, None), ('unchanged D', d, None), ('unchanged Db', e, None), ('unchanged empty', z, None), ("Fb: C'' - 3%", g, sc('maj', 2, .97)), ('Fb: delta x 0', g, sc('maj', 0, 0.)), ('Fb: beta changes its sign', g, sc('maj', 1, -1.)), ('Fb: c + 20%', g, sc('p', 0, 1.2)), ("Fb: c' + 20%", g, sc('p', 2, 1.2)), ('Fb: m1 of F + 5%', g, sc('F', 0, 1.05)),
     ('Fb: multipliers of F - 3%', g, eta('F', .97)), ('Fb: weights of F x 1.3', g, wts('F', 1.3)), ('Fb: weights of F x 0', g, wts('F', 0.)), ('Fb: N0 + 5%', g, lambda c: c['fin'].__setitem__('N0', c['fin']['N0'] * 1.05)), ('Fb: w0 + 0.1', g, lambda c: c['fin'].__setitem__('w0', c['fin']['w0'] + .1)), ('Fb: lambda_b + 1%', g, sc('cell', 1, 1.01)), ('Fb: N_b + 1%', g, sc('cell', 3, 1.01)), ('Fb: N_a - 1%', g, sc('cell', 2, .99)),
     ('Fb: negative multiplier', g, lambda c: c['F'][1].__setitem__(0, -1e-9)), ('Fb: certificate F removed', g, lambda c: (c.pop('F'), c.pop('fin'))), ("F: C'' - 3%", f, sc('maj', 2, .97)), ('F: multipliers of F + 5%', f, eta('F', 1.05)), ('F: theta x 0.5', f, lambda c: c['fin'].__setitem__('th', c['fin']['th'] * .5)), ('D: multipliers of D - 20%', d, eta('D', .8)), ('D: m1 of T + 50%', d, sc('T', 0, 1.5)), ('D: lambda_a - 1%', d, sc('cell', 0, .99)),
     ('Db: multipliers of T - 5%', e, eta('T', .95)), ('Db: weights of T x 0', e, wts('T', 0.)), ('empty: N_b + 2%', z, sc('cell', 3, 1.02)), ('empty: m1 + 10%', z, sc('empty', 0, 1.1))]
for name, i, h in T: print('%-32s %s' % (name, 'REJECTED' if one(i, h) else 'accepted'), flush=True)
a = I['range'][3]; b = I['range'][4]; block = D[a:b]
for name, M in (('one lambda interval', block), ('the same without its third cell', block[:3] + block[4:]), ('the same without the first cell', block[:1] + block[2:]), ('two lambda intervals without the one between', D[I['range'][2]:a] + D[b:I['range'][5]])): r = run(M); print('%-44s %s %s' % (name, r[2][-1], [x[:60] for x in r[1]]), flush=True)
