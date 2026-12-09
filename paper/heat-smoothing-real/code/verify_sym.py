"""High-precision verification of the symmetric optimisers of sym_u.py.

For each cell (n, d, p): run the float64 optimisation of ||Delta F||_p / ||F||_p over symmetric tail
functions (as in sym_u.py), take the optimiser v (u-coordinates, v_j = w_j^{1/p} F(j), ||F||_p = ||v||_{l^p}),
and in mpmath with ~0.31 n + 40 digits:
  * project v onto the exact tail space by the l^2(u)-orthogonal projection v0 = v - Q Q^T v, with Q the
    high-precision Lanczos basis of the constraint space (NOT the L^2(w) projection, which is exponentially
    unbounded on L^p and would amplify the 1e-16 residual);
  * leak = ||v - v0||_p / ||v||_p  (an upper bound for dist_{L^p}(F, tail space) / ||F||_p);
  * moment check: max_{m<d} |<F0, K_m>_w| / <|F0|, |K_m|>_w with exact integer Krawtchouk K_m;
  * ratio ||Delta F0||_p / (d ||F0||_p) (mode W) or E[(Delta F0)|F0|^{p-2}F0] / (d ||F0||_p^p) (mode P),
    and where the L^p mass of F0 sits (quantiles of j).
Usage: python verify_sym.py n:d:p[:W|P] [...]
(The first lines of verify_cells.jsonl were written by the W-only version, with keys float_W_over_d / mp_W_over_d.)
"""
import sys, json
import numpy as np
import mpmath as mp
from hs_common import krawtchouk_values
from sym_u import SymU, obj_ratio, obj_poincare, run_starts, starts_for, accurate_Q


def int_krawtchouk(n, dmax):
    """K_m(j) = sum_i (-1)^i C(j,i) C(n-j,m-i), exact integers, m < dmax."""
    K = [[1] * (n + 1)]
    if dmax > 1:
        K.append([n - 2 * j for j in range(n + 1)])
    for m in range(1, dmax - 1):
        K.append([((n - 2 * j) * K[m][j] - (n - m + 1) * K[m - 1][j]) // (m + 1) for j in range(n + 1)])
    return K[:dmax]


def lp(vals, p):
    return mp.power(mp.fsum(mp.power(abs(x), p) for x in vals), 1 / p)


def verify(n, d, p, rng, mode="W"):
    S = SymU(n, d, p, krawtchouk_values(n))
    if mode == "W":
        val, u = run_starts(obj_ratio(S, S.M, +1), starts_for(S, rng))
        float_ratio = float(np.exp(val)) / d
    else:
        val, u = run_starts(obj_poincare(S), starts_for(S, rng))
        float_ratio = float(val) / d
    v = S.proj(u)
    Qm = accurate_Q(n, d, p, as_mp=True)
    pm = mp.mpf(p)
    vm = np.array([mp.mpf(float(x)) for x in v], dtype=object)
    v0 = vm.copy()
    for q in Qm:
        v0 = v0 - mp.fsum(q * vm) * q
    leak = lp(vm - v0, pm) / lp(vm, pm)
    w = [mp.binomial(n, j) / mp.power(2, n) for j in range(n + 1)]
    wp = [mp.power(x, 1 / pm) for x in w]
    F0 = [v0[j] / wp[j] for j in range(n + 1)]
    K = int_krawtchouk(n, d)
    mom = mp.mpf(0)
    for m in range(d):
        num = abs(mp.fsum(w[j] * F0[j] * K[m][j] for j in range(n + 1)))
        den = mp.fsum(w[j] * abs(F0[j] * K[m][j]) for j in range(n + 1))
        mom = max(mom, num / den)
    LF = []
    for j in range(n + 1):
        s = mp.mpf(n) / 2 * F0[j]
        if j > 0:
            s -= mp.mpf(j) / 2 * F0[j - 1]
        if j < n:
            s -= mp.mpf(n - j) / 2 * F0[j + 1]
        LF.append(s * wp[j])
    if mode == "W":
        ratio = lp(LF, pm) / lp(v0, pm) / d
    else:
        num = mp.fsum(LF[j] * mp.power(abs(v0[j]), pm - 2) * v0[j] for j in range(n + 1) if v0[j] != 0)
        ratio = num / mp.fsum(mp.power(abs(x), pm) for x in v0) / d
    mass = [abs(x) ** pm for x in v0]
    tot, cum, qs = mp.fsum(mass), mp.mpf(0), {}
    for j in range(n + 1):
        cum += mass[j]
        for lev in (0.05, 0.25, 0.5, 0.75, 0.95):
            if lev not in qs and cum >= lev * tot:
                qs[lev] = j
    return dict(n=n, d=d, p=p, mode=mode, float_over_d=float_ratio, mp_over_d=float(ratio), leak=float(leak),
                moment_check=float(mom), mass_quantiles_j=[qs[l] for l in (0.05, 0.25, 0.5, 0.75, 0.95)],
                sign_changes=int(sum(1 for j in range(n) if F0[j] * F0[j + 1] < 0)))


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    for cell in sys.argv[1:]:
        parts = cell.split(":")
        mode = parts[3] if len(parts) > 3 else "W"
        print(json.dumps(verify(int(parts[0]), int(parts[1]), float(parts[2]), rng, mode)), flush=True)
