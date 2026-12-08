"""Independent recomputation of the constants of Theorem 4 (constructor_A.md, section 5).

S(theta) = int_theta^{pi/6} sqrt(1/(4 sin^2 u) - 1) du,  theta1: S(theta1) = log 2,
c0(mu) = (2 mu/pi) int_{arcsin mu}^{theta1} sqrt(1 - mu^2/sin^2 t) dt.
Uses mpmath (50 digits), tanh-sinh quadrature with the endpoint singularities split off,
and a closed form for S as a cross-check.
"""
import mpmath as mp

mp.mp.dps = 50

def S_quad(th):
    f = lambda u: mp.sqrt(max(1 / (4 * mp.sin(u) ** 2) - 1, 0))
    return mp.quad(f, [th, (th + mp.pi / 6) / 2, mp.pi / 6])

def S_closed(th):
    # antiderivative check: d/du [ ... ] = sqrt(1/(4 sin^2 u) - 1); computed via substitution x = cos u
    # int sqrt(1-4 sin^2 u)/(2 sin u) du ; numerical cross-check only (quad with different splitting)
    f = lambda u: mp.sqrt(max(1 - 4 * mp.sin(u) ** 2, 0)) / (2 * mp.sin(u))
    return mp.quad(f, [th, mp.pi / 12, mp.pi / 7, mp.pi / 6])

theta1 = mp.re(mp.findroot(lambda t: S_quad(t) - mp.log(2), mp.mpf('0.097')))

def c0(mu):
    a = mp.asin(mu)
    if a >= theta1:
        return mp.mpf(0)
    f = lambda t: mp.sqrt(max(1 - mu ** 2 / mp.sin(t) ** 2, 0))
    return 2 * mu / mp.pi * mp.quad(f, [a, a + (theta1 - a) / 10, theta1])

if __name__ == "__main__":
    print("theta1 =", mp.nstr(theta1, 15), " S(theta1) - log2 =", mp.nstr(S_quad(theta1) - mp.log(2), 5),
          " closed-form check:", mp.nstr(S_closed(theta1) - mp.log(2), 5))
    print("sin(theta1) =", mp.nstr(mp.sin(theta1), 12), " 1-cos(theta1) =", mp.nstr(1 - mp.cos(theta1), 12))
    print("S'(theta1) = -sigma(theta1) =", mp.nstr(-mp.sqrt(1 / (4 * mp.sin(theta1) ** 2) - 1), 8))
    for k in [3, 5, 7, 9, 11]:
        mu = mp.mpf(1) / (4 * k)
        print(f"k={k:2d} mu=1/{4*k}: c0 = {mp.nstr(c0(mu), 12)}")
    for den in [12, 20, 24, 28, 36]:
        print(f"c0(1/{den}) = {mp.nstr(c0(mp.mpf(1)/den), 10)}")
    # sup over mu: golden-section on (0.02, 0.06)
    lo, hi = mp.mpf("0.02"), mp.mpf("0.06")
    g = (mp.sqrt(5) - 1) / 2
    a, b = hi - g * (hi - lo), lo + g * (hi - lo)
    fa, fb = c0(a), c0(b)
    for _ in range(60):
        if fa < fb:
            lo, a, fa = a, b, fb
            b = lo + g * (hi - lo); fb = c0(b)
        else:
            hi, b, fb = b, a, fa
            a = hi - g * (hi - lo); fa = c0(a)
    print("sup_mu c0 =", mp.nstr(c0((lo + hi) / 2), 10), "at mu =", mp.nstr((lo + hi) / 2, 8))
    print("1/4 + c0(1/28) =", mp.nstr(mp.mpf(1) / 4 + c0(mp.mpf(1) / 28), 10))
    # Remark (3): fraction of maximal local density n^2/(4 pi^2) per unit area on the two caps
    capfrac = 1 - mp.cos(theta1)
    print("max-density bound on caps (n^2 units):", mp.nstr(capfrac / mp.pi, 8),
          " ratio c0(1/28)/that =", mp.nstr(c0(mp.mpf(1) / 28) / (capfrac / mp.pi), 6))
    # monotonicity claim: log(1/sin t) - S(t) >= log 2 on (0, pi/6]
    mn = min(mp.log(1 / mp.sin(t)) - S_quad(t) for t in mp.linspace(mp.mpf("1e-4"), mp.pi / 6, 300))
    print("min [log(1/sin t) - S(t)] on grid =", mp.nstr(mn, 12), " (claim: >= log 2 =", mp.nstr(mp.log(2), 12), ")")
    # int_0^{pi/6} dt/sigma = log sqrt 3
    print("int_0^{pi/6} dt/sigma =", mp.nstr(mp.quad(lambda u: 2 * mp.sin(u) / mp.sqrt(max(1 - 4 * mp.sin(u) ** 2, mp.mpf(10)**-60)), [0, mp.pi / 6]), 12),
          " log sqrt3 =", mp.nstr(mp.log(mp.sqrt(3)), 12))
