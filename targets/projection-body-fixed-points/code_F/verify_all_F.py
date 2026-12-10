"""Re-run every verification of constructor F.  Usage: python3 verify_all_F.py [--quick]   (--quick skips n = 8, 9 files)
Each certificate is checked by the stand-alone verify_F.py; the uniform certificate is instantiated for N = 2..8 lines and each
instance is checked by verify_F.py; then the consistency and general-N checks run.  Prints ALL F VERIFICATIONS PASS."""
import os
import sys
import subprocess
import tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
quick = '--quick' in sys.argv


def run(args, timeout=3600):
    r = subprocess.run([PY] + args, cwd=HERE, capture_output=True, text=True, timeout=timeout)
    return r.returncode, r.stdout.strip().splitlines()


def qline(out):
    return next((s.split(';')[0] + ';' + s.split(';')[2] for s in out if s.startswith('Q:')), '')


ok = True
files = ['cert_P5_free.json', 'cert_P5_free_homog.json', 'cert_P5_orbit.json', 'cert_P6_orbit.json', 'cert_P7_orbit.json']
if not quick:
    files += ['cert_P8_orbit.json', 'cert_P9_orbit.json']
for f in files:
    rc, out = run(['verify_F.py', f])
    good = rc == 0 and out and out[-1] == 'VERIFIED'
    ok &= good
    print(f'{f}: {qline(out)} | {out[-1] if out else rc}', flush=True)
with tempfile.TemporaryDirectory() as tmp:
    for N in range(2, 9):
        inst = os.path.join(tmp, f'uniform_N{N}.json')
        run(['uniform_instance.py', 'cert_uniform.json', str(N), inst])
        rc, out = run(['verify_F.py', inst])
        good = rc == 0 and out and out[-1] == 'VERIFIED'
        ok &= good
        print(f'cert_uniform.json instantiated for N = {N} lines (n = {N + 1}): {qline(out)} | {out[-1] if out else rc}',
              flush=True)
for script, token in (('check_sysF.py', 'ALL CHECKS PASS'), ('crosscheck_F.py', 'ALL CROSS-CHECKS PASS'),
                      ('crosscheck_general.py', 'ALL GENERAL CHECKS PASS'), ('check_uniform.py', 'ALL UNIFORM CHECKS PASS'),
                      ('check_affine_N9.py', 'AFFINE PREDICTION CONFIRMED')):
    rc, out = run([script])
    good = rc == 0 and out and out[-1] == token
    ok &= good
    print(f'{script}: {out[-1] if out else rc}', flush=True)
print('ALL F VERIFICATIONS PASS' if ok else 'SOME F VERIFICATION FAILED')
