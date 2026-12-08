"""Phase 2, evidence only [numerical]: successive differences of the high-precision coefficient vectors c^(M) (hp_gn.py),
in max norm and in the analytic weight e^{k/4}, plus sum_k |c_k| (an exact upper bound for max rho).
Usage: python hp_cauchy.py delta1 delta2 ...
"""
import sys
import glob
import re
from mpmath import mp, mpf

mp.dps = 160
for d in sys.argv[1:]:
    files = [f for f in glob.glob(f"hp_gn_coeffs_d{d}_M*.txt") if re.search(r"_M\d+\.txt$", f)]
    C = {}
    for f in files:
        M = int(re.search(r"_M(\d+)\.txt$", f).group(1))
        C[M] = {}
        for line in open(f):
            if line.strip() and not line.startswith("#"):
                k, v = line.split()
                C[M][int(k)] = mpf(v)
    Ms = sorted(C)
    print(f"# delta={d}")
    for a, b in zip(Ms[:-1], Ms[1:]):
        dif = [abs(C[b].get(k, 0) - C[a].get(k, 0)) for k in range(0, b + 1, 2)]
        wd = [x * mp.e ** (mpf(2 * i) / 4) for i, x in enumerate(dif)]
        print(f"M={a:3d}->{b:3d}: max_k |c_k^(M') - c_k^(M)| = {mp.nstr(max(dif), 3):>9}   with weight e^(k/4): {mp.nstr(max(wd), 3):>9}")
    M = Ms[-1]
    print(f"M={M}: sum_k |c_k| = {mp.nstr(sum(abs(v) for v in C[M].values()), 8)}  (so max rho < this)")
