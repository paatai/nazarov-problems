# Curated by Paata Ivanisvili
# Point mass at 1 (mass M): are the Gram-Schmidt vectors e_0=1, e_1, ..., e_n of C_0, C_{k_1}, ... bounded by 1 at the atom, |e_m(1)| <= 1?
# (Then alpha_m' = (|e_m(1)|^2-1) alpha_m + 2 conj(e_m(1)) sum_{j<m} e_j(1) alpha_j gives |alpha_m|' <= 2 sum_{j<m} |alpha_j|.)
# For n = 1 this is the Laguerre inequality  L_{k-1}(2M)^2 <= sum_{q<k} L_q^{(-1)}(2M)^2, i.e. l_{k-1}(x)^2 <= int_x^oo l_{k-1}^2, l = Laguerre function.
# Hill climbing over K and M. Usage: point_mass_gs.py seconds seed
import sys, time, math
import numpy as np
from termwise import flow
T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time(); res = []; cnt = 0
def val(K, M):
    al, dal, G = flow(np.array([1.0]), np.array([0.0]), M, K); return math.sqrt(max(np.real(np.diag(G)).max(), 0))
while time.time() - t0 < T:
    cnt += 1; n = int(rng.integers(1, 8)); Q = int(rng.integers(n, 80)); K = sorted(rng.choice(np.arange(1, Q + 1), n, replace=False).tolist()); M = float(np.exp(rng.uniform(math.log(0.05), math.log(15))))
    cur = val(K, M); step = 0.3
    for it in range(80):
        K2, M2 = list(K), M
        if rng.random() < 0.5: M2 = M * math.exp(step * rng.standard_normal())
        else:
            i = int(rng.integers(0, n)); k2 = int(rng.integers(1, 81))
            if k2 in K2: continue
            K2[i] = k2; K2.sort()
        if M2 > 15: continue
        v = val(K2, M2)
        if v > cur: K, M, cur = K2, M2, v
        elif it % 20 == 19: step *= 0.7
    res.append((cur, K, M))
res.sort(key=lambda r: -r[0]); print("%d climbs (seed %d): largest max_m |e_m(1)|:" % (cnt, seed))
for r in res[:6]: print("   %.6f  K = %s  M = %.4f" % r)
