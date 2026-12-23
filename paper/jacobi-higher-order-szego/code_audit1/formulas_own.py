# Curated by Paata Ivanisvili
# Own numerical and symbolic tests of the formulas of the paper (evidence only).  Written without using
# code/check_formulas.py: Phi is taken from the expansion of A(z) sqrt(z^2-4) at infinity.
import random
import sympy as sp
from mpmath import mp, mpf, mpc

mp.dps = 50
random.seed(20261222)
pi = mp.pi
rnd = lambda a=-1, b=1: mpf(random.uniform(a, b))


def roots_poly(roots, lead=1):
    r = [mpf(lead)]
    for x in roots:
        n = [mpf(0)] * (len(r) + 1)
        for i, c in enumerate(r):
            n[i + 1] += c
            n[i] -= c * x
        r = n
    return r


def ev(A, y):
    return sum(c * y**i for i, c in enumerate(A))


def Phi_and_c(A):
    # sqrt(z^2-4) = z sum_k binom(1/2,k) (-4)^k z^(-2k); Phi' = polynomial part, -c_A = coefficient of 1/z
    K = len(A) + 3
    s = {1 - 2 * k: mp.binomial(mpf(1) / 2, k) * mpf(-4)**k for k in range(K)}
    prod = {}
    for i, c in enumerate(A):
        for e, d in s.items():
            prod[i + e] = prod.get(i + e, mpf(0)) + c * d
    top = max(prod)
    dPhi = [prod.get(i, mpf(0)) for i in range(top + 1)]
    return [mpf(0)] + [c / (i + 1) for i, c in enumerate(dPhi)], -prod.get(-1, mpf(0))


def local_sum(x, A, sites):
    P, cA = Phi_and_c(A)
    tot = mpf(0)
    for n in sites:
        v, u = {n: mpf(1)}, {n: mpf(1)}
        for k in range(1, len(P)):
            nv, nu = {}, {}
            for i, c in v.items():
                nv[i] = nv.get(i, 0) + x(2 * i + 1) * c
                nv[i - 1] = nv.get(i - 1, 0) + (1 + x(2 * i) / 2) * c
                nv[i + 1] = nv.get(i + 1, 0) + (1 + x(2 * i + 2) / 2) * c
            for i, c in u.items():
                nu[i - 1] = nu.get(i - 1, 0) + c
                nu[i + 1] = nu.get(i + 1, 0) + c
            v, u = nv, nu
            tot += P[k] * (v.get(n, 0) - u.get(n, 0))
        tot -= cA / 2 * mp.log((1 + x(2 * n) / 2) * (1 + x(2 * n + 2) / 2))
    return tot


def energy(xs, A):                      # xs = one period of length 2N of the sequence x
    N = len(xs) // 2
    return local_sum(lambda j: xs[j % (2 * N)], A, range(N)) / N


def geronimus(v):
    P = len(v)
    a = lambda n: v[n % P]
    x = []
    for j in range(P):
        m = j // 2
        if j % 2 == 0:
            x.append(2 * mp.sqrt((1 - a(2*m-3)) * (1 - a(2*m-2)**2) * (1 + a(2*m-1))) - 2)
        else:
            x.append((1 - a(2*m-1)) * a(2*m) - (1 + a(2*m-1)) * a(2*m-2))
    return x


kap = lambda z: (z + 1) / (z - 1)
n10 = lambda y, k=8: mp.nstr(y, k)

# (1) identity (2.11), symbolically
z, F, Fs, e, v2, v3, v1 = sp.symbols('z Phi Phis e v2 v3 v1')     # e = v_{2m-1}, v2 = v_{2m}, v3 = v_{2m+1}, v1 = v_{2m-2}
step = lambda f, g, v: (z * f - v * g, g - v * z * f)
f1, g1 = step(F, Fs, v2)
f2, g2 = step(f1, g1, v3)
back = lambda f, g, v: ((f + v * g) / (z * (1 - v**2)), (g + v * f) / (1 - v**2))
b1, h1 = back(F, Fs, e)
b2, h2 = back(b1, h1, v1)
sig = F + Fs
lhs = (z + 1/z) * sig
rhs = (1 - e) / (1 - v3) * (f2 + g2) / z + ((1 - e) * v2 - (1 + e) * v1) * sig + (1 - e**2) * (1 - v1**2) * z * (b2 + h2)
print("(1) (2.11) holds identically:", sp.simplify(lhs - rhs) == 0)

