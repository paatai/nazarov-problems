"""P1 check: f(x)=exp(-pi x^2).  alpha_f(a)=int_a^inf exp(-pi t^2/2) dt, beta_f(b)=int_b^inf exp(-2 pi xi^2) dxi.
On the ray a=2b, e^{pi a b}(alpha+beta) ~ 3/(4 pi b).  Single-threaded, mpmath (exact erfc)."""
import mpmath as mp

mp.mp.dps = 50


def alpha(a):
    # int_a^inf e^{-pi t^2/2} dt = (1/sqrt(2)) * erfc(a sqrt(pi/2))   [since int_x^inf e^{-c t^2} = sqrt(pi/c)/2 erfc(x sqrt c)]
    c = mp.pi / 2
    return mp.sqrt(mp.pi / c) / 2 * mp.erfc(a * mp.sqrt(c))


def beta(b):
    c = 2 * mp.pi
    return mp.sqrt(mp.pi / c) / 2 * mp.erfc(b * mp.sqrt(c))


if __name__ == "__main__":
    print("b, e^{pi ab}(alpha+beta) on a=2b, times b, 3/(4pi)=", mp.nstr(3 / (4 * mp.pi), 8))
    for b in [1, 2, 4, 8, 16, 32]:
        a = 2 * b
        val = mp.e ** (mp.pi * a * b) * (alpha(a) + beta(b))
        print(b, mp.nstr(val, 10), mp.nstr(val * b, 10))
    print("C slightly above pi: e^{C ab}(alpha+beta) minimized over a for fixed b (should grow):")
    for C in [mp.pi * 1.05]:
        for b in [2, 4, 8]:
            best = min((mp.e ** (C * a * b) * (alpha(a) + beta(b)), a) for a in [b * (1.5 + 0.01 * j) for j in range(101)])
            print("C=%.4f b=%d min_a value=%s at a=%s" % (float(C), b, mp.nstr(best[0], 6), mp.nstr(best[1], 5)))
