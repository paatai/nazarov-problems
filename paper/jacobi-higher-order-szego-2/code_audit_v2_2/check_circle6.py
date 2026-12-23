# Curated by Paata Ivanisvili
# Paper audit 2 of version 2, Section 8, circle.
#  1. k_6 + 16(v^2+v) in the proof of Proposition 8.1, from the Schur recursion (no use of the symbols).
#  2. Orders of kappa_4 (formula (2.5)) in the cases (K1), (K2), (K3) for multiplicities up to 4: kappa_4(eps x)/eps^order stays bounded.
#  3. Upper bound of Proposition 8.4 for slowly varying waves at critical points of different multiplicities, resonances included:
#     with amplitude t, frequency shift t^(2/m) (type m >= 2) and amplitude, shift t^(3/2) (type 1) the energy per site H is O(t^6).
#     The shifts must be multiples of 2 pi / P; P is so large that they are accurate to about 2.5 per cent.
from mpmath import mp, mpf, mpc, cos, sin, pi, exp, log, cot, sqrt
import random

mp.dps = 50


def weight_coeffs(crit):
    """Fourier coefficients of prod (1-cos(theta-theta_k))^{m_k}, as dict j -> W_j."""
    W = {0: mpc(1)}
    for th, m in crit:
        for _ in range(m):
            f = {0: mpc(1), 1: -exp(-1j * th) / 2, -1: -exp(1j * th) / 2}
            N = {}
            for a, x in W.items():
                for b, y in f.items():
                    N[a + b] = N.get(a + b, 0) + x * y
            W = N
    return W


def W_at(W, phi):
    return sum(c * exp(1j * j * phi) for j, c in W.items()).real


def mul(a, b, M):
    r = [mpc(0)] * (M + 1)
    for i, x in enumerate(a):
        if x != 0:
            for j in range(M + 1 - i):
                r[i + j] += x * b[j]
    return r


def mean_h(alpha, W):
    """Mean over a period of the local terms h, from the Schur recursion for Taylor coefficients up to order M."""
    P = len(alpha)
    M = max(W)
    n1 = P + M + 2
    f = [mpc(0)] * (M + 1)
    total = mpf(0)
    for n in range(n1, -1, -1):
        a = alpha[n % P]
        zf = [mpc(0)] + f[:M]
        den = [mp.conj(a) * x for x in zf]
        den[0] += 1
        if n < P:
            L = [mpc(0)] * (M + 1)
            for k in range(1, M + 1):
                s = k * den[k]
                for i in range(1, k):
                    s -= i * L[i] * den[k - i]
                L[k] = s / k
            total += -W[0].real * log(1 - abs(a) ** 2) + 2 * sum((W[-j] * L[j]).real for j in range(1, M + 1))
        inv = [mpc(0)] * (M + 1)
        inv[0] = mpc(1)
        for k in range(1, M + 1):
            inv[k] = -sum(den[i] * inv[k - i] for i in range(1, k + 1))
        num = zf[:]
        num[0] += a
        f = mul(num, inv, M)
    return total / P


print("1. t^{-6} * mean of h for 2t cos(pi n/4) + 2 t^3 v cos(3 pi n/4), W = (1-cos(th-pi/4))^3 (1-cos(th+pi/4))^3")
W = weight_coeffs([(pi / 4, 3), (-pi / 4, 3)])
print("   W(3pi/4) =", mp.nstr(W_at(W, 3 * pi / 4), 12))
for v in [mpf(0), mpf(-1) / 2, mpf(-1), mpf(1), mpf(1) / 3]:
    row = []
    for t in [mpf(10) ** -2, mpf(10) ** -3, mpf(10) ** -4]:
        al = [mpc(2 * t * cos(pi * n / 4) + 2 * t ** 3 * v * cos(3 * pi * n / 4)) for n in range(8)]
        row.append(mean_h(al, W) / t ** 6)
    print("   v =", mp.nstr(v, 4), [mp.nstr(x, 9) for x in row], " minus 16(v^2+v):", mp.nstr(row[-1] - 16 * (v * v + v), 9))


