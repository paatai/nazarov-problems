# Curated by Paata Ivanisvili
"""Check 1 of PLANAR_LOWER.md: the finer run (out/e06_high2.txt) covers all cells that the coarse run left (out/e06_high_left1.txt).
A copy of pl_refine.cpp that also prints every cell that it treats is compiled and run; then the cover is checked exactly (all numbers are doubles).
Parts with R < rho0 are impossible and need no cover."""
import subprocess, os, tempfile
T = tempfile.mkdtemp(); s = open('pl_refine.cpp').read(); a = '        cells++; bool useP = h.usable;'; assert s.count(a) == 1
s = s.replace(a, '        fprintf(stderr, "%.17g %.17g %.17g %.17g %.17g %.17g\\n", r0w[0], r0w[1], Rw[0], Rw[1], lo(q0), up(q1));\n'+a); open(T+'/l.cpp', 'w').write(s)
subprocess.check_call(('g++ -O3 -march=native -ffp-contract=off -std=c++17 -frounding-math -fno-fast-math -o %s/l %s/l.cpp -lflint -lm' % (T, T)).split(), stderr=subprocess.DEVNULL)
r = subprocess.run((T+'/l 0.06 0.018 0.00125 0.01 0 1 0 1.08 1.2114 5e-5 0.01 out/e06_high_left1.txt '+T+'/left').split(), capture_output=True, text=True); print(r.stdout.strip())
C = [tuple(map(float, l.split())) for l in r.stderr.splitlines()]; B = [tuple(map(float, l.split())) for l in open('out/e06_high_left1.txt')]
def cuts(lo, hi, pts):
    p = sorted({lo, hi} | {x for x in pts if lo < x < hi}); return list(zip(p, p[1:]))
tot = imp = bad = 0
for b in B:
    near = [c for c in C if c[0] < b[1] and c[1] > b[0] and c[2] < b[3] and c[3] > b[2] and c[4] < b[5] and c[5] > b[4]]
    X, Y, Z = (cuts(b[2*i], b[2*i+1], [c[2*i] for c in near]+[c[2*i+1] for c in near]) for i in range(3))
    for x in X:
        for y in Y:
            for z in Z:
                tot += 1
                if x[0] >= y[1]: imp += 1; continue
                if not any(c[0] <= x[0] and c[1] >= x[1] and c[2] <= y[0] and c[3] >= y[1] and c[4] <= z[0] and c[5] >= z[1] for c in near): bad += 1
print("cells left by the coarse run %d, cells of the finer run %d; elementary boxes %d, impossible (R < rho0) %d, not covered %d; cells left by the finer run %d" % (len(B), len(C), tot, imp, bad, os.path.getsize(T+'/left')))
