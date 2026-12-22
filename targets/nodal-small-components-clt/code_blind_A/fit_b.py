"""Extrapolation T->0 of (nu(T)-nu(0))/T^4 and comparison with the sphere.
usage: fit_b.py planar.out sphere_20.out sphere_40.out ...
b_rho = (8/3) lim (nu(T)-nu(0))/T^4 ;  prediction of (b),(8.1): E[(N-EN)h_n]/n^2 = 576 b_rho log n + const(rho) + o(1).
"""
import re, sys
import numpy as np
txt = open(sys.argv[1]).read(); print(txt.split("\n")[0])
b = {}
for blk in txt.split("rho=")[1:]:
    rho = float(blk.split()[0]); nu = float(re.search(r"nu\(0\)=(\S+)", blk).group(1))
    T, y, s = [], [], []
    for m in re.finditer(r"T=(\S+).*?/nu\(0\)=\s*(\S+) \+- (\S+)", blk): T.append(float(m[1])); y.append(float(m[2])); s.append(float(m[3]))
    T, y, s = map(np.array, (T, y, s))
    def fit(cols):
        A = np.stack([T**k for k in cols], 1)/s[:, None]; c, *_ = np.linalg.lstsq(A, y/s, rcond=None); C = np.linalg.inv(A.T@A)
        return c, np.sqrt(np.diag(C)), ((A@c-y/s)**2).sum(), len(T)-len(cols)
    c, e, x, d = fit((4, 6, 8)); c2, e2, x2, d2 = fit((2, 4, 6, 8))
    b[rho] = (8/3*nu*c[0], 8/3*nu*e[0])
    print("rho=%-4g nu(0)=%.4e  fit T^4,T^6,T^8: c4=%.3f+-%.3f chi2=%.1f/%d   free T^2 term: c2=%.3f+-%.3f   b_rho=%.2e+-%.1e  576b=%.2f+-%.2f"
          % (rho, nu, c[0], e[0], x, d, c2[0], e2[0], *b[rho], 576*b[rho][0], 576*b[rho][1]))
data, var = {}, {}
for f in sys.argv[2:]:
    t = open(f).read(); n = int(re.search(r"n=(\d+)", t).group(1)); ns = int(re.search(r"samples (\d+)", t).group(1))
    for m in re.finditer(r"rho=(\S+).*?Cov\(N,h\)/n\^2=\s*(\S+) \+- (\S+)", t): data.setdefault(float(m[1]), []).append((n, float(m[2]), float(m[3])))
    for m in re.finditer(r"rho=(\S+).*?VarN/n\^2=(\S+)", t): var.setdefault(float(m[1]), []).append((n, float(m[2]), float(m[2])*(2/ns)**.5))
    print("sphere n=%d: %d samples" % (n, ns))
for rho, L in sorted(data.items()):
    n, v, s = map(np.array, zip(*L)); X = np.stack([np.log(n), np.ones(len(n))], 1)/s[:, None]; C = np.linalg.inv(X.T@X); c = C@X.T@(v/s)
    r = v-576*b[rho][0]*np.log(n)
    print("rho=%-4g E[Nh]/n^2:" % rho, " ".join("n=%d:%.2f+-%.2f" % t for t in zip(n, v, s)), "  slope in log n: %.2f+-%.2f  predicted 576b=%.2f+-%.2f" % (c[0], C[0, 0]**.5, 576*b[rho][0], 576*b[rho][1]),
          "  E[Nh]/n^2-576 b log n:", " ".join("%.2f" % t for t in r))
for rho, L in sorted(var.items()):
    print("rho=%-4g Var N/n^2:" % rho, " ".join("n=%d:%.4f+-%.4f" % t for t in L), "   minus 576 b^2 log n (576 b^2=%.4f):" % (576*b[rho][0]**2), " ".join("%.4f" % (v-576*b[rho][0]**2*np.log(n)) for n, v, e in L))
