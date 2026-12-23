# Curated by Paata Ivanisvili
"""Addition to hostile audit A, first proof: the slab method (interval_rect.cpp) for the rectangles Q1, Q2, Q3 of parameters (a,b).
Q1 = [0.2808,0.2818]x[0.3769,0.3779] is divided into 400 squares of side 5e-5; Q2 = [0.28077,0.28079]x[0.37608,0.37610] is done in one piece;
Q3 = [0.282565,0.282605]x[0.37549,0.37552] is divided into 12 squares of side 1e-5.
usage: python3 run_slab.py            (about 3 minutes; prints a summary and every failure)"""
import subprocess, os, tempfile, re
here = os.path.dirname(os.path.abspath(__file__)); exe = tempfile.mkdtemp() + '/interval_rect'
subprocess.check_call(['g++', '-O2', '-o', exe, here + '/interval_rect.cpp'])
def one(A1, A2, B1, B2, N):
    for Q in (4000, 8000, 16000):
        o = subprocess.run([exe, str(A1), str(A2), str(B1), str(B2), str(N), str(Q), '0.30119421', '3.33'], capture_output=True, text=True).stdout.strip()
        if o.endswith(' VERIFIED') and 'NOT' not in o: return Q, float(re.search(r'h=([0-9.]+)', o).group(1)), o
    return None, 0.0, o
total = 0
for name, a0, a1, b0, b1, st in (('Q1', 280800, 281800, 376900, 377900, 50), ('Q2', 280770, 280790, 376080, 376100, 20), ('Q3', 282565, 282605, 375490, 375520, 10)):
    hs = []; Qs = {}; bad = 0
    for a in range(a0, a1, st):
        for b in range(b0, b1, st):
            Q, h, o = one(a, a + st, b, b + st, 10 ** 6); hs.append(h); Qs[Q] = Qs.get(Q, 0) + 1
            if Q is None: bad += 1; print('FAILED', o, flush=True)
    total += bad
    print('%s = [%.6f,%.6f]x[%.6f,%.6f]: %d squares of side %g, failed %d, slab parameters used %s; C_a+C_b contains [1-h,1+h] with h = %.6f for all (a,b) in %s'
          % (name, a0 / 1e6, a1 / 1e6, b0 / 1e6, b1 / 1e6, len(hs), st / 1e6, bad, Qs, min(hs), name), flush=True)
print('ALL SQUARES VERIFIED' if total == 0 else '%d SQUARES FAILED' % total)
