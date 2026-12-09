"""Audit 2 (v2) harness: runs code/cert_theta.py unchanged in this process (output to /tmp) and pickles the
certified objects (centres, cones, P1, tube pieces, grid marks, W, extra squares) to /tmp/a2v2_objects.pkl.
Run from a copy of code/:  python3 dump_objects.py"""
import sys, pickle
sys.argv = ['cert_theta.py', '/tmp/a2v2_cert_theta_harness.txt']
g = {'__name__': '__main__'}
exec(compile(open('cert_theta.py').read(), 'cert_theta.py', 'exec'), g)
out = {k: g[k] for k in ('crit', 'zer', 'TRAP', 'KR', 'PAR', 'FAIL', 'mark', 'W', 'EXTRA', 'NX', 'NY', 'HG', 'X0', 'X1', 'Y1')}
out['CONES'] = {k: (complex(v[0]), complex(v[1]), v[2], v[3], [complex(z) for z in v[4]]) for k, v in g['CONES'].items()}
out['TUBES'] = {k: [[complex(z) for z in q] for q in v] for k, v in g['TUBES'].items()}
pickle.dump(out, open('/tmp/a2v2_objects.pkl', 'wb'))
print('dumped; FAIL =', g['FAIL'])
