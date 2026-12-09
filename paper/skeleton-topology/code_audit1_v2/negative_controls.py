"""Paper audit 1 (version 2), scratch check: negative controls for cert_theta.py.  Each control copies code/ to a
scratch folder, makes ONE textual edit (asserted to occur exactly once), reruns the certificate and records the
reported failures.  Every control must end with RESULT: NOT CERTIFIED.
usage: python3 negative_controls.py PATH_TO_code SCRATCH_DIR OUT.txt"""
import sys, os, shutil, subprocess, time

src, scratch, out_path = (os.path.abspath(x) for x in sys.argv[1:4])
CONTROLS = [
    ('N1 s2 guess moved to v (type check of s2, K1)', 'cert_theta.py',
     "'s2': 4.763096,", "'s2': 5.055160,"),
    ('N2 saddle uniqueness disks shrunk to radius 1e-6 (exact box_in_disk, K3)', 'cert_theta_W.py',
     "    r = 0.04\n", "    r = 1e-6\n"),
    ('N3 P1 extended back over the saddle (distance check over P1, K2)', 'cert_theta.py',
     "eta, etap, H0 = 0.15 * A, 0.4 * A, 2.0 * kap * A", "eta, etap, H0 = 1.5 * A, 0.4 * A, 2.0 * kap * A"),
    ('N4 centre of the zero a shifted by 3e-10 (Krawczyk test for zeros)', 'cert_theta.py',
     "zer['b'] = complex(zer['b'].real, 0.0)", "zer['b'] = complex(zer['b'].real, 0.0); zer['a'] += 3e-10"),
    ('N5 (C6) tested on the vertical line through s1 instead of Re a', 'cert_theta_W.py',
     "x0 = zer['a'].real;", "x0 = crit['s1'].real;"),
]
OUT = open(out_path, 'w')
for name, fname, old, new in CONTROLS:
    d = os.path.join(scratch, name.split()[0])
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for f in ('ballg.py', 'cert_theta.py', 'cert_theta_W.py', 'g125_coeffs.txt'):
        shutil.copy(os.path.join(src, f), d)
    p = os.path.join(d, fname)
    txt = open(p).read()
    assert txt.count(old) == 1, (name, txt.count(old))
    open(p, 'w').write(txt.replace(old, new))
    t0 = time.time()
    r = subprocess.run(['timeout', '900', sys.executable, 'cert_theta.py', 'log.txt'], cwd=d,
                       capture_output=True, text=True)
    log = open(os.path.join(d, 'log.txt')).read() if os.path.exists(os.path.join(d, 'log.txt')) else ''
    res = [l for l in log.splitlines() if l.startswith('RESULT') or l.startswith('ALL FAILURES')]
    k2 = [l.strip() for l in log.splitlines() if 'no critical point in P1 and pieces: False' in l]
    line = '%s: exit %d, %.0f s; %s%s' % (name, r.returncode, time.time() - t0, ' | '.join(res) or 'no RESULT line (crash)',
                                         ('; K2 lines with False: %d' % len(k2)) if k2 else '')
    print(line, flush=True); OUT.write(line + '\n'); OUT.flush()
    if not res:
        OUT.write('   stderr tail: ' + r.stderr.strip().splitlines()[-1] + '\n')
