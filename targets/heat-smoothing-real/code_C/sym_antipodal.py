"""Light numerics for constructor_C.md, Section 7: antipodal mass at near-maximisers of ||Delta g||_p/||g||_p (symmetric g).

Uses basis/operators/maximise from ../code_B/sym_bern.py (read-only import).  For symmetric g(x) = G(j), j = #{i: x_i = -1},
at the maximiser of ||Delta g||_p / ||g||_p over deg G <= k it reports
  LAP  = ||Delta g||_p / (n ||g||_p),
  INF  = sum_i ||D_i g||_p^p / (n ||g||_p^p) = ||D_1 g||_p^p / ||g||_p^p,
  AML(tau) = E[|g|^p N_tau] / (n E|g|^p),  N_tau(x) = #{i : |g(x)+g(s_i x)| < tau |g(x)-g(s_i x)|},
  SS   = E[|g|^p b_g] / (n E|g|^p),        b_g(x) = #{i : g(x) g(s_i x) < 0},
  OFF  = sum_i E[|D_i g|^p 1{not antipodal at tau=0.3}] / (n ||g||_p^p)  and the bound 2k/(p tau^(p-2) n) of Theorem 6.2(i) (p even).
Evidence only.  Usage: python3 sym_antipodal.py n p k1,k2,... starts
"""
import os
import sys
import math
import numpy as np

sys.dont_write_bytecode = True  # do not write caches into ../code_B
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from sym_bern import basis, operators, maximise  # noqa: E402


def main():
    n = int(sys.argv[1]); p = float(sys.argv[2]); ks = [int(z) for z in sys.argv[3].split(',')]; R = int(sys.argv[4])
    rng = np.random.default_rng(7)
    V = basis(n, p, max(ks))
    D1, L = operators(n, p)
    lw = np.array([math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) - n * math.log(2) for j in range(n + 1)])
    j = np.arange(n + 1)
    for k in ks:
        Vk = V[:, :k + 1]
        starts = [rng.standard_normal(k + 1) for _ in range(R)] + [Vk[j0, :].copy() for j0 in np.linspace(0, n / 2, 6).astype(int)]
        r, c = maximise(L, Vk, p, starts, rng)
        v = Vk @ c
        G = v * np.exp(-lw / p)
        mass = np.abs(v) ** p
        M = mass.sum()
        up = np.zeros(n + 1, bool); dn = np.zeros(n + 1, bool)
        res = {}
        for tau in (0.1, 0.3, 0.5):
            up[:-1] = np.abs(G[:-1] + G[1:]) < tau * np.abs(G[:-1] - G[1:])
            dn[1:] = np.abs(G[1:] + G[:-1]) < tau * np.abs(G[1:] - G[:-1])
            Nt = (n - j) * up + j * dn
            res[tau] = float(np.sum(mass * Nt) / (n * M))
        sup = np.zeros(n + 1, bool); sdn = np.zeros(n + 1, bool)
        sup[:-1] = G[:-1] * G[1:] < 0; sdn[1:] = G[1:] * G[:-1] < 0
        SS = float(np.sum(mass * ((n - j) * sup + j * sdn)) / (n * M))
        dv = D1[:, :] @ v
        INF = float(np.sum(np.abs(dv) ** p) / M)
        tau = 0.3
        anti = np.abs(G[:-1] + G[1:]) < tau * np.abs(G[:-1] - G[1:])
        OFF = float(np.sum(np.abs(dv[~anti]) ** p) / M)
        print(f"n={n} p={p:g} k={k}  LAP={r / n:.4f}  INF={INF:.4f}  AML(0.1,0.3,0.5)=({res[0.1]:.4f},{res[0.3]:.4f},{res[0.5]:.4f})  "
              f"SS={SS:.4f}  OFF(0.3)={OFF:.5f} <= bound {2 * k / (p * tau ** (p - 2) * n):.4f}", flush=True)


if __name__ == '__main__':
    main()
