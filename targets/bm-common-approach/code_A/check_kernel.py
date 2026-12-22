# Curated by Paata Ivanisvili
# Sanity checks (not part of any proof):
# 1. |D|G_M = pi*delta_0 - beta_M off the origin:  (1/pi) int G_M(t)/(x-t)^2 dt = beta_M(x) for |x|>M.
# 2. for |x|<M, x != 0: |D|G_M(x) = 0.
import mpmath as mp
mp.mp.dps = 20

def G(t, M):
    t = abs(t)
    if t >= M or t == 0:
        return mp.mpf(0)
    return mp.log((M + mp.sqrt(M*M - t*t))/t)

for M, x in [(1, 2), (1, 1.2), (1.5, 4)]:
    val = mp.quad(lambda t: G(t, M)/(x-t)**2, [-M, -M/2, 0, M/2, M])/mp.pi
    print("outside", M, x, mp.nstr(val, 12), mp.nstr(M/(x*mp.sqrt(x*x-M*M)), 12))

M = mp.mpf(1)
for x in [0.3, 0.7]:
    x = mp.mpf(x)
    # |D|G(x) = (1/pi) int_0^inf (2G(x)-G(x+s)-G(x-s))/s^2 ds
    f = lambda s: (2*G(x, M) - G(x+s, M) - G(x-s, M))/s**2
    pts = sorted(set([mp.mpf('1e-6'), x/4, x/2, x, (1-x)/2, 1-x, 1+x, 2, 10]))
    v = mp.quad(f, pts) + mp.quad(f, [10, mp.inf])
    print("inside", mp.nstr(x, 4), mp.nstr(v/mp.pi, 8))
