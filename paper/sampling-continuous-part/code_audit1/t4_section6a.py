# Curated by Paata Ivanisvili
# Section 6 (a): the example b=1, E=(-0.54,-0.04) u (0.04,0.54), F = sin(pi x)/(pi x).
# u_E is computed from its derivative: for two intervals symmetric about 0,
#   d/dz (H_E)(z) = (z^2 - c^2) / sqrt((z^2-p^2)(z^2-r^2)),  p = 0.04, r = 0.54,
# where c in (0,p) is chosen such that the integral over the gap (-p,p) of the
# imaginary boundary flow vanishes, that is u_E = 0 on both sides of every gap.
# On E: u_E(x) = int_p^x (c^2 ... ) with a sign, see below.  Second check: u_E is
# computed by a completely different method, a Fourier-type collocation of the
# least harmonic majorant (single layer potential on R \ E replaced by a density on E).
import mpmath as mp
import numpy as np

mp.mp.dps = 25
p, r = mp.mpf('0.04'), mp.mpf('0.54')

# H_E' is real on the complement of E and purely imaginary on E (Re H_E const on E).
# H_E'(z) = P(z)/sqrt(prod (z-e_i)), P monic of degree 2, even: P = z^2 - k.
# u_E(r) - u_E(p) = 0:   int_p^r (x^2-k)/sqrt((x^2-p^2)(r^2-x^2)) dx = 0
w = lambda x: 1 / mp.sqrt((x * x - p * p) * (r * r - x * x))


def gauss(f, a, b, n=9):
    mid, h = (a + b) / 2, (b - a) / 2
    return mp.quad(lambda t: f(mid + h * mp.sin(t)) * h * mp.cos(t) if a < mid + h * mp.sin(t) < b else mp.mpf(0),
                   mp.linspace(-mp.pi / 2, mp.pi / 2, n))


I0 = gauss(w, p, r)
I2 = gauss(lambda x: x * x * w(x), p, r)
k = I2 / I0
print("k =", mp.nstr(k, 15), " (zero of H_E' inside E at x =", mp.nstr(mp.sqrt(k), 12), ")")


def uE(x):
    # u_E(x) = int_p^x (k-s^2) w(s) ds   (positive, zero at both ends)
    x = abs(x)
    f = lambda s: (k - s * s) * w(s)
    # substitution s = sqrt(p^2 + t^2) removes the singularity at p
    if x < mp.sqrt(k):
        T = mp.sqrt(x * x - p * p)
        g = lambda t: (k - p * p - t * t) / mp.sqrt(p * p + t * t) / mp.sqrt(r * r - p * p - t * t)
        return mp.quad(g, [0, T / 8, T / 2, T])
    T = mp.sqrt(r * r - x * x)
    g = lambda t: (r * r - t * t - k) / mp.sqrt(r * r - t * t) / mp.sqrt(r * r - p * p - t * t)
    return mp.quad(g, [0, T / 2, T])


L = 2 * (r - p)


def v(x):
    q = abs((x - (-p)) * (x - r) / ((x + r) * (x - p)))
    s = mp.sqrt(q)
    return L * s / (1 + q)


F2 = lambda x: (mp.sin(mp.pi * x) / (mp.pi * x)) ** 2
Iu = 2 * gauss(lambda x: mp.coth(mp.pi * uE(x)) * F2(x), p, r, 7)
Iv = gauss(lambda x: mp.coth(mp.pi * v(x)) * F2(x), p, r, 7) + gauss(lambda x: mp.coth(mp.pi * v(x)) * F2(x), -r, -p, 7)
print("int_E coth(pi u_E)|F|^2 =", mp.nstr(Iu, 12))
print("int_E coth(pi v)  |F|^2 =", mp.nstr(Iv, 12))
mx = max((uE(p + (r - p) * mp.mpf(i) / 60) - v(p + (r - p) * mp.mpf(i) / 60)) for i in range(1, 60))
print("max of u_E - v on a grid of E (must be <= 0):", mp.nstr(mx, 5))

# check of the behaviour at infinity: Im H_E(iy) - y -> 0
# H_E'(iy) = (y^2+k)/sqrt((y^2+p^2)(y^2+r^2)), so u_E(iY) - Y = int_0^Y (H'-1) dy + u_E(0), u_E(0)=0
d = mp.quad(lambda y: (y * y + k) / mp.sqrt((y * y + p * p) * (y * y + r * r)) - 1, [0, p, r, 1, 10, 100, mp.inf])
print("u_E(iY) - Y for Y -> infinity (must be 0):", mp.nstr(d, 8))

# period: difference of the values of Re H_E on the two components
theta = 2 * mp.quad(lambda x: (k - x * x) / mp.sqrt((p * p - x * x) * (r * r - x * x)), [-p, 0, p]) / 2
print("theta_2 - theta_1 =", mp.nstr(theta, 12), "(not an integer, b = 1)")

# independent computation of u_E by finite differences of the Dirichlet problem is replaced by a
# density method: u(z) = |Im z| + int_E h(t) log-kernel ; the even function u - |y| has the
# normal derivative jump on E; the Neumann-Dirichlet problem is solved with Chebyshev densities.
# For z = x in E: d/dy(u) = 0 from above  =>  Hilbert-type equation  1 + (1/pi) p.v. int_E u'(t)/(t-x) dt = 0 .
n = 60
def solve():
    # u on each component = sqrt((x-a)(b-x)) * sum c_k U_k ; use the finite part integral
    # (1/pi) f.p. int_{-1}^1 sqrt(1-t^2) U_k(t)/(t-x)^2 dt = -(k+1) U_k(x)
    comps = [(-0.54, -0.04), (0.04, 0.54)]
    N = n
    th = (np.arange(1, N + 1)) * np.pi / (N + 1)
    xs = np.cos(th)
    A = np.zeros((2 * N, 2 * N)); rhs = np.zeros(2 * N)
    # Gauss-Chebyshev nodes of the second kind for the off-diagonal blocks
    Mq = 400
    tq = np.arange(1, Mq + 1) * np.pi / (Mq + 1); xq = np.cos(tq); wq = np.pi / (Mq + 1) * np.sin(tq) ** 2
    U = lambda k_, th_: np.sin((k_ + 1) * th_) / np.sin(th_)
    for i, (a, b) in enumerate(comps):
        h = (b - a) / 2; m = (a + b) / 2
        X = m + h * xs
        for kk in range(N):
            A[i * N:(i + 1) * N, i * N + kk] = -(kk + 1) * U(kk, th)
        j = 1 - i
        a2, b2 = comps[j]; h2 = (b2 - a2) / 2; m2 = (a2 + b2) / 2
        Xq = m2 + h2 * xq
        for kk in range(N):
            A[i * N:(i + 1) * N, j * N + kk] = (1 / np.pi) * ((h2 * h2 * wq * U(kk, tq))[None, :] / (Xq[None, :] - X[:, None]) ** 2).sum(1)
        rhs[i * N:(i + 1) * N] = -1.0
    return np.linalg.solve(A, rhs)


c = solve()
def u2(x):
    i = 0 if x < 0 else 1
    a, b = [(-0.54, -0.04), (0.04, 0.54)][i]
    h = (b - a) / 2; m = (a + b) / 2
    t = np.arccos((x - m) / h)
    return h * sum(c[i * n + kk] * np.sin((kk + 1) * t) for kk in range(n))
for x in (0.05, 0.1, 0.3, 0.5):
    print("u_E(%.2f):" % x, mp.nstr(uE(mp.mpf(x)), 12), " second method:", "%.12f" % u2(x), "  v:", mp.nstr(v(mp.mpf(x)), 12))
