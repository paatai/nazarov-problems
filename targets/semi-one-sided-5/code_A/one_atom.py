# Curated by Paata Ivanisvili
# One atom at 1 of mass M (delta coefficients delta_j = L_j^{(-1)}(2M)): max over 1 <= i <= n of |e_i(1)|, e_i = Gram-Schmidt of C_0 = 1, C_{k_1}, ..., C_{k_n}.
# (point_mass_gs.py included i = 0, for which the value is 1 trivially; this corrects it.) Hill climbing in double precision over K and M,
# with a penalty that excludes heads whose first i positions are {1,...,i} (there |e_i(1)| = 1 exactly). Best cases recomputed with 600 bits.
# Also: int |e_1|^2 dmubar for K = {6} and the three-atom measure of the errata (600 bits).
# Usage: one_atom.py seconds seed
import sys, time, math
import numpy as np
from flint import acb, arb, ctx
from adversary import delta_np
from model import log_coeffs, delta_from_log, sq

def gs_values(M, K):
    # |e_i(1)|, i = 0..n, double precision
    N = K[-1]; d = delta_np(M * np.ones(N + 1, complex), N); C = np.zeros((N + 1, len(K) + 1), complex); C[0, 0] = 1
    for j, k in enumerate(K): C[:k + 1, j + 1] = np.conj(d[k::-1])
    q, r = np.linalg.qr(C); return np.abs(q.sum(0))

def gs_values_hp(atoms, K, zeta_index=0, prec=600):
    # modified Gram-Schmidt in ball arithmetic; returns |e_i(zeta)| for the atom with index zeta_index and int|e_i|^2 dmubar
    ctx.prec = prec; Q = max(K); d = delta_from_log(log_coeffs(Q, atoms=atoms), Q); pi = arb.pi(); basis = []
    vals = []; ints = []; M = sum(m for m, _ in atoms)
    for k in [0] + list(K):
        v = [d[k - m].conjugate() if m <= k else acb(0) for m in range(Q + 1)]
        for _ in range(2):
            for e in basis:
                s = sum((v[m] * e[m].conjugate() for m in range(Q + 1)), acb(0)); v = [v[m] - s * e[m] for m in range(Q + 1)]
        nrm = sum((sq(c) for c in v), arb(0)).sqrt(); e = [acb((c / nrm).real.mid(), (c / nrm).imag.mid()) for c in v]; basis.append(e)
        ev = []
        for m, x in atoms:
            z = (acb(0, 2) * pi * arb(x)).exp(); s = acb(0)
            for c in reversed(e): s = s * z + c
            ev.append(abs(s))
        vals.append(float(ev[zeta_index])); ints.append(float(sum((arb(m) / arb(M) * t * t for (m, _), t in zip(atoms, ev)), arb(0))))
    return vals, ints

def score(M, K):
    a = gs_values(M, K); best = -1.0
    for i in range(1, len(K) + 1):
        if K[:i] == list(range(1, i + 1)): continue                     # dense initial segment: exactly 1
        best = max(best, a[i])
    return best

if __name__ == "__main__":
    T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); res = []
    while time.time() - t0 < T:
        n = int(rng.integers(1, 8)); Q = int(rng.integers(max(n, 2), 80)); K = sorted(rng.choice(np.arange(1, Q + 1), n, replace=False).tolist()); M = float(np.exp(rng.uniform(math.log(0.05), math.log(20))))
        cur = score(M, K); step = 0.3
        for it in range(80):
            K2, M2 = list(K), M
            if rng.random() < 0.5: M2 = min(20.0, M * math.exp(step * rng.standard_normal()))
            else:
                i = int(rng.integers(0, n)); k2 = int(rng.integers(1, 81))
                if k2 in K2: continue
                K2[i] = k2; K2.sort()
            v = score(M2, K2)
            if v > cur: K, M, cur = K2, M2, v
            elif it % 20 == 19: step *= 0.7
        res.append((cur, K, M))
    res.sort(key=lambda r: -r[0])
    print("one atom: %d climbs (seed %d, %.0f s, n <= 7, positions <= 80, M <= 20). Largest max_{i>=1} |e_i(1)| over i with non-dense first i positions; 600-bit recheck:" % (len(res), seed, time.time() - t0))
    for v, K, M in res[:6]:
        hp, _ = gs_values_hp([(M, 0.0)], K); print("  %.6f  K = %s  M = %.4f   |e_i(1)| (600 bits): %s" % (v, K, M, [round(t, 6) for t in hp]), flush=True)
    s = 0.167 + 0.673 + 0.16; atoms = [(11.934 * 0.167 / s, 0.3556), (11.934 * 0.673 / s, 0.9791), (11.934 * 0.16 / s, 0.5985)]
    _, ints = gs_values_hp(atoms, [6]); print("three atoms (errata), K = {6}, M = 11.934: int |e_1|^2 dmubar = %.6f (600 bits)" % ints[1])
