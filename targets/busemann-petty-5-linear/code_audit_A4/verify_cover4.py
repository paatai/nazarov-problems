# Curated by Paata Ivanisvili
# ../code_audit_A2/verify_cover.py with one more elementary reason for an empty box: E rho^{n+2} <= R^3 E rho^{n-1} = R^3.  (The other bound for E rho^{n+2} in that program
# is not available if v0 is as large as R.)   usage: python3 verify_cover4.py verify_certs4_n11.txt
import sys, os, re, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_audit_A2'))
import verify_cover as V
class Geo4(V.Geo):
    def moment_max(s, R, v2):
        m, t = super().moment_max(R, v2), (R**3).upper(); return t if m is None or t < m else m
V.Geo = Geo4
if __name__ == "__main__":
    L = []
    for l in open(sys.argv[1]):
        m = re.match(r"\d+ n=(\d+) near=(\d) c=\[(\S+),(\S+)\] r=(\S+) R=(\S+) : VERIFIED", l)
        if m: L.append((int(m[1]),)+tuple(float(m[i]) for i in (3, 4, 5, 6)))
    print("# Curated by Paata Ivanisvili"); t0 = time.time()
    for n in sorted(set(x[0] for x in L)): V.cover(n, [x[1:] for x in L if x[0] == n]); print("# %.0f s" % (time.time()-t0))
