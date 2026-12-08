"""Negative controls for the constructor's certificate: each test makes one deliberate defect in a scratch copy of
code_B and reruns it; the certificate must then report NOT CERTIFIED (or crash on an assertion).
Usage: python3 perturb.py SRC_DIR WORK_DIR TEST_NAME   (writes WORK_DIR/TEST_NAME/out.txt)"""
import sys, os, shutil, subprocess

SRC, WORK, NAME = sys.argv[1], sys.argv[2], sys.argv[3]

# (file, old, new): one textual edit per test
TESTS = {
    # shift one interior gate of the s1->v tube sideways by 0.004 (more than the gate half-width 0.003)
    'shift_gate': ('cert_theta.py',
                   "    last = gates[-1]\n",
                   "    if (s, tg) == ('s1', 'v'):\n"
                   "        k_ = len(gates) // 2; G_ = gates[k_]; d_ = 0.004j * G_[3]\n"
                   "        gates[k_] = (G_[0] + d_, G_[1] + d_) + tuple(G_[2:])\n"
                   "    last = gates[-1]\n"),
    # wrong saddle centre: move s1 by 1e-8 after Newton (Krawczyk square has half-width 1e-10)
    'wrong_saddle': ('cert_theta.py',
                     "zer = {k: newton_zero(z) for k, z in zero0.items()}\n",
                     "crit['s1'] += 1e-8\nzer = {k: newton_zero(z) for k, z in zero0.items()}\n"),
    # flip the inward normal of the left walls of all tube pieces
    'flip_wall': ('cert_theta.py',
                  "okl = okg and seg_ok(Ga[1], Gb[1], -1)",
                  "okl = okg and seg_ok(Ga[1], Gb[1], +1)"),
    # remove the uniqueness disk of s2 from the exclusion step
    'drop_unidisk_s2': ('cert_theta_W.py',
                        "UNI_Z = {}\n",
                        "UNI_C.pop('s2')\nUNI_Z = {}\n"),
    # cone at s1 ten times longer (A = 0.15)
    'long_cone': ('cert_theta.py',
                  "PAR = {'s1': (0.05, 0.015),",
                  "PAR = {'s1': (0.05, 0.15),"),
    # tiny change of one coefficient in the Arb polynomial only (the float model used to find centres is unchanged)
    'coef_1e-24': ('ballg.py',
                   "    P = acb_poly([acb(x) for x in _coef])\n",
                   "    _c2 = list(_coef); _c2[30] += 1e-24\n    P = acb_poly([acb(x) for x in _c2])\n"),
    # trapping disk at v too large
    'big_trap_v': ('cert_theta.py',
                   "TRAP = {'m': 0.1, 'v': 0.08, 'u': 0.1}",
                   "TRAP = {'m': 0.1, 'v': 0.3, 'u': 0.1}"),
}

d = os.path.join(WORK, NAME)
shutil.rmtree(d, ignore_errors=True)
shutil.copytree(SRC, d, ignore=shutil.ignore_patterns('*.txt', '__pycache__'))
shutil.copy(os.path.join(SRC, 'g125_coeffs.txt'), d)
f, old, new = TESTS[NAME]
p = os.path.join(d, f)
src = open(p).read()
assert src.count(old) == 1, (NAME, 'edit anchor not unique/found')
open(p, 'w').write(src.replace(old, new))
r = subprocess.run(['python3', 'cert_theta.py', 'log.txt'], cwd=d, capture_output=True, text=True, timeout=880)
log = open(os.path.join(d, 'log.txt')).read() if os.path.exists(os.path.join(d, 'log.txt')) else ''
res = [l for l in log.splitlines() if l.startswith('RESULT') or l.startswith('ALL FAILURES')]
with open(os.path.join(d, 'out.txt'), 'w') as fh:
    fh.write('test %s: returncode %d\n' % (NAME, r.returncode))
    fh.write('\n'.join(res) + '\n')
    fh.write('stderr tail: ' + r.stderr[-600:] + '\n')
print(NAME, r.returncode, res, r.stderr[-300:])
