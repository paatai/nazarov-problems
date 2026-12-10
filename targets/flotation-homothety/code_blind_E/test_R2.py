"""Numerical test of R2: ratios ||N'''|| / RHS on families of bodies, lambda down to 0.00625.
N''' is evaluated with the exact pointwise formula of R2 (validated in check_R1.py)."""
import numpy as np, sys
from geomE import Body, N3_exact

# constants of R2 (this reconstruction), lambda0 = 2/5 -- see constants_E.py for interval values
K1, K2, K3, K4 = 1.0986, 3.2540, 1.2752, 2.0620
CN = 4.0788
CLAIM = (3.7252, 4.1626, 5.5059)

def scaled(ks, cs, ss=None, d3=0.01):
    B = Body(ks, cs, ss)
    a, d = B.dnorms()
    s = d3 / d[3]
    return Body(ks, np.asarray(cs) * s, None if ss is None else np.asarray(ss) * s)

def families(lam, rng):
    F = []
    k1 = 2 * int(round(1 / (2 * lam)))
    kpi = 2 * int(round(np.pi / (2 * lam)))
    k3 = 2 * int(round(3 / (2 * lam)))
    ks = np.arange(4, 14, 2)
    F.append(("random low 4-12", scaled(ks, rng.normal(size=len(ks)), rng.normal(size=len(ks)))))
    for K, nm in ((max(k1, 6), "1/lam"), (max(kpi, 6), "pi/lam")):
        F.append(("low+high (4,%s)" % nm, scaled([4, K], [1.0 / 64, 0.5 / K ** 3])))
        F.append(("single cos K, K~%s" % nm, scaled([K], [1.0])))
    K = max(k1, 10)
    F.append(("pair (K,K+6), K~1/lam", scaled([K, K + 6], [1.0, 1.0])))
    K = max(k3, 10)
    F.append(("pair (K,K-6), K~3/lam", scaled([K, K - 6], [1.0, 1.0])))
    F.append(("pair (K,2K-6), K~3/lam", scaled([K, 2 * K - 6], [1.0, 1.0])))
    kmax = max(k3, 12)
    ks = np.arange(4, kmax + 1, 2)
    for p in (3.0, 3.5):
        F.append(("broadband k^-%.1f to 3/lam" % p,
                  scaled(ks, rng.choice([-1, 1], len(ks)) / ks ** p, rng.choice([-1, 1], len(ks)) / ks ** p)))
    # a body that saturates d2 rather than d3 (low mode with d2 = d3 nearly)
    F.append(("mode 4, d3=0.01", scaled([4], [1.0])))
    return F

def run(lams, out):
    rng = np.random.default_rng(7)
    worst = 0.0; worst_c = 0.0; worstN = 0.0
    for lam in lams:
        for name, B in families(lam, rng):
            a, d = B.dnorms()
            kmax = int(np.max(B.ks))
            M = max(4096, 16 * kmax)
            th = np.arange(M) * np.pi / M      # pi-periodic
            n3 = np.max(np.abs(N3_exact(B, th, lam)))
            rhs = (d[3] + d[2] / lam) * (d[2] + d[1] / lam)
            mine = (K1 * d[1] * d[3] + K2 * d[2] ** 2) / lam + K3 * d[1] * d[3] + K4 * d[2] ** 2
            claim = (CLAIM[0] * d[1] * d[3] + CLAIM[1] * d[2] ** 2) / lam + CLAIM[2] * d[1] * d[3]
            r1, r2, r3 = n3 / rhs, n3 / mine, n3 / claim
            worst = max(worst, r1); worst_c = max(worst_c, r2); worstN = max(worstN, r3)
            print("lam=%.5f %-30s d1=%.2e d2=%.2e d3=%.2e  |N'''|=%.3e  /RHS=%.4f  /mybound=%.4f  /claimed=%.4f"
                  % (lam, name, d[1], d[2], d[3], n3, r1, r2, r3), file=out, flush=True)
    print("max ratio ||N'''||/[(d3+d2/lam)(d2+d1/lam)] = %.4f ; max ||N'''||/(my refined bound) = %.4f ; "
          "max ||N'''||/(claimed refined bound) = %.4f" % (worst, worst_c, worstN), file=out)

if __name__ == "__main__":
    lams = [0.4, 0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625]
    run(lams, sys.stdout)
