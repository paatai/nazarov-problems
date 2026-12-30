# Curated by Paata Ivanisvili
# Paper audit 1 of szego-all-weights: Theorem 1.3 for A = (x-2)^2 (k=1), parametrized by lambda and the point mass tau; no equation is solved.
import mpmath as mp
mp.mp.dps = 60
cat = [1, 0, 1, 0, 2, 0, 5, 0, 14, 0]
def zeta(z): return z / 2 - mp.sqrt(z / 2 - 1) * mp.sqrt(z / 2 + 1)
def zetap(z): return mp.mpf(1) / 2 - (z / 4) / (mp.sqrt(z / 2 - 1) * mp.sqrt(z / 2 + 1))
def quot(P, l):                                   # P(x) = (x-l) S(x) + P(l); ascending coefficients
    n = len(P) - 1; S = [0] * n; acc = P[n]
    for i in range(n - 1, -1, -1): S[i] = acc; acc = P[i] + l * acc
    return S, acc
def cauchy(P, l):                                 # int P/(x-l) dsigma_0
    S, v = quot(P, l)
    return sum(s * cat[i] for i, s in enumerate(S)) - v * zeta(l)
def cauchy2(P, l):                                # int P/(x-l)^2 dsigma_0, l real > 2
    S, v = quot(P, l); T, w = quot(S, l)          # P = (x-l)^2 T + (x-l) w + v
    return sum(t * cat[i] for i, t in enumerate(T)) - w * zeta(l) - v * zetap(l)
def moments(l1, l2, tau):
    out = []
    for j in range(5):
        P = [0] * j + [mp.mpf(4), mp.mpf(-4), mp.mpf(1)]
        out.append(mp.im(cauchy(P, mp.mpc(l1, l2))) / l2 if l2 > 0 else cauchy2(P, l1))
    r = out[0] / (1 - tau)
    return [o / r + tau * l1 ** j for j, o in enumerate(out)]
def coeffs(c):
    q, p2 = c[1], c[2] - c[1] ** 2
    q1 = (c[3] - q ** 3 - 2 * q * p2) / p2
    pp = (c[4] - (q * q + p2) ** 2 - p2 * (q + q1) ** 2) / p2
    return [q, 2 * (mp.sqrt(p2) - 1), q1, 2 * (mp.sqrt(pp) - 1)]
def show(name, f):
    row = []
    for k in (2, 4, 6, 8, 10):
        e = mp.mpf(10) ** (-k); x = coeffs(moments(*f(e))); n = mp.sqrt(x[0] ** 2 + x[1] ** 2)
        row.append("%s:%s,%s" % (mp.nstr(n, 1), mp.nstr((x[0] - 2 * x[1] + x[2]) / n, 2), mp.nstr((x[1] - 2 * x[2] + x[3]) / n, 2)))
    print(name.ljust(26), " | ".join(row), flush=True)
print("Curated by Paata Ivanisvili\nrows: |s-s0| : (b(S)x)_1/|s-s0| , (b(S)x)_2/|s-s0|  for e = 1e-2,1e-4,...,1e-10", flush=True)
for ph in (0.05, 0.8, 1.6, 2.4, 3.1): show("lam=2+e*exp(i %.2f)" % ph, lambda e: (2 + e * mp.cos(ph), e * mp.sin(ph), mp.mpf(0)))
for g in (1.5, 2.0, 2.4): show("lam=2-e+i e^%.1f" % g, lambda e: (2 - e, e ** mp.mpf(g), mp.mpf(0)))
for g in (0.3, 0.5, 1.0, 1.5): show("lam=2+e, tau=e^%.1f" % g, lambda e: (2 + e, mp.mpf(0), e ** mp.mpf(g)))
show("lam=2+e, tau=0", lambda e: (2 + e, mp.mpf(0), mp.mpf(0)))
show("lam=2+e^2, tau=e", lambda e: (2 + e * e, mp.mpf(0), e))
show("lam=2+e, tau=1.9*sqrt(e)", lambda e: (2 + e, mp.mpf(0), mp.mpf("1.9") * mp.sqrt(e)))
