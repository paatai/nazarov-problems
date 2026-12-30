# Curated by Paata Ivanisvili
"""Section 21.6, linear estimate B >= 1-.35 e, own proof with four terms (the text uses 22 terms that are only in its archive).
Notation of the text: tau = derivative of the transport from the Gaussian to an isotropic even log-concave law, D0 = Id-E tau, 0<=D0<=Id,
n e = tr D0 + E tr l(tau), l(x)=x-1-log x, E tr (tau-1)^2 >= tr(6 D0-2 D0^2), B = 1-tr D0/n.
Weights w=t_+^q (t=x-1), H=int_0^t s^q/(1+s) ds, G=t^{2q+1}/((2q+1)(1+t)) for t>0, both 0 for t<0; J=H-k t, W=1+c t.
Lemma 13.1: E tr(H^2-G/2) <= |E H|^2.  E H>=0 and E J=E H+k D0 give |E H|^2 <= |E J|^2-k^2|D0|^2 <= E tr J^2/W - k^2|D0|^2 (E W=1-c D0<=Id).
So with (i) l+sum om (H^2-G/2-J^2/W) >= c0 t^2 for t>0 and, for x=1-N<1, psi(N)=l(1-N)-c0 N^2-sum om k^2 N^2/(1-c N):
(ii) psi convex, psi(0)=psi'(0)=0  (Jensen for traces and E(1-tau)_+ >= D0), one gets  n e >= sum_i d_i P(d_i),
P(d)=1+c0(6-2d)+K d+psi(d)/d, K=sum om k^2, d_i the eigenvalues of D0;  (iii) P>20/7 on (0,1).  Hence tr D0<=.35 n e."""
from ivl import *

c0 = Fraction("0.3375")
TERMS = [(Fraction(1, 2), Fraction(".28"), Fraction(".8"), Fraction(".3675")), (Fraction(3, 4), Fraction(".2"), Fraction(".8"), Fraction(".4782")),
         (Fraction(3, 4), Fraction(".24"), Fraction(".8"), Fraction(".3725")), (Fraction(2), Fraction(".1"), Fraction(".975"), Fraction(".00935"))]
NB = 200


def bj(q):
    b = [Fraction(1) / (1 + q)]
    for j in range(1, NB):
        b.append(b[-1] * j / (1 + q + j))
    return [Q(v) for v in b]


BQ = {q: bj(q) for q, _, _, _ in TERMS}


def h(q, t):
    """lower bound of H/t (truncated positive series in y=t/(1+t)); exact for q=2"""
    if q == 2 and t > Q("0.01"):
        return t / 2 - 1 + (1 + t).log() / t
    y = t / (1 + t); s = arb(0)
    for v in reversed(BQ[q]):
        s = s * y + v
    return t ** Q(q) / (1 + t) * s


def part_i():
    # near 0: l/t^2 >= 1/(2(1+2t/3)); nonnegative terms of the numerator dropped
    eps = Fraction(1, 10 ** 5); T = fival(0, eps)
    v = 1 / (2 * (1 + 2 * T / 3)) - Q(c0)
    for q, k, c, om in TERMS:
        v -= Q(om) * (Q(k * k) + Q(eps) ** Q(2 * q - 1) / Q(2 * (2 * q + 1)))
    assert v > 0, v
    print("(i) 0<t<1e-5: margin %.4f" % lo(v))

    def ok(a, b):
        """l/t^2 decreasing, h increasing, (c t h^2+2kh-k^2)/(1+ct) increasing in h and t"""
        t1, t2, box = Q(a), Q(b), fival(a, b)
        v = (t2 - (1 + t2).log()) / (t2 * t2) - Q(c0)
        for q, k, c, om in TERMS:
            hh = h(q, t1); num = Q(c) * t1 * hh * hh + 2 * Q(k) * hh - Q(k * k)
            v += Q(om) * (num / (1 + Q(c) * t1) - box ** Q(2 * q - 1) / (Q(2 * (2 * q + 1)) * (1 + box)))
        return bool(v > 0)
    st, n = [(eps, Fraction(64))], 0
    while st:
        a, b = st.pop()
        if ok(a, b):
            n += 1; continue
        assert b - a > Fraction(1, 10 ** 9), float(a)
        m = Fraction(float((a * b) ** .5)).limit_denominator(10 ** 12) if b > 2 * a else (a + b) / 2
        st += [(a, m), (m, b)]
    print("(i) 1e-5<=t<=64 proved with", n, "intervals")
    # t>=64: h_2>=.48 t; the q=2 term is >= om t^2 (.48^2 ct/(1+ct) - 1/10) - om k^2 ; the terms q<2 are >= -om(k^2+t^{2q-2}/(2(2q+1))) >= -om (k^2+1/4)
    q, k, c, om = TERMS[-1]
    assert Q(".02") * 64 >= 1
    low = Q(".48") ** 2 * Q(c) * 64 / (1 + Q(c) * 64) - Q("0.1"); assert low > 0
    tot = Q(om) * low * 64 * 64 - Q(c0) - sum((Q(o * (kk * kk + Fraction(1, 4))) for qq, kk, _, o in TERMS), arb(0))
    assert tot > 0; print("(i) t>=64: margin %.3f" % lo(tot))


def part_ii():
    # psi''(N)=1/(1-N)^2-2 c0-2 sum om k^2/(1-cN)^3, multiplied by (1-N)^2
    f = lambda N: 1 - 2 * Q(c0) * (1 - N) ** 2 - sum((2 * Q(om * k * k) * (1 - N) ** 2 / (1 - Q(c) * N) ** 3 for q, k, c, om in TERMS), arb(0))
    n = cover(lambda N: bool(f(N) > 0), 0, 1)
    print("(ii) psi convex on [0,1): %d intervals, value at 0: %.4f" % (n, lo(f(arb(0)))))


def part_iii():
    K = sum(om * k * k for q, k, c, om in TERMS)

    def P(d):
        # psi(d)/d = -1-log(1-d)/d - c0 d - sum om k^2 d/(1-cd)
        return 1 + Q(c0) * (6 - 2 * d) + Q(K) * d - 1 - (1 - d).log() / d - Q(c0) * d - sum((Q(om * k * k) * d / (1 - Q(c) * d) for q, k, c, om in TERMS), arb(0))
    need = Q(Fraction(20, 7))
    # d<=.01: -log(1-d)/d>=1+d/2;  1-10^-6<=d<1: -log(1-d)>=13
    T = fival(0, Fraction(1, 100))
    v = 1 + Q(c0) * (6 - 3 * T) + Q(K) * T + T / 2 - sum((Q(om * k * k) * T / (1 - Q(c) * T) for q, k, c, om in TERMS), arb(0))
    assert v > need
    n = cover(lambda d: bool(P(d) > need), Fraction(1, 100), 1 - Fraction(1, 10 ** 6))
    T = fival(1 - Fraction(1, 10 ** 6), 1)
    v = 13 + Q(c0) * (6 - 3 * T) + Q(K) * T - sum((Q(om * k * k) * T / (1 - Q(c) * T) for q, k, c, om in TERMS), arb(0)); assert v > need
    m = min(lo(P(Q(Fraction(i, 200)))) for i in range(2, 199))
    print("(iii) P>20/7=2.85714 on (0,1): %d intervals, smallest grid value %.4f" % (n, m))


if __name__ == "__main__":
    part_i(); part_ii(); part_iii()
    print("B >= 1-.35 e proved")
