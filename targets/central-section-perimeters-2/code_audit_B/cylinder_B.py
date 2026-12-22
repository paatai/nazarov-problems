# Independent check of Section 6.3 (infinite cylinder) with mode4_B.py and, separately, through the Laplace transform.
#  (a) A_(1,0), A_(0,1) from the collocation solver; decay v^3|a|; m(a) = int_0^infty a; A_*; its sign changes.
#  (b) m(a) = hat b(0) from the ODE (6.7)  hat kappa y'' - 6 hat kappa' y' + hat kappa'' y = 0, hat kappa(l) = sqrt(pi) U(1/2,0,l),
#      integrated from l = 60 (series in 1/l) to 0. This uses no Volterra equation at all.
import numpy as np, mpmath as mp
from mode4_B import Body, Solution

one = lambda v: np.ones_like(v)
zero = lambda v: np.zeros_like(v)
cyl = Body(one, zero, zero)
V = 80.
edges = np.concatenate([[0, .5, 1, 1.5, 2, 2.5, 3], np.arange(3.5, 12, .5), np.arange(12, V + .1, 1.)])
A = Solution(cyl, edges)
m0 = A.integral(one)
for q in (20., 40., 79.9):
    print('(a) v = %5.1f   v^3 a(v) =' % q, q ** 3 * A(np.array([q]))[0])
tail = lambda i: A(np.array([79.9]))[0, i] * 79.9 / 2                       # a ~ v^-3 (up to logarithms)
print('    m(A_(1,0)), m(A_(0,1)) up to 80, with tail:', m0, [m0[i] + tail(i) for i in (0, 1)])
mA = np.array([m0[i] + tail(i) for i in (0, 1)])
co = np.array([mA[1], -mA[0]])
star = lambda v: A(v) @ co
v = np.linspace(0, 79.9, 40000)
s = star(v)
ch = v[:-1][np.sign(s[:-1]) != np.sign(s[1:])]
print('    A_*(0) = %.5f, sign changes at' % s[0], ch, ' max|A_*| for v>1: %.4f' % np.max(np.abs(s[v > 1])))
print('    int v^2 A_* up to 80: %.4f   (-8/pi^2 = %.4f)' % (A.integral(lambda x: x * x) @ co, -8 / np.pi ** 2))

# (b)
mp.mp.dps = 40
kap = lambda l, n=0: (-1) ** n * mp.sqrt(mp.pi) * mp.rf(mp.mpf(1) / 2, n) * mp.hyperu(mp.mpf(1) / 2 + n, n, l)       # n-th derivative of hat kappa
# series y = l^(-s) sum c_k l^(-k); hat kappa = sqrt(pi) l^(-1/2) sum d_k l^(-k), d_k = (-1)^k (1/2)_k (3/2)_k / k!
nt = 60
d = [(-1) ** k * mp.rf(mp.mpf(1) / 2, k) * mp.rf(mp.mpf(3) / 2, k) / mp.factorial(k) for k in range(nt)]
h = mp.mpf(1) / 2


def series(s, c1):
    c = [mp.mpf(1)]
    q = lambda n: (s + n) * (s + n + 1) - 6 * h * (s + n) + h * (h + 1)      # indicial polynomial, zeros 1/2 and 3/2
    for n in range(1, nt):
        t = mp.mpf(0)
        for k in range(1, n + 1):
            j = n - k
            t += d[k] * c[j] * ((s + j) * (s + j + 1) - 6 * (h + k) * (s + j) + (h + k) * (h + k + 1))
        if abs(q(n)) < mp.mpf(10) ** -30:
            assert abs(t) < mp.mpf(10) ** -30, 'logarithm'
            c.append(mp.mpf(c1))
        else:
            c.append(-t / q(n))
    return c


def start(s, c, l):
    y = mp.fsum(ck * l ** (-s - k) for k, ck in enumerate(c))
    yp = mp.fsum(-(s + k) * ck * l ** (-s - k - 1) for k, ck in enumerate(c))
    return y, yp


l0 = mp.mpf(60)
c0, c1 = series(mp.mpf(1) / 2, 0), series(mp.mpf(3) / 2, 0)
print('(b) no logarithm: resonance condition holds. size of last series terms at l=60: %.1e' % abs(c0[-1] * l0 ** (-nt)))


def rk(y, yp, l0, l1, n):                                                   # Gauss-Legendre collocation is not needed: high-order Taylor by mp.odefun is slow, use RK4+Richardson in log l
    f = lambda x, Y: (lambda l: (l * Y[1], l * (6 * kap(l, 1) * Y[1] - kap(l, 2) * Y[0]) / kap(l)))(mp.e ** x)
    x, hx = mp.log(l0), (mp.log(l1) - mp.log(l0)) / n
    Y = (y, yp)
    for _ in range(n):
        k1 = f(x, Y)
        k2 = f(x + hx / 2, (Y[0] + hx / 2 * k1[0], Y[1] + hx / 2 * k1[1]))
        k3 = f(x + hx / 2, (Y[0] + hx / 2 * k2[0], Y[1] + hx / 2 * k2[1]))
        k4 = f(x + hx, (Y[0] + hx * k3[0], Y[1] + hx * k3[1]))
        Y = (Y[0] + hx / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), Y[1] + hx / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))
        x += hx
    return Y


mp.mp.dps = 20
out = []
for s, c, f in ((mp.mpf(1) / 2, c0, mp.sqrt(mp.pi) / 2), (mp.mpf(3) / 2, c1, mp.sqrt(mp.pi) / 4)):
    y, yp = start(s, c, l0)
    res = []
    for l1 in (mp.mpf('1e-4'), mp.mpf('1e-5')):
        a, b = rk(f * y, f * yp, l0, l1, 400), rk(f * y, f * yp, l0, l1, 800)
        R = [(16 * b[i] - a[i]) / 15 for i in (0, 1)]
        res.append((l1, R))
    out.append(res)
for q in (0, 1):
    y, z = out[0][q][1], out[1][q][1]
    l1 = out[0][q][0]
    print('    l = %s: hat b_0, hat b_1 = %.8f %.8f ; Wronskian/kappa^6 = %.10f  (-1/(8 pi^2) = %.10f)' % (
        mp.nstr(l1, 2), y[0], z[0], (y[0] * z[1] - z[0] * y[1]) / kap(l1) ** 6, -1 / (8 * mp.pi ** 2)))