# (2) Lemma 2.6 directly from the energies: odd part of E_A(J_{lam y}) = 2 lam^3 <T_3(y)>
for N, ls in ((6, (1, 2, 3)), (7, (1, 2, 4)), (5, (2, 4, 1))):
    A = [rnd() for _ in range(5)]                      # no positivity is needed for this identity
    a = lambda w: ev(A, w + 1 / w)
    xi = {}
    for l in ls:
        xi[l] = mpc(rnd(), rnd())
        xi[-l] = mp.conj(xi[l])
    w = lambda l: mp.expjpi(mpf(l) / N)
    y = [sum(xi[l] * w(l * j) for l in xi).real for j in range(2 * N)]
    lam = mpf(10)**(-12)
    odd = (energy([lam * c for c in y], A) - energy([-lam * c for c in y], A)) / (4 * lam**3)
    pred = mpc(0)
    for l1 in xi:
        for l2 in xi:
            for l3 in xi:
                r = (l1 + l2 + l3) % (2 * N)
                if r in (0, N):
                    sg = 1 if r == 0 else -1
                    zz = [w(l) for l in (l1, l2, l3)]
                    k = [kap(sg * q) for q in zz]
                    s = (a(zz[0]) * k[1] * k[2] + a(zz[1]) * k[0] * k[2] + a(zz[2]) * k[0] * k[1]) / 4
                    pred += s * xi[l1] * xi[l2] * xi[l3] / 6
    print("(2) N=%d, l=%s: <T_3(y)> from energies %s, from (2.14), (2.17): %s" % (N, ls, n10(odd), n10(pred.real)))

# (3) Lemma 2.7 with zeros of a at 1 and at exp(+-i theta): only the frequencies +-1 and products can contribute
N = 8
A = roots_poly([2, 2] + [2 * mp.cos(pi * 3 / N)] * 2, 1)
a = lambda w: ev(A, w + 1 / w)
w = lambda l: mp.expjpi(mpf(l) / N)
xi = {0: rnd(), 3: mpc(rnd(), rnd())}
xi[-3] = mp.conj(xi[3])
c6 = mpc(rnd(), rnd())
lam, mu = mpf(10)**(-12), mpf(10)**(-6)
y = [(xi[0] + 2 * (xi[3] * w(3 * j)).real) for j in range(2 * N)]
V = [2 * (c6 * w(6 * j)).real + mpf('0.7') + mpf('0.3') * (-1)**j for j in range(2 * N)]
T3 = lambda x: (energy([lam * c for c in x], A) - energy([-lam * c for c in x], A)) / (4 * lam**3)
lin = (T3([p + mu * q for p, q in zip(y, V)]) - T3([p - mu * q for p, q in zip(y, V)])) / (2 * mu)
K = lambda j: sum((kap(w(l)) * kap(w(m)) + (-1)**j * kap(-w(l)) * kap(-w(m))) / 8 * xi[l] * xi[m] * w((l + m) * j) for l in (3, -3) for m in (3, -3)).real
amp = lambda f, l: sum(f(j) * w(-l * j) for j in range(2 * N)) / (2 * N)
pred = sum(a(w(l)) * mp.conj(amp(K, l)) * amp(lambda j: V[j], l) for l in range(2 * N)).real
print("(3) Lemma 2.7: <T_3(y)> = %s (must be 0); linear part in V %s, <K(y) a(S)V> = %s" % (n10(T3(y), 3), n10(lin), n10(pred)))

# (4) Lemma 2.4 and evenness, random v
v = [rnd(-.5, .5) for _ in range(10)]
xs = geronimus(v)
def disc(y):
    M = mp.eye(2)
    for n in range(5):
        p0, p1, q = 1 + xs[(2*n) % 10] / 2, 1 + xs[(2*n+2) % 10] / 2, xs[2*n+1]
        M = mp.matrix([[(y - q) / p1, -p0 / p1], [1, 0]]) * M
    return M[0, 0] + M[1, 1]
