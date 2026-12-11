"""Higher-precision check of Test 4 for beta=0.8: lam = (k*f)(t)/t vs Pi(-1) = 2 sigma pi/sin(pi sigma)."""
import mpmath as mp
mp.mp.dps = 30
beta = mp.mpf("0.8"); s = beta / 2
f = lambda y: (1 - y * y) ** s
def G(t):
    # substitute y = t -/+ w^(1/(1-beta)) to remove the (t-y)^(-beta) singularity
    p = 1 / (1 - beta)
    left = mp.quad(lambda w: p * w ** (p - 1) * w ** (-beta * p) * f(t - w ** p), [0, (t + 1) ** (1 - beta)])
    right = mp.quad(lambda w: p * w ** (p - 1) * w ** (-beta * p) * f(t + w ** p), [0, (1 - t) ** (1 - beta)])
    return left - right
exact_Pi = 2 * s * mp.pi / mp.sin(mp.pi * s)
for t in ("-0.6", "-0.2", "0.3"):
    t = mp.mpf(t)
    print("t =", t, " lam =", mp.nstr(G(t) / t, 15))
print("Pi(-1) exact =", mp.nstr(exact_Pi, 15))
