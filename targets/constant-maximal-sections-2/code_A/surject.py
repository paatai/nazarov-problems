# Curated by Paata Ivanisvili
# Right inverse of psi -> B(phi,psi) (odd degrees <= L -> even degrees 2..L2, modulo constants), norms H^s (source) and H^{s+1/2} (target).
import numpy as np, sys, time
from sphere_lm import Sph
L = int(sys.argv[1]); cls = sys.argv[2]; Lphi = int(sys.argv[3]); seeds = [int(x) for x in sys.argv[4].split(',')]; svals = [float(x) for x in sys.argv[5].split(',')]
F = Sph(L, cls, 0.0); print("setup done, unknowns", F.n, flush=True)
L2s = [int(x) for x in sys.argv[6].split(',')]
for sd in seeds:
    rng = np.random.default_rng(sd); c = np.where(F.deg <= Lphi, rng.normal(size=F.n)/F.deg, 0.0)
    v, a = F.V(c); c /= np.sqrt(F.Wu @ v); a /= np.sqrt(F.Wu @ v)
    J = np.einsum('ij,ijk->ik', a, F.A); A = F.B @ J            # rows: V-coefficients (orthonormal), columns: basis (orthonormal)
    out = []
    for s in svals:
        row = []
        for L2 in L2s:
            I = F.dv <= L2
            Mx = (F.dv[I]*(F.dv[I]+1.0))[:, None]**((s+0.5)/2)*A[I]/(F.dk[None, :])**(s/2)
            # exact kernel directions do not matter: smallest singular value of the wide matrix
            sv = np.linalg.svd(Mx, compute_uv=False); row.append(sv[-1])
        out.append((s, row))
    print("seed", sd, "V range %.2f %.2f" % (v.min()/(F.Wu @ v), v.max()/(F.Wu @ v)))
    for s, row in out: print("   s=%.2f" % s, " ".join("%.2e" % x for x in row), flush=True)