def ab(v, th):
    zz = mp.expj(th)
    M = mp.eye(2)
    for c in v:
        M = mp.matrix([[zz, -c], [-c * zz, 1]]) * M / mp.sqrt(1 - c * c)
    M = M * zz**(-(len(v) // 2))
    return M[0, 0], M[0, 1]
th = mpf('0.83')
print("(4) discriminant - trace: %s;  energy(v)-energy(-v): %s" % (n10(disc(2 * mp.cos(th)) - 2 * ab(v, th)[0].real, 3), n10(energy(geronimus(v), A) - energy(geronimus([-c for c in v]), A), 3)))

# (5) Lemma 8.1 with a non-critical part of v: error against |v^nc||v|^2+|v|^5
N, P = 9, 18
crit = [0, 9, 2, -2, 5, -5]
wd = lambda h: mp.expjpi(-mpf(h) / N)
base = {0: rnd(), 9: rnd()}
for h in (2, 5):
    base[h] = mpc(rnd(), rnd()); base[-h] = mp.conj(base[h])
nonc = {}
for h in (1, 3, 4, 6, 7, 8):
    nonc[h] = mpc(rnd(), rnd()); nonc[-h] = mp.conj(nonc[h])
cc = lambda i, j, k: wd(i) * wd(j) / ((1 - wd(i) * wd(j)) * (1 - wd(j) * wd(k)))
for t in (mpf(1) / 40, mpf(1) / 80, mpf(1) / 160):
    hat = {h: t * base[h] for h in base}
    hat.update({h: t**3 * nonc[h] for h in nonc})
    v = [sum(hat[h] * wd(h * n) for h in hat).real for n in range(P)]
    Pi = 1 / mp.sqrt(mp.fprod(1 - c * c for c in v))
    worst = mpf(0)
    for h in nonc:
        ths = mp.findroot(lambda q: ab(v, q)[0].imag, pi * h / N)
        qh = abs(ab(v, ths)[1])
        Nh = sum(cc(i, j, k) * hat[i] * hat[j] * hat[k] for i in crit for j in crit for k in crit if (i + j + k - h) % P == 0)
        worst = max(worst, abs(qh / Pi - P * abs(hat[h] - Nh)))
    print("(5) t=1/%d: max_h |q_h/Pi - P|v_h-N_h||/t^5 = %s" % (int(1 / t), n10(worst / t**5, 5)))

# (6) Theorem 6: energies of the periodic models
def model(coef, N, l, A):
    v = [sum(coef[h] * wd2(h * n, N) for h in coef).real for n in range(2 * N)]
    return energy(geronimus(v), A)
wd2 = lambda m, N: mp.expjpi(-mpf(m) / N)
A6 = roots_poly([mp.sqrt(2)] * 6)
for t in (mpf(1) / 50, mpf(1) / 100):
    th0 = pi / 4
    c3 = -t**3 / (4 * mp.sin(th0)**2)
    e1 = model({1: t, -1: t}, 4, 1, A6)
    e2 = model({1: t, -1: t, 3: c3, -3: c3}, 4, 1, A6)
    print("(6a) A=(x-sqrt2)^6, t=1/%d: E/t^6 for alpha %s, E/t^8 for alpha' %s" % (int(1 / t), n10(e1 / t**6, 5), n10(e2 / t**8, 5)))
Ab = roots_poly([2, 2, 1, 1, 1, 1])
for t in (mpf(1) / 50, mpf(1) / 100):
    s = t**mpf('1.25')
    c2 = -t * s * s / (2 * mp.sin(pi / 6)**2)
    e1 = model({0: t, 1: s, -1: s}, 3, 1, Ab)
    e2 = model({0: t, 1: s, -1: s, 2: c2, -2: c2}, 3, 1, Ab)
    print("(6b) A=(2-x)^2(x-1)^4, t=1/%d, s=t^1.25: E/(t^2 s^4) for alpha %s, E/(t^8+s^6) for alpha' %s" % (int(1 / t), n10(e1 / (t**2 * s**4), 5), n10(e2 / (t**8 + s**6), 5)))

# (7) Theorem 3, the factor 1/2: q_n = (-1)^n r, p_n = 1-(c/4) r^2, energy for A = x^4
for c in (mpf(0), mpf('0.5'), mpf(1)):
    out = []
    for r in (mpf(1) / 50, mpf(1) / 100):
        p2 = -c / 2 * r * r
        out.append(n10(energy([p2, r, p2, -r], roots_poly([0] * 4)) / r**4, 5))
    print("(7) c=%s: E/r^4 at r=1/50, 1/100: %s" % (n10(c, 2), out))

# (8) Lemma 6.4 with A = x^4, finitely supported x
xs8 = {j: rnd(-.4, .4) for j in range(0, 17)}
g = lambda j: xs8.get(j, mpf(0))
pp, qq = (lambda n: 1 + g(2 * n) / 2), (lambda n: g(2 * n + 1))
R = range(-6, 16)
l = lambda n: pp(n + 1) * pp(n + 2) - 1
k = lambda n: 2 - pp(n)**2 - pp(n + 1)**2 - qq(n)**2
m = lambda n: (-1)**n * pp(n + 1) * (qq(n) + qq(n + 1))
gg = lambda t: 2 * (t - t**2 / 2 + t**3 / 3 - mp.log(1 + t))
QQ = sum((k(n) - l(n) - l(n-2))**2 + (l(n) - l(n-2))**2 + (m(n+1) - m(n))**2 - k(n)**3 / 3 - k(n) * (l(n)**2 + l(n-2)**2 + m(n)**2 + m(n-1)**2)
         - mpf(4) / 3 * l(n)**3 - 2 * l(n) * m(n) * m(n+1) + 2 * gg(l(n)) for n in R)
print("(8) H_A - Q/2 = %s" % n10(local_sum(g, roots_poly([0] * 4), range(-10, 20)) - QQ / 2, 3))
