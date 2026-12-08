"""Refined checks: H3 direct paired sums (partial sums + Euler-Maclaurin tail) and H6 at small beta."""
import mpmath as mp

mp.mp.dps = 30


def paired_sum(a, b, beta, M=20000):
    """sum_{n>=0} [(3n+a)^-beta - (3n+b)^-beta] by partial sum to M-1 plus Euler-Maclaurin tail."""
    s = mp.fsum((3 * n + a) ** (-beta) - (3 * n + b) ** (-beta) for n in range(M))
    f = lambda x: (3 * x + a) ** (-beta) - (3 * x + b) ** (-beta)
    tail = mp.quad(f, [M, mp.inf]) + f(M) / 2 - mp.diff(f, M) / 12
    return s + tail


def S3(y0, beta):
    return 3 ** (-beta) * (mp.zeta(beta, y0 / 3) - mp.zeta(beta, 1 - y0 / 3))


for beta in [mp.mpf("0.15"), mp.mpf("0.5")]:
    for delta in [mp.mpf("-0.24"), mp.mpf("0.2")]:
        d1 = paired_sum(1 + delta, 2 - delta, beta)
        d2 = paired_sum(2 + 2 * delta, 1 - 2 * delta, beta)
        print(f"H3 beta={beta} delta={delta}: A1 direct={mp.nstr(d1,12)} zeta={mp.nstr(S3(1+delta,beta),12)}; "
              f"A2 direct={mp.nstr(d2,12)} zeta={mp.nstr(S3(2+2*delta,beta),12)}")

for beta in [mp.mpf("0.2"), mp.mpf("0.05")]:
    a = beta / 2
    closed = mp.pi * mp.cot(mp.pi * a) * mp.beta(a, 1 - beta)
    # log form after c = w^{1/a}: a^{-2} int_0^1 (1-w^{1/a})^{-beta} log(1/w) dw
    logform = a ** (-2) * mp.quad(lambda w: (1 - w ** (1 / a)) ** (-beta) * mp.log(1 / w), [0, 0.5, 0.9, 0.99, 1])
    print(f"H6 beta={beta}: Theta closed={mp.nstr(closed,15)}  log-form={mp.nstr(logform,15)}")
    # field at t=1: B(a,1-beta) - int_1^inf (v-1)^{-beta} v^{a-1} dv; far part on dyadic pieces + tail
    pts = [1, mp.mpf("1.5"), 2] + [2 ** k for k in range(2, 200)]
    far = mp.fsum(mp.quad(lambda v: (v - 1) ** (-beta) * v ** (a - 1), [pts[i], pts[i + 1]]) for i in range(len(pts) - 1))
    V = pts[-1]
    far += V ** (-a) / a  # tail ~ int_V^inf v^{-1-a} dv (relative error O(1/V))
    print(f"   field at t=1 (should be 0): {mp.nstr(mp.beta(a, 1 - beta) - far, 10)}")
