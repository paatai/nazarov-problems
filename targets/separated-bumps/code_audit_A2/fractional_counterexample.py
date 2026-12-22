# Curated by Paata Ivanisvili
# Remark of the audit: for fractional sparse operators (0 < alpha < d, p = q) the two conditions of Theorem C do not suffice.
# Tower: retained cubes of side b^-k, prod c_i ~ X_k = b^{(d-alpha)k}(k+1)^s, s = (1+delta)/min(p,p'); w uniform on the last generation.
import math
d, al, p, delta, b = 1, 0.5, 2.0, 0.5, 256
s = (1 + delta) / min(p, p / (p - 1))
for N in (10, 100, 1000, 10000):
    lp = 0.0; T = 0.0; cond = 0.0; okc = True; logX = lambda k: (d - al) * k * math.log(b) + s * math.log(k + 1)
    for k in range(N + 1):
        if k > 0:
            c = math.ceil(math.exp(logX(k) - lp)); okc &= (1 <= c <= b ** d / 2); lp += math.log(c)
        a = math.exp((d - al) * k * math.log(b) - lp)              # |Q|^{alpha/d} <w>_Q at generation k
        lw = d * k * math.log(b) - lp                               # log <w>_Q
        T += a; cond = max(cond, a * (1 + abs(lw) / math.log(2)) ** ((1 + delta) / min(p, p / (p - 1))))
    print("N=%6d: children counts admissible %s, sup of the two bump conditions %.2f, T_{alpha,S}w on supp w = %.2f" % (N, okc, cond, T))
