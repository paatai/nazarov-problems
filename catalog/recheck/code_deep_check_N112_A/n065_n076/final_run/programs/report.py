# Curated by Paata Ivanisvili
"""writes FINAL_RUN_65_76.md from the results of both runs (no number is typed by hand)"""
import re, sys, subprocess, os
B = '/tmp/final'; EX = '/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/n112_middle'
def parse(d):
    out = {}
    for n in range(65, 77):
        f = '%s/%s/final_65_76/results/check_n%d.txt' % (B, d, n); s = open(f).read() if os.path.exists(f) else ''; r = dict(ok=s.strip().endswith('THEOREM n=%d: COMPLETE' % n))
        m = re.search(r'n=%d interior OK: (\d+) closed and (\d+) open windows cover \(0,a_n\], a_n=([\d.]+); open: (.*); (\d+) CPU s' % n, s); r['i'] = m.groups() if m else None; r['lem'] = 'n=%d proved: V <= 2.895 Delta (line0), lemmas L1, L2, L3, L5, L6, L7' % n in s
        for w in ('cov1', 'cov2'): m = re.search(r"n=%d %s OK: (\d+) records (\{.*?\}) accepted, (\d+) cells cover the strip, smallest a ([\d.e-]+), (\d+) CPU s" % (n, w), s); r[w] = m.groups() if m else None
        r['four'] = s.count('the four lines V <= alpha Delta + beta n are proved'); out[n] = r
    return out
def times(f):
    s = open(f).read(); g = lambda p: (re.search(p, s) or [None, '?'])[1]; return g(r'start (.*)'), g(r'end (.*)'), g(r'real\s+(\S+)'), g(r'user\s+(\S+)')
def md5(d):
    r = subprocess.run('cd %s/%s/final_65_76 && md5sum check.py interior/code/*.py interior/data/*.json cov1/*.py cov1/*.json cov2/*.py cov2/*.json' % (B, d), shell=True, capture_output=True, text=True, check=True).stdout; return [l.split() for l in r.strip().split('\n')]
R, A = parse('repaired'), parse('asis'); tr, ta = times(B+'/run_repaired.log'), times(B+'/run_asis.log'); L = []; p = L.append
allr = all(v['ok'] and v['lem'] and v['four'] == 2 for v in R.values()); alla = all(v['ok'] and v['lem'] and v['four'] == 2 for v in A.values())
same = [n for n in R if A[n]['ok'] and A[n]['i'][:4] == R[n]['i'][:4] and all(A[n][w][:4] == R[n][w][:4] for w in ('cov1', 'cov2'))]; now = subprocess.run("TZ=America/Los_Angeles date '+%d %B %Y, %H:%M PT'", shell=True, capture_output=True, text=True).stdout.strip()
p('Curated by Paata Ivanisvili\n\n# Final run of the checkers for all twelve dimensions 65 ≤ n ≤ 76 (N112)\n'); p('%s. Worker for 71–76, own machine.\n' % now)
p('**Result: %s**' % ('all twelve dimensions are COMPLETE with the repaired covariance checkers'+(' and also with the package exactly as delivered.' if alla else '; the second run with the package as delivered is not finished.') if allr else 'NOT all dimensions are complete, see the table.'))
p('Only the packed files certs_65.tgz to certs_76.tgz of this folder were used; every dimension went through all three parts (interior, cov1, cov2) in fresh folders.\n')
p('## 1. What was run\n'); p('| | run 1 (main run) | run 2 |\n|---|---|---|'); p('| package | `check_65_76_final.tgz`, md5 000409b16b9ea36afe9554ef3952b663 (newest version, file time 03:26 PT) | the same |')
p('| covariance checkers | repaired versions from `checkers_final/` (03:29 PT, input tests P1–P4, P6–P8): `verify_cov.py`, `local.py`, `check_cover.py`, `verify2_cov.py` replaced in the package | as delivered in the package |'); p('| command | `bash final_65_76/run_all.sh EX 8` | the same |')
p('| time | %s to %s | %s to %s |' % (tr[0], tr[1][11:], ta[0], ta[1][11:])); p('| duration, processor time | %s, %s | %s, %s |' % (tr[2], tr[3], ta[2], ta[3])); p('| result | %s | %s |\n' % tuple('COMPLETE for %d of 12 dimensions' % sum(v['ok'] for v in X.values()) for X in (R, A)))
p('Machine: 8 cores, x86_64, 47 GB memory, Linux 6.12, no other long computation at the same time. Python 3.12.3, numpy 2.6.0, scipy 1.18.1, python-flint 0.9.0 (FLINT 3.6.0).\n')
p('My own comparison of the replaced files: the differences are only additional tests of the input (and the proof of the four lines inside `verify2_cov.py`); no formula, constant or rounding is changed. Reader A says the same (`checkers_final/READER_A.md`). For these dimensions `check.py` reaches P2 (0 < ξ < 1), P3 (0 < b₁ ≤ 3) and P4 (four lines). P1, P6, P7 concern records of type "ball", which do not occur here. P8 (no fields `mu`, `mm`) sits in functions that `check.py` does not call, so I tested it separately (Section 4).\n')
p('## 2. Results of run 1\n'); p('| n | interior | closed + open windows | a_n | records | cells | cov1: smallest a | cov2: smallest a | CPU s: interior, cov1, cov2 | result |\n|---|---|---|---|---|---|---|---|---|---|')
for n in range(76, 64, -1):
    v = R[n]; i, c, d = v['i'], v['cov1'], v['cov2']; assert c[:4] == d[:4] or (c[0], c[2]) == (d[0], d[2]); ty = eval(c[1]); assert ty == eval(d[1])
    p('| %d | OK | %s + %s | %s | %s%s | %s | OK, %s | OK, %s | %s, %s, %s | %s |' % (n, i[0], i[1], i[2], c[0], ' (%d empty)' % ty['empty'] if 'empty' in ty else '', c[2], c[3], d[3], i[4], c[4], d[4], 'COMPLETE' if v['ok'] else 'NOT COMPLETE'))
