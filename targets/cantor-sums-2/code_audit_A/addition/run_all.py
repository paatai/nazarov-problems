# Curated by Paata Ivanisvili
"""Addition to hostile audit A: certificates for the 27 rectangles (Q1 = 25 squares, Q2, Q3).
  python3 run_all.py verify      unpack certificates.tar.xz and run verifyQ on every rectangle (this is the proof; about 5 minutes of CPU time)
  python3 run_all.py search      find the sets L again with searchQ (floating point, not part of the proof), then verify"""
import subprocess, sys, os, tarfile, tempfile
here = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp()
for p in ('verifyQ', 'searchQ'): subprocess.check_call(['g++', '-O2', '-o', tmp + '/' + p, here + '/' + p + '.cpp'])
R = [('Q1_%d_%d' % (i, j), i, i + 20, j, j + 20, 100000) for i in range(28080, 28180, 20) for j in range(37690, 37790, 20)] + [('Q2', 28077, 28079, 37608, 37610, 100000), ('Q3', 282565, 282605, 375490, 375520, 1000000)]
if sys.argv[1] == 'verify':
    with tarfile.open(here + '/certificates.tar.xz') as t: t.extractall(tmp)
bad = 0
for n, a1, a2, b1, b2, D in R:
    f = tmp + '/' + n + '.txt'
    if sys.argv[1] == 'search':
        fine = n in ('Q1_28160_37690', 'Q3'); a, b, da, db = (a1 + a2) / 2 / D, (b1 + b2) / 2 / D, (a2 - a1) / 2 / D, (b2 - b1) / 2 / D
        subprocess.run([tmp + '/searchQ', '%.10g' % a, '%.10g' % b, '%.10g' % da, '%.10g' % db, '10240' if fine else '5120', '12' if fine else '11', '0.018', '24', '6', '5', '0.1', f, '0.02', '900'] + (['0.4195', '4.2505'] if n[1] == '1' else []), stdout=subprocess.DEVNULL)
    r = subprocess.run([tmp + '/verifyQ', f, str(a1), str(a2), str(b1), str(b2), str(D)], capture_output=True, text=True); print(n + ':\n' + r.stdout, flush=True); bad += r.returncode != 0
print('ALL %d RECTANGLES VERIFIED' % len(R) if bad == 0 else '%d RECTANGLES FAILED' % bad)
