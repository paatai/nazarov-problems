"""Paper audit 1: independent interval enclosure of c_0(1/28) = (1/(14 pi)) int_{arcsin(1/28)}^{theta_1} sqrt(1-mu^2/sin^2)
(left/right Riemann sums of the increasing integrand; theta_1 re-enclosed from the closed form of S).
Run:  timeout 900 nice -n 10 python3 c0_check.py > c0_check.txt
"""
import mpmath as mp
iv = mp.iv
iv.dps = 30
mp.mp.dps = 40
I = iv.mpf
MU = I(1) / 28
S = lambda t: (iv.log((1 + iv.sqrt(1 - 4 * iv.sin(t) ** 2) / iv.cos(t)) / (1 - iv.sqrt(1 - 4 * iv.sin(t) ** 2) / iv.cos(t))) / 4
               - iv.log(2 * iv.cos(t) / iv.sqrt(I(3)) + iv.sqrt(4 * iv.cos(t) ** 2 / 3 - 1)))
a, b = mp.mpf("0.0970632485134102288"), mp.mpf("0.0970632485134102289")
assert S(I(a)).a > iv.log(I(2)).b and S(I(b)).b < iv.log(I(2)).a
lo_a = mp.asin(mp.mpf(1) / 28) - mp.mpf(10) ** -30
hi_a = mp.asin(mp.mpf(1) / 28) + mp.mpf(10) ** -30
assert iv.sin(I(lo_a)).b < MU.a and iv.sin(I(hi_a)).a > MU.b
N = 200000
for (A, B, left) in [(hi_a, a, True), (lo_a, b, False)]:
    h = (I(B) - I(A)) / N
    acc = I(0)
    rng = range(0, N) if left else range(1, N + 1)
    for k in rng:
        x = I(A) + k * h
        s = iv.sin(x)
        if s.a > MU.b:
            acc += iv.sqrt(1 - MU * MU / s ** 2)
        else:
            acc += I([0, 1]) if not left else I(0)
    val = h * acc / (14 * iv.pi)
    print(("lower" if left else "upper") + " bound for c_0(1/28): %s" % mp.nstr(mp.mpf(val.a if left else val.b), 12))
