# Curated by Paata Ivanisvili
# Remark R2 of the audit: for fractional sparse operators (0 < alpha < d, p = q) the conditions of Theorem C do not suffice.
# Tower: retained cubes of side b^-k, prod c_i in [X_k, 2X_k], X_k = b^{(d-alpha)k}(k+1)^s, s = (1+delta)/min(p,p'); w uniform on the last generation.
import math
d = 1
for p, al in ((2.0, 0.5), (1.5, 0.5), (3.0, 0.25)):
    q = min(p, p / (p - 1)); delta = (q - 1) / 2; s = (1 + delta) / q; b = 2 ** math.ceil(3 / al)
    X = lambda k: (d - al) * k * math.log(b) + s * math.log(k + 1)
    for N in (10, 100, 1000, 10000):
        lp = 0.0; T = 0.0; cond = 0.0; ok = True
        for k in range(N + 1):
            if k > 0:
                c = math.ceil(math.exp(X(k) - lp) - 1e-9); ok &= (1 <= c <= b ** d / 2); lp += math.log(c)
            a = math.exp((d - al) * k * math.log(b) - lp)          # |Q|^{alpha/d} <w>_Q in generation k
            lw = d * k * math.log(b) - lp                           # log <w>_Q
            T += a; cond = max(cond, a * (1 + abs(lw) / math.log(2)) ** ((1 + delta) / q))
        print("p=%.1f alpha=%.2f N=%6d: numbers of children admissible %s, bump conditions <= %.2f, T w on supp w = %.2f" % (p, al, N, ok, cond, T))
