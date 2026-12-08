"""Independent numerical checks for paper audit 1 (evidence only).

Written from the statements in main.tex, without reusing the paper's scripts.
"""
import mpmath as mp

mp.mp.dps = 30


def k(t, beta):
    if t == 0:
        return mp.mpf(0)
    return mp.sign(t) * abs(t) ** (-beta)


# 1. c_{d,s} closed form versus direct radial integration over R^{d-1}
print("1. c_{d,s}")
for d, s in [(2, 1.3), (3, 2.5), (4, 3.2), (5, 4.9)]:
    beta = mp.mpf(s) - d + 1
    n = d - 1
    surf = 2 * mp.pi ** (mp.mpf(n) / 2) / mp.gamma(mp.mpf(n) / 2)
    direct = surf * mp.quad(lambda r: r ** (n - 1) * (1 + r * r) ** (-(mp.mpf(s) + 1) / 2), [0, 1, mp.inf])
    closed = mp.pi ** (mp.mpf(n) / 2) * mp.gamma((beta + 1) / 2) / mp.gamma((mp.mpf(s) + 1) / 2)
    print("   d=%d s=%.2f direct=%s closed=%s diff=%.2e" % (d, s, mp.nstr(direct, 15), mp.nstr(closed, 15), abs(direct - closed)))


# 2. Remark 4.1(c): a/b = -A_2/A_1 via the Hurwitz zeta form (P = 3)
def Phi(y, P, beta):
    y0 = mp.fmod(y, P)
    if y0 < 0:
        y0 += P
    if y0 == 0:
        return mp.mpf(0)
    return P ** (-beta) * (mp.zeta(beta, y0 / P) - mp.zeta(beta, 1 - y0 / P))


print("2. ratios a/b in Remark 4.1(c)")
for beta, delta in [(0.3, 0.25), (0.5, -0.1), (0.7, 0.4)]:
    beta = mp.mpf(beta); delta = mp.mpf(delta)
    A1 = Phi(1 + delta, 3, beta)
    A2 = Phi(2 + 2 * delta, 3, beta)
    # direct series check of A1 with Richardson-free tail: sum to M plus integral tail
    M = 4000
    A1dir = mp.nsum(lambda n: (3 * n + 1 + delta) ** (-beta) - (3 * n + 2 - delta) ** (-beta), [0, mp.inf])
    print("   beta=%s delta=%s a/b=%s  |A1(zeta)-A1(series)|=%.1e" % (beta, delta, mp.nstr(-A2 / A1, 11), abs(A1 - A1dir)))

# 3. Theorem C: fields at the three atoms by direct symmetric lattice sums (independent of zeta)
print("3. Theorem C, field differences by direct sums (beta=0.4, delta=0.3)")
beta = mp.mpf('0.4'); delta = mp.mpf('0.3')
A1 = Phi(1 + delta, 3, beta); A2 = Phi(2 + 2 * delta, 3, beta)
a, b = -A2, A1
q = [mp.mpf(0), 1 + delta, 2 - delta]
c = [a, b, b]


def field_diff(p, r, M=20000):
    # W(p) - W(r) = sum over atoms of c*(k(p-tau)-k(r-tau)), absolutely convergent; tail by Euler-Maclaurin-free nsum
    tot = mp.mpf(0)
    for sig in range(3):
        f = lambda m: c[sig] * (k(p - q[sig] - 3 * m, beta) - k(r - q[sig] - 3 * m, beta))
        tot += mp.nsum(f, [-mp.inf, mp.inf])
    return tot


print("   W(q1)-W(q0) =", mp.nstr(field_diff(q[1], q[0]), 5), " W(q2)-W(q0) =", mp.nstr(field_diff(q[2], q[0]), 5))
print("   control (a*1.3):", end=" ")
c = [1.3 * a, b, b]
print(mp.nstr(field_diff(q[1], q[0]), 5))

