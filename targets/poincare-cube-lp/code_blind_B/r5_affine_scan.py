"""R5 scan (evidence only): A(a,p) = 1 + |a|^p - E|a+Z|^p, Z ~ N(0,1), divided by delta = 2 - p.
Also the first-order coefficient c(a) = (E u((a+Z)^2) - u(a^2))/2, u(t) = t log t.
"""
import mpmath as mp

mp.mp.dps = 30


def EabsP(a, p):
    f = lambda z: abs(a + z) ** p * mp.npdf(z)
    pts = [-mp.inf, -a - 8, -a, -a + 8, mp.inf] if abs(a) < 30 else [-mp.inf, -a, mp.inf]
    pts = sorted(set(pts))
    return mp.quad(f, pts)


def A(a, p):
    return 1 + abs(a) ** p - EabsP(a, p)


def c1(a):
    u = lambda t: t * mp.log(t) if t > 0 else mp.mpf(0)
    f = lambda z: u((a + z) ** 2) * mp.npdf(z)
    return (mp.quad(f, [-mp.inf, -a - 8, -a, -a + 8, mp.inf]) - u(a * a)) / 2


if __name__ == "__main__":
    print("first-order coefficient c(a):")
    for a in [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3, 5, 10]:
        print(f"  a={a:6}: c={mp.nstr(c1(mp.mpf(a)), 10)}")
    for p in [1.9, 1.95, 1.99, 1.999]:
        d = 2 - mp.mpf(p)
        best = None
        for i in range(0, 401):
            a = mp.mpf(i) / 40
            v = A(a, mp.mpf(p)) / d
            if best is None or v < best[1]:
                best = (a, v)
        # tails
        tail = [mp.nstr(A(mp.mpf(a), mp.mpf(p)) / d, 8) for a in [20, 50, 100, 1000]]
        print(f"p={p}: min_a A/delta on [0,10] = {mp.nstr(best[1], 10)} at a={mp.nstr(best[0], 5)};  A/delta at a=20,50,100,1000: {tail}")
