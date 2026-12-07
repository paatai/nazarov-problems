"""Numerical cross-checks (evidence only) for claims A1(b),(c) and A3 (iii)=>(ii).

Conventions: T = R/Z, fhat(k) = int f e^{-2 pi i k x} dx, conjugate function Ht with symbol -i sgn k,
Ht f(x) = p.v. int_0^1 f(y) cot(pi (x - y)) dy, Lambda = d/dx Ht.
"""
import mpmath as mp

mp.mp.dps = 30
pi = mp.pi


def V(x):
    x = x - mp.floor(x)
    return 2 / pi * mp.log(mp.cot(pi * x / 2))


def q(z):
    return 1 + 8 / pi**2 * mp.atanh(mp.sqrt(z)) ** 2


def conj_fn(f, x, sing):
    """Ht f(x) = int_0^1 (f(y) - f(x)) cot(pi (x - y)) dy; sing = interior singular points of f."""
    fx = f(x)
    pts = sorted(set([mp.mpf(0), mp.mpf(1), x] + list(sing)))
    return mp.quad(lambda y: (f(y) - fx) * mp.cot(pi * (x - y)), pts)


def h(k):
    return mp.fsum(mp.mpf(1) / (2 * j + 1) for j in range(k))


def main():
    print("A1(c): (1/2)V^2 + Ht V at sample points (should be 1/2)")
    for x in [mp.mpf("0.03"), mp.mpf("0.1"), mp.mpf("0.25"), mp.mpf("0.5"), mp.mpf("0.77"), mp.mpf("0.95")]:
        val = V(x) ** 2 / 2 + conj_fn(V, x, [])
        print(f"  x={float(x):.2f}  value={mp.nstr(val, 15)}")

    print("A1(b): Vhat(k) numerically vs -(4i/pi^2) h_k/k")
    for k in [1, 2, 3, 5, 10]:
        num = mp.quad(lambda y: V(y) * mp.expj(-2 * pi * k * y), [0, 0.5, 1])
        exact = -4j / pi**2 * h(k) / k
        print(f"  k={k}: numeric={mp.nstr(num, 12)}  formula={mp.nstr(exact, 12)}")

    s = mp.nsum(lambda k: h(int(k)) ** 2 / k**2, [1, mp.inf], method="direct", steps=[20000]) if False else None
    # partial sum + crude tail for sum h_k^2/k^2 = pi^4/32  (int V^2 = 1)
    K = 20000
    hk = mp.mpf(0)
    tot = mp.mpf(0)
    for k in range(1, K + 1):
        hk += mp.mpf(1) / (2 * k - 1)
        tot += hk**2 / k**2
    # tail ~ int_K^inf (0.5 log(4x e^gamma))^2 / x^2 dx
    c = mp.log(4) + mp.euler
    tail = mp.quad(lambda x: (0.5 * (mp.log(x) + c)) ** 2 / x**2, [K, mp.inf])
    print(f"sum h_k^2/k^2 ~ {mp.nstr(tot + tail, 10)} vs pi^4/32 = {mp.nstr(pi**4/32, 10)}")
    print(f"int V^2 = {mp.nstr(mp.quad(lambda y: V(y)**2, [0, 0.5, 1]), 15)} (should be 1)")

    print("A3 (iii)=>(ii): I(z) = z (z-a)/(1-conj(a) z), a complex")
    a = mp.mpc("0.3", "0.45")

    def I(z):
        return z * (z - a) / (1 - mp.conj(a) * z)

    def u(x):
        z = mp.expj(2 * pi * x)
        w = I(z)
        return mp.im(q(w))

    b = mp.im(a)
    roots = [1j * b + mp.sqrt(1 - b**2), 1j * b - mp.sqrt(1 - b**2)]
    sing = []
    for z in roots:
        t = mp.arg(z) / (2 * pi)
        sing.append(t - mp.floor(t))
    print("  singular points (I* = 1):", [mp.nstr(t, 10) for t in sing], " check |I-1|:",
          [mp.nstr(abs(I(mp.expj(2 * pi * t)) - 1), 3) for t in sing])
    pts = sorted([mp.mpf(0), mp.mpf(1)] + sing)
    mean_u = mp.quad(u, pts)
    l2 = mp.quad(lambda y: u(y) ** 2, pts)
    print(f"  mean u = {mp.nstr(mean_u, 12)}, Im q(I(0)) = {mp.nstr(mp.im(q(I(0))), 12)}")
    print(f"  C predicted = Re q(I(0)) - 1/2 = {mp.nstr(mp.re(q(I(0))) - 0.5, 12)};  (1/2) int u^2 = {mp.nstr(l2/2, 12)}")
    for x in [mp.mpf("0.07"), mp.mpf("0.2"), mp.mpf("0.41"), mp.mpf("0.66"), mp.mpf("0.9")]:
        val = u(x) ** 2 / 2 + conj_fn(u, x, sing)
        print(f"  x={float(x):.2f}  (1/2)u^2 + Ht u = {mp.nstr(val, 12)}")


if __name__ == "__main__":
    main()