def kappa4(W, a, b, c, d):
    u, up = c - a, c - b
    w = [W_at(W, x) for x in (a, b, c, d)]
    return (sum(w) + cot(u / 2) * cot(up / 2) * (w[2] + w[3] - w[0] - w[1])) / 8


print("2. max |kappa_4(eps x)| / eps^order over 6 random directions (must stay bounded as eps -> 0)")
random.seed(5)


def order_test(name, crit, idx, order):
    W = weight_coeffs(crit)
    th = [crit[i][0] for i in idx]
    out = []
    dirs = [[mpf(random.uniform(-1, 1)) for _ in range(3)] for _ in range(6)]
    for eps in [mpf(10) ** -2, mpf(10) ** -4, mpf(10) ** -6]:
        m = mpf(0)
        for x in dirs:
            xa, xb, xc = [eps * y for y in x]
            xd = xa + xb - xc
            m = max(m, abs(kappa4(W, th[0] + xa, th[1] + xb, th[2] + xc, th[3] + xd)))
        out.append(m / eps ** order)
    print("  ", name, "order", order, [mp.nstr(z, 6) for z in out])


for m in (2, 3, 4):
    order_test("(K3), m = %d" % m, [(mpf("0.7"), m), (mpf("2.1"), 1)], (0, 0, 0, 0), 2 * m - 2)
for m, l in ((3, 1), (3, 2), (4, 3)):
    order_test("(K2), m_k, m_l = %d, %d" % (m, l), [(mpf("0.7"), m), (mpf("2.1"), l)], (0, 1, 0, 1), min(2 * m - 1, 2 * l - 1))
# (K1): theta_1+theta_1 = theta_2+theta_3 and theta_1+theta_2 = theta_3+theta_4
order_test("(K1), a=b, types 3;2,4", [(mpf(1), 3), (mpf("0.4"), 2), (mpf("1.6"), 4)], (0, 0, 1, 2), 4)
order_test("(K1), four points, types 3,3;4,3", [(mpf("0.3"), 3), (mpf("1.9"), 3), (mpf("0.8"), 4), (mpf("1.4"), 3)], (0, 1, 2, 3), 6)

print("3. H/t^6 for slowly varying waves (bounded as t -> 0)")


def energy_test(name, thetas, mults, ts):
    # thetas are multiples of 2 pi / 24; the period P is chosen such that the smallest shift is about 12 units 2 pi / P (one unit if there is a type 1)
    W = weight_coeffs([(2 * pi * mpf(k) / 24, m) for k, m in zip(thetas, mults)])
    for t in ts:
        t = mpf(t)
        want = [t ** mpf(1.5) if m == 1 else t ** (mpf(2) / m) for m in mults]
        P = 24 * int(mp.ceil((1 if 1 in mults else 12) * 2 * pi / min(want) / 24))
        amps = [t ** mpf(1.5) if m == 1 else t for m in mults]
        shifts = [2 * pi * mp.nint(x * P / (2 * pi)) / P for x in want]
        fr = [2 * pi * mpf(k) / 24 + s for k, s in zip(thetas, shifts)]
        al = [sum(a * exp(-1j * (f * n + mpf(i) / 3)) for i, (a, f) in enumerate(zip(amps, fr))) for n in range(P)]
        print("   %s t = %s  P = %d  H/t^6 = %s" % (name, mp.nstr(t, 4), P, mp.nstr(mean_h(al, W) / t ** 6, 7)))


mp.dps = 30
energy_test("types 3,3 at +-pi/4;", [3, -3], [3, 3], ["0.05", "0.02", "0.005", "0.001"])
energy_test("types 3,2 at pi/3, -pi/6;", [4, -2], [3, 2], ["0.05", "0.02", "0.005"])
energy_test("types 3,2,1 at 0, pi/2, pi/4 (0+pi/2 = 2 pi/4);", [0, 6, 3], [3, 2, 1], ["0.05", "0.02", "0.01"])
energy_test("types 4,3 at pi/3, -pi/6;", [4, -2], [4, 3], ["0.05", "0.02", "0.005"])
energy_test("types 1,4,3 at 0, pi/2, pi/4;", [0, 6, 3], [1, 4, 3], ["0.05", "0.02", "0.01"])
