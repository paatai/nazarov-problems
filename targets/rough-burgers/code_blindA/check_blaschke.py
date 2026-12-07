"""A3 (iii)=>(ii) with Blaschke products B, B(0) != 0 (evidence only).

u = Im q(B*) should satisfy (1/2)u^2 + Ht u = C with C = Re q(B(0)) - 1/2 = (1/2) int u^2 and mean u = Im q(B(0)).
"""
import mpmath as mp

mp.mp.dps = 30
pi = mp.pi


def q(z):
    return 1 + 8 / pi**2 * mp.atanh(mp.sqrt(z)) ** 2


def make_blaschke(zeros, gamma=0):
    c = mp.expj(gamma)

    def B(z):
        val = c
        for a in zeros:
            val *= (z - a) / (1 - mp.conj(a) * z)
        return val

    # B(z) = 1  <=>  c prod (z - a) - prod (1 - conj(a) z) = 0
    p1 = [mp.mpc(1)]
    p2 = [mp.mpc(1)]
    for a in zeros:
        p1 = [x - (a * y) for x, y in zip(p1 + [0], [0] + p1)]           # multiply by (z - a)
        p2 = [x - (mp.conj(a) * y) for x, y in zip(p2 + [0], [0] + p2)]  # multiply by (1 - conj(a) z), ascending powers
    # p1 is in descending powers? build both in ascending powers explicitly instead
    n = len(zeros)
    asc1 = [mp.mpc(1)]
    asc2 = [mp.mpc(1)]
    for a in zeros:
        asc1 = [(-a) * asc1[0]] + [asc1[i - 1] + (-a) * asc1[i] for i in range(1, len(asc1))] + [asc1[-1]]
        asc2 = [asc2[0]] + [asc2[i] + (-mp.conj(a)) * asc2[i - 1] for i in range(1, len(asc2))] + [(-mp.conj(a)) * asc2[-1]]
    poly_asc = [c * x - y for x, y in zip(asc1, asc2)]
    roots = mp.polyroots(list(reversed(poly_asc)), maxsteps=200, extraprec=60)
    sing = []
    for z in roots:
        t = mp.arg(z) / (2 * pi)
        sing.append(t - mp.floor(t))
    return B, sorted(sing)


def conj_fn(f, x, sing):
    fx = f(x)
    pts = sorted(set([mp.mpf(0), mp.mpf(1), x] + list(sing)))
    return mp.quad(lambda y: (f(y) - fx) * mp.cot(pi * (x - y)), pts)


def test(zeros, gamma=0):
    B, sing = make_blaschke(zeros, gamma)
    u = lambda x: mp.im(q(B(mp.expj(2 * pi * x))))
    print(f"zeros={[mp.nstr(a, 4) for a in zeros]}, gamma={gamma}")
    print("  singular points:", [mp.nstr(t, 8) for t in sing],
          " |B-1| there:", [mp.nstr(abs(B(mp.expj(2 * pi * t)) - 1), 2) for t in sing])
    pts = sorted([mp.mpf(0), mp.mpf(1)] + sing)
    mean_u = mp.quad(u, pts)
    l2 = mp.quad(lambda y: u(y) ** 2, pts)
    print(f"  mean u = {mp.nstr(mean_u, 12)}   Im q(B(0)) = {mp.nstr(mp.im(q(B(0))), 12)}")
    print(f"  (1/2) int u^2 = {mp.nstr(l2 / 2, 12)}   Re q(B(0)) - 1/2 = {mp.nstr(mp.re(q(B(0))) - 0.5, 12)}")
    for x in [mp.mpf("0.13"), mp.mpf("0.37"), mp.mpf("0.58"), mp.mpf("0.81")]:
        val = u(x) ** 2 / 2 + conj_fn(u, x, sing)
        print(f"  x={float(x):.2f}  (1/2)u^2 + Ht u = {mp.nstr(val, 12)}")


if __name__ == "__main__":
    test([mp.mpc("0.3", "0.45")])
    test([mp.mpc("0.3", "0.45"), mp.mpc("-0.5", "0.2")], gamma=0.7)
    test([mp.mpc("0.6", "-0.6"), mp.mpc("0.1", "0.8"), mp.mpc("-0.2", "-0.3")], gamma=2.0)
