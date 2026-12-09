"""Exact location of the genuine gaps of S(1) = C_a + C_b near 0 produced by first-level gaps (hostile audit).

For rho in W = (a/(1-2b), (1-2a)/b) (non-empty iff tau_a tau_b < 1) the first-level hulls of S(rho) leave the genuine gap
(a + rho b, min(rho(1-b), 1-a)).  Since S(1) cap [0, x] = a^n S(b^m/a^n) cap [0, x] for x = min(a^n, b^m), every (n, m) with
rho_n = b^m/a^n in W gives a genuine gap a^n (a + rho_n b, min(rho_n (1-b), 1-a)) of S(1).  Lists the first few, in exact
rationals.  The certificate claims S(1) contains [0.01, 1.98997]; consistency requires all these gaps to lie below 0.01.
"""
import sys
from fractions import Fraction as Fr
import math

def run(a, b, nmax=80, show=6):
    lo = a / (1 - 2 * b); hi = (1 - 2 * a) / b
    print("a=%s b=%s  window W=(%.6f, %.6f)  nonempty=%s" % (a, b, float(lo), float(hi), lo < hi))
    found = []
    for n in range(1, nmax + 1):
        # m with b^m/a^n in W:  m near n*log(a)/log(b)
        m0 = int(n * math.log(float(a)) / math.log(float(b)))
        for m in range(max(0, m0 - 2), m0 + 3):
            r = b ** m / a ** n
            if lo < r < hi:
                gl = a ** n * (a + r * b); gr = a ** n * min(r * (1 - b), 1 - a)
                found.append((n, m, r, gl, gr))
    for (n, m, r, gl, gr) in found[:show]:
        print("  n=%d m=%d rho_n=%.6f  gap of S(1): (%.6e, %.6e) width %.3e  below 0.01: %s" %
              (n, m, float(r), float(gl), float(gr), float(gr - gl), gr < Fr(1, 100)))
    print("  number of (n,m) with n<=%d: %d" % (nmax, len(found)))
    return found

for (a, b) in [(Fr(1413, 5000), Fr(751, 2000)), (Fr(283, 1000), Fr(3, 8))]:
    run(a, b)

if __name__ == "__main__" and len(sys.argv) > 1:
    # long search in floats for the main pair, exact confirmation of the first hit
    a = Fr(1413, 5000); b = Fr(751, 2000)
    la, lb = math.log(5000 / 1413), math.log(2000 / 751)
    lo, hi = a / (1 - 2 * b), (1 - 2 * a) / b
    llo, lhi = math.log(float(lo)), math.log(float(hi))
    hits = []
    for n in range(1, int(sys.argv[1])):
        x = n * la
        m = int(x / lb)
        for mm in (m - 1, m, m + 1):
            v = x - mm * lb
            if llo + 1e-12 < v < lhi - 1e-12:
                hits.append((n, mm, v))
        if len(hits) >= 3:
            break
    for (n, m, v) in hits:
        r = b ** m / a ** n
        assert lo < r < hi
        gl = a ** n * (a + r * b); gr = a ** n * min(r * (1 - b), 1 - a)
        print("main pair: n=%d m=%d rho_n=%.9f (exact check passed)  gap of S(1) at about 10^%.1f, width 10^%.1f" %
              (n, m, float(r), math.log10(float(gl)) if gl > 0 else -999, math.log10(float(gr - gl))))