# 4. Lemma 4.2: S(theta) = Im Li_beta(e^{i theta}) vs integral formula; positivity on a grid
print("4. Lemma 4.2")
for beta in [mp.mpf('0.05'), mp.mpf('0.3'), mp.mpf('0.7'), mp.mpf('0.95')]:
    worst = mp.mpf(0); minS = mp.inf
    for th in [mp.mpf(i) / 20 * mp.pi for i in range(1, 20)]:
        S1 = mp.im(mp.polylog(beta, mp.exp(1j * th)))
        S2 = mp.sin(th) / mp.gamma(beta) * mp.quad(lambda u: u ** (beta - 1) * mp.exp(-u) / (1 - 2 * mp.exp(-u) * mp.cos(th) + mp.exp(-2 * u)), [0, 1, mp.inf])
        worst = max(worst, abs(S1 - S2)); minS = min(minS, S1)
    print("   beta=%s max|polylog-integral|=%.1e  min S on grid=%s" % (beta, worst, mp.nstr(minS, 6)))

# 5. Proposition G: Theta closed form vs int e(x) x^lambda dx, and the quoted values 16.474873, 6.980081
print("5. Proposition G")
for beta in [mp.mpf('0.5'), mp.mpf('0.8'), mp.mpf('0.3')]:
    lam = beta / 2 - 1
    Theta = mp.pi * mp.cot(mp.pi * beta / 2) * mp.beta(beta / 2, 1 - beta)
    Tlog = mp.quad(lambda u: (1 - u) ** (-beta) * u ** lam * mp.log(1 / u), [0, mp.mpf(1) / 2, 1])

    def e(x):
        if x < 1:
            return mp.quad(lambda w: w ** (-beta) * (x + w) ** lam, [1, mp.inf])
        return mp.quad(lambda v: v ** (-beta) * ((x - v) ** lam - (x + v) ** lam), [0, 1])
    Tint = mp.quad(lambda x: e(x) * x ** lam, [0, 1, 2, 10, mp.inf])
    # field zero at t = 1.7 for gamma = lambda, sign change at lambda +- 0.05
    def V(g, t=mp.mpf('1.7')):
        return t ** (1 - beta + g) * (mp.beta(g + 1, 1 - beta) - mp.beta(beta - g - 1, 1 - beta))
    print("   beta=%s Theta=%s  |Theta-logint|=%.1e |Theta-int e x^lam|=%.1e  V(lam-.05)=%s V(lam+.05)=%s" % (
        beta, mp.nstr(Theta, 9), abs(Theta - Tlog), abs(Theta - Tint), mp.nstr(V(lam - 0.05), 4), mp.nstr(V(lam + 0.05), 4)))
    # direct check of the Beta-form of the field by quadrature at t=1.7
    t = mp.mpf('1.7')
    Vq = mp.quad(lambda tau: k(t - tau, beta) * tau ** lam, [0, t, 2 * t, mp.inf])
    print("      quadrature field at t=1.7, gamma=lambda: %.1e" % abs(Vq))

# 6. Remark 6.1(a): int_0^inf |1-u|^{-beta} u^lambda du = 2 B(beta/2, 1-beta)
print("6. Remark 6.1(a)")
for beta in [mp.mpf('0.3'), mp.mpf('0.7')]:
    lam = beta / 2 - 1
    I = mp.quad(lambda u: abs(1 - u) ** (-beta) * u ** lam, [0, 1, 2, mp.inf])
    print("   beta=%s diff=%.1e" % (beta, abs(I - 2 * mp.beta(beta / 2, 1 - beta))))

# 7. Proposition H: hat Phi_1(m) vs closed form, via int_{-n}^{n+1} k(y) e^{-2 pi i m y} dy (oscillatory quad)
print("7. Fourier coefficients of Phi_1")
for beta in [mp.mpf('0.3'), mp.mpf('0.6')]:
    for m in [1, 2, -3]:
        w = 2 * mp.pi * abs(m)
        sine = mp.quadosc(lambda y: y ** (-beta) * mp.sin(w * y), [0, mp.inf], omega=w)
        num = -2j * mp.sign(m) * sine
        closed = -2j * mp.sign(m) * mp.gamma(1 - beta) * mp.cos(mp.pi * beta / 2) * w ** (beta - 1)
        # also the period integral of Phi_1 directly
        per = mp.quad(lambda y: Phi(y, 1, beta) * mp.exp(-2j * mp.pi * m * y), [0, mp.mpf(1) / 2, 1])
        print("   beta=%s m=%d |sine-closed|=%.1e |period-closed|=%.1e" % (beta, m, abs(num - closed), abs(per - closed)))