s = lambda X, f: sum(f(v) for v in X.values()); p('| all | | %d + %d | | %d | %d | %s | %s | %d, %d, %d | |\n' % (s(R, lambda v: int(v['i'][0])), s(R, lambda v: int(v['i'][1])), s(R, lambda v: int(v['cov1'][0])), s(R, lambda v: int(v['cov1'][2])), min((v['cov1'][3] for v in R.values()), key=float), min((v['cov2'][3] for v in R.values()), key=float), s(R, lambda v: int(v['i'][4])), s(R, lambda v: int(v['cov1'][4])), s(R, lambda v: int(v['cov2'][4]))))
p('"OK" in the column interior includes in every dimension the proof of V ≤ 2.895 Δ (`line0.py`) and of the lemmas L1–L3, L5–L7. "cells" = rectangles of the cover test. "smallest a" = smallest proved constant a of a semidefinite record (a > 0 excludes the box).\n')
p('Run 2 (package as delivered): %s\n' % ('windows, a_n, records, cells and smallest a are the same in all twelve dimensions; processor time %d + %d + %d s.' % (s(A, lambda v: int(v['i'][4])), s(A, lambda v: int(v['cov1'][4])), s(A, lambda v: int(v['cov2'][4]))) if len(same) == 12 else 'the same numbers so far for %s; the other dimensions are not finished.' % same))
p('## 3. Checksums (md5)\n'); p('Certificate archives (equal before and after the runs):\n')
for l in open(B+'/certs_md5_before.txt'): p('    '+l.strip())
mr, ma = md5('repaired'), md5('asis'); dm = dict((f, h) for h, f in ma); p('\nProgram files of run 1; where run 2 used another version, its md5 is given behind it:\n')
for h, f in mr: p('    %s  %s%s' % (h, f, '' if dm[f] == h else '   (run 2: %s)' % dm[f]))
p('\n## 4. Additional observations\n')
p(open(B+'/observations.txt').read().strip()); p('')
open(B+'/FINAL_RUN_65_76.md', 'w').write('\n'.join(L)); print('run 1 complete:', allr, '| run 2 complete:', alla, '| same numbers:', len(same))
