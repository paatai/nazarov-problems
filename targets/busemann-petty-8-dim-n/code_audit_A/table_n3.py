# Curated by Paata Ivanisvili
# n = 3: the rounded numbers of the table in Section 6 (C and 1 - B1 rounded up), and the largest eps that verify_audit accepts.  Usage: table_n3.py <binary> <scratch folder>
import json, subprocess, copy, sys
V, S = sys.argv[1], sys.argv[2]; D = json.load(open('../code_A/p8_short_n3.json'))
def run(M):
    json.dump(M, open(S + '/t3.json', 'w')); t = subprocess.run(['python3', 'convert.py', S + '/t3.json'], capture_output=True, text=True).stdout
    return subprocess.run([V], input=t, capture_output=True, text=True).stdout
print('# Curated by Paata Ivanisvili'); T = copy.deepcopy(D)
for c, C, d in zip(T['cells'], (6.995, 6.542, 6.241), (.01467, .01902, .01553)): c['C'] = C; c['B1'][0] = 1 - d
print('table with C = 6.995, 6.542, 6.241 and 1 - B1 = 0.01467, 0.01902, 0.01553, eps = 2:', run(T).strip().split('\n')[-1])
for i in range(3):
    best = 0
    for e in [2 + .1 * k for k in range(70)]:
        M = copy.deepcopy(D); M['cells'] = [M['cells'][i]]; M['cells'][0]['near'][0] = e
        if 'FAILED' in run(M): break
        best = e
    print('interval %d: accepted up to eps = %.1f' % (i + 1, best))
