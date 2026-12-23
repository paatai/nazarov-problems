# Curated by Paata Ivanisvili
# Paper audit 1: negative controls for third_verify.py and third_cover.py.   Usage: python3 negative_controls_third.py DIRECTORY_WITH_THE_CERTIFICATES
import sys, copy, subprocess, third_verify as T
D = sys.argv[1]
for n, j in ((6, 0), (6, 60), (9, 1), (9, 120)):
    C = T.read('%s/certs_n%d.txt' % (D, n))[j]; out = []
    for name, ch in (('unchanged', {}), ('1.06 R, r/1.06', dict(R=1.06*C['R'], r=C['r']/1.06)), ('2 Z', dict(Z=2*C['Z'])), ('0.9 sigma', dict(s=[.9*x for x in C['s']])), ('wrong mark', dict(near=1 - C['near']))):
        c = copy.deepcopy(C); c.update(ch); r = T.verify(c, 40000); out.append('%s: %s' % (name, 'proved' if r[0] else 'not proved (%s)' % r[1].split(' at')[0]))
    print('n = %d, element %d: ' % (n, j) + '; '.join(out), flush=True)
t = open(D + '/certs_n6.txt').read().split('\n'); L = [l for l in t if not l.startswith('#')]; W = ' '.join(L).split(); p = 0; B = []
while p < len(W): n, k, e, I, J, M = map(int, W[p:p+6]); q = p + 60 + 3*I + 2*J + 3*M; B.append(' '.join(W[p:q])); p = q
for k in (0, 1, 20, 45, 70, 95, 115):
    open('/tmp/neg3.txt', 'w').write('\n'.join(b for i, b in enumerate(B) if i != k)); o = subprocess.run(['python3', 'third_cover.py', '/tmp/neg3.txt'], capture_output=True, text=True); print('n = 6 without element %d: %s' % (k, 'covered' if 'EVERYTHING' in o.stdout else 'not covered' if 'NOT COVERED' in o.stdout else o.stderr[-80:].strip()), flush=True)
