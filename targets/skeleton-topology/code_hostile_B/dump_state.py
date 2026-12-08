"""Run the constructor's certification in-process and pickle its state (tubes, cones, grid) to /tmp for inspection.
Usage (from a scratch copy of code_B): python3 dump_state.py /tmp/hb_state.pkl"""
import sys, pickle
out = sys.argv[1]
sys.argv = ['cert_theta.py', '/tmp/hb_dump_log.txt']
ns = {'__name__': '__main__'}
exec(compile(open('cert_theta.py').read(), 'cert_theta.py', 'exec'), ns)
keep = {k: ns[k] for k in ('crit', 'zer', 'TRAP', 'KR', 'TUBES', 'CONES', 'W', 'mark', 'EXTRA', 'tmp', 'FAIL',
                            'HG', 'X0', 'X1', 'Y1', 'NX', 'NY', 'wval')}
keep['TUBES'] = {k: [list(map(complex, q)) for q in v] for k, v in ns['TUBES'].items()}
keep['CONES'] = {k: (complex(v[0]), complex(v[1]), v[2], v[3], [complex(p) for p in v[4]]) for k, v in ns['CONES'].items()}
pickle.dump(keep, open(out, 'wb'))
print('saved', out, 'FAIL =', ns['FAIL'])
