"""Evidence for the constants in the R5 proof (blind_reconstruction_B.md, section R5).
M(a) = E[X log^2 X max(1, X^{-delta/2})], X = (a+Z)^2, |a| <= 1, delta = 0.1 (the proof bounds it by 12.78).
EG(a) = E[(a+Z)^2 log (a+Z)^2] >= 2 - gamma - log 2 (proof: convexity in a).
Also A(a,p)/delta near a=0 and the stable large-a evaluation."""
import mpmath as mp

mp.mp.dps = 30


def E(f, a):
    pts = sorted(set([-mp.inf, -a - 1, -a, -a + 1, 0, mp.inf]))
    return mp.quad(lambda z: f(a + z) * mp.npdf(z), pts)


def M(a, d):
    def f(y):
        X = y * y
        if X == 0:
            return mp.mpf(0)
        return X * mp.log(X) ** 2 * max(1, X ** (-d / 2))
    return E(f, a)


def EG(a):
    return E(lambda y: (y * y * mp.log(y * y)) if y != 0 else mp.mpf(0), a)


if __name__ == "__main__":
    print("2 - gamma - log 2 =", mp.nstr(2 - mp.euler - mp.log(2), 12))
    mx = 0
    for i in range(0, 11):
        a = mp.mpf(i) / 10
        m = M(a, mp.mpf("0.1"))
        mx = max(mx, m)
        print(f"a={mp.nstr(a,3)}: M(a)={mp.nstr(m,8)}  EG(a)={mp.nstr(EG(a),8)}")
    print("max M on [0,1] (delta=0.1):", mp.nstr(mx, 8), " (proof bound 12.78)")
    # stable evaluation of A(a,p) = 1 + |a|^p - E|a+Z|^p for large a: E[|a+Z|^p - a^p - p a^{p-1} Z]
    for p in [mp.mpf("1.9"), mp.mpf("1.99")]:
        d = 2 - p
        row = []
        for a in [1, 2, 5, 10, 30, 100, 1000]:
            a = mp.mpf(a)
            f = lambda z: (abs(a + z) ** p - a ** p - p * a ** (p - 1) * z) * mp.npdf(z)
            val = mp.quad(f, sorted(set([-mp.inf, -a, -10, 0, 10, mp.inf])))
            row.append(mp.nstr((1 - val) / d, 6))
        print(f"p={p}: A/delta at a=1,2,5,10,30,100,1000:", row)
