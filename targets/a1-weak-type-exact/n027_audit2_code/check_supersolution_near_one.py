# Curated by Paata Ivanisvili
# Hostile audit 2 of N027 (b).  Own test of the function (8.1) of constructor_A.md (upper bound in Theorem 2(b)).
# The three hypotheses of Lemma 3 are tested directly in their ORIGINAL form (no reductions of 8.5 are used):
#  (A) concavity of y_p on admissible segments (random three-point tests, monotonicity in p),
#  (B) the values on the diagonal and at u=1,
#  (C) ybar_0(z) >= (1/N) ybar_0(z+) + (1-1/N) ybar_{p+}(z-) for random admissible jumps with probability 1/N, all scales.
# Everything in multiprecision (gmpy2/MPFR), because kappa = 2^(-M) with M about 4000 is needed.
# usage: python3 check_supersolution_near_one.py d M ntests seed [Kfactor]
import sys, random
import gmpy2
from gmpy2 import mpfr, log, exp, sqrt

d = int(sys.argv[1]); M = int(sys.argv[2]); ntests = int(sys.argv[3]); seed = int(sys.argv[4])
Kfac = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
random.seed(seed)
prec = 2 * M + 4 * int(gmpy2.log2(M)) + 400
gmpy2.get_context().precision = prec
one = mpfr(1)
N = 2 ** d
LOG2 = log(mpfr(2))
Kd = (N - 1) / (d * LOG2)
eps = mpfr(1) / 10
kappa = gmpy2.exp2(mpfr(-M))
ell = log(1 / kappa)
delta = Kd * kappa * ell
A = {1: mpfr(0), 2: mpfr(0), 3: mpfr(1) / 2}[d]   # admissible values for Lemma 5: see check_lemma5.py (kappa small must be read with A: 2m >= 1+A)
K = (1 + eps) * Kd * mpfr(Kfac)
e0 = eps / (2 + 2 * eps)
def sigma(u):
    if u <= 0: return one
    if u >= 1: return one * 0
    if u <= 2 * e0: return 1 - u * u / (4 * e0 * (1 - e0))
    return (1 - u) / (1 - e0)
Csig = 4 / (1 - e0) + 6 / (2 * e0 * (1 - e0))
theta = eps / (2 * Csig)
r = theta * delta
lam = (1 + eps) ** 6 / (1 - eps); mu = (1 + eps) ** 3 / (1 - eps); c = lam / 12; u0 = eps ** 2 / 8
T = 1 + (c + 3 * eps) * delta ** 2
C2 = mpfr(20) * (1 + A) ** 2   # generous version of the constant in 8.4
C1 = 3 * C2 * Kd

def psi(u): return (2 / eps) * min(u, u0)
def Gstar(u, nu):
    s = sqrt(2 * nu)
    if s >= 1: return one * 0
    if s <= u: return (u - u ** 4) / 12 - u * (1 - u) * nu + (1 - u) * nu * nu
    return (u / 12) * (1 - s) ** 3 * (1 + 3 * s)
def G(u, nu):
    q = psi(u) - nu
    return lam * Gstar(u, nu / mu) + ((eps / 2) * (1 - u) * q * q if q > 0 else 0)
def h2(u):
    # h2''=eps+(4/eps) 1_{u<u0}
    v = eps * u * u / 2
    if u <= u0: return v + (4 / eps) * u * u / 2
    return v + (4 / eps) * (u0 * u0 / 2 + u0 * (u - u0))
def h3(u): return h2(u) - (eps / 2) * (1 - u) * psi(u) ** 2
def R(u, v):
    if u <= 0 and v <= 0: return one * 0
    if v <= 0: return G(u, -v / delta) - c * u - h2(u)
    if u <= 0: return R(v, u)
    m = max(u, v)
    return -c * m ** 4 - h3(u) - h3(v)
def phi(x): return x * log(x) - x + 1 + A * (x - 1 - log(x))
def dphi(x): return log(x) + A * (1 - 1 / x)
def phistar(w): return w - 1 - log(w) + A * (log(w) - 1 + 1 / w)
def omega_of_p(p):
    if p <= 0: return one
    target = p / ((1 - C1 * kappa) * K * r * r)
    # solve phistar(w)=target by Newton in log variable
    if target < mpfr(10) ** (-prec // 8): lo = one
    w = 1 + sqrt(2 * target / (1 + A)) if target < 1 else target + 1 + log(target + 2)
    for _ in range(200):
        f = phistar(w) - target; fp = (w - 1) * (1 / w + A / w ** 2)
        if fp == 0: break
        wn = w - f / fp
        if wn <= 1: wn = (1 + w) / 2
        if abs(wn - w) < w * gmpy2.exp2(mpfr(-prec + 60)): w = wn; break
        w = wn
    return w
def Phi(w, pi):
    x = pi / (r * r)
    if x >= w: return r * r * phi(x)
    return r * r * (phi(w) + dphi(w) * (x - w))
def B(u, v):
    if u >= 0 and v >= 0: return T * u * v
    if v <= u: return T * (u - v) * v / (1 - v)
    return T * (v - u) * u / (1 - u)
def y(u, v, w):
    up = max(u, 0 * one); vp = max(v, 0 * one)
    pi = (up + r) * (vp + r)
    return B(u, v) + delta ** 2 * R(u, v) + kappa * K * sigma(u) * sigma(v) * (2 * ell * up * vp - Phi(w, pi))
def ybar(u, v, w):
    lin = 1 - T * abs(u - v)
    if u >= 1 or v >= 1: return lin
    return min(y(u, v, w), lin)

def rnd_scale(lo_exp, hi=1.0):
    # log-uniform size between 2^{-lo_exp} and hi
    return gmpy2.exp2(mpfr(-random.uniform(0, lo_exp))) * mpfr(hi)
def rnd_coord():
    k = random.random()
    if k < 0.30: return mpfr(random.uniform(0, 1))
    if k < 0.60: return rnd_scale(1.3 * M)
    if k < 0.75: return delta * mpfr(random.uniform(0, 3)) * random.choice([1, -1])
    if k < 0.85: return -rnd_scale(1.3 * M)
    if k < 0.92: return mpfr(random.uniform(-3, 0))
    if k < 0.96: return r * mpfr(random.uniform(0, 5))
    return 1 - rnd_scale(1.3 * M)

tol = -kappa * gmpy2.exp2(mpfr(-M)) * mpfr(2) ** (-150)   # far below delta^2
worst = {}
def rec(name, val, scale, info):
    if name not in worst: worst[name] = [0, None, None, None]
    W = worst[name]; W[0] += 1
    rel = val / scale if scale > 0 else val
    if W[1] is None or rel < W[1]: W[1] = rel; W[3] = info
    if val < tol:
        W[2] = (W[2] or 0) + 1
        if W[2] <= 3: print("VIOLATION", name, gmpy2.mpfr(val, 60), info)
def f8(x): return "%.4e" % float(x) if abs(x) > 1e-300 or x == 0 else ("%s2^%d" % ("-" if x < 0 else "", int(gmpy2.floor(gmpy2.log2(abs(x))))))

nA = nB = nC = 0
for it in range(ntests):
    # (B)
    p = mpfr(random.random()) if random.random() < 0.4 else rnd_scale(2.2 * M)
    if random.random() < 0.1: p = one * 0
    w = omega_of_p(p)
    t = rnd_coord()
    if t < 1: rec("B diag", y(t, t, w) - kappa * p, max(kappa * p, abs(t) ** 2, delta ** 2 * kappa), (f8(t), f8(p)))
    v = rnd_coord()
    if v < 1: rec("B u=1", y(one, v, w) - (1 - T * (1 - v)), delta ** 2, (f8(v), f8(p)))
    # (A): random three point tests on admissible segments inside {u,v<=1}
    u1, v1 = rnd_coord(), rnd_coord()
    kind = random.random()
    if kind < 0.35: du, dv = rnd_scale(1.3 * M), 0 * one
    elif kind < 0.7: du, dv = 0 * one, rnd_scale(1.3 * M)
    else: du, dv = rnd_scale(1.3 * M), -rnd_scale(1.3 * M)
    if random.random() < 0.5: du, dv = -du, -dv
    la = mpfr(random.uniform(0.02, 0.98))
    P1 = (u1 - la * du, v1 - la * dv); P2 = (u1 + (1 - la) * du, v1 + (1 - la) * dv)
    if max(P1[0], P1[1], P2[0], P2[1], u1, v1) <= 1:
        val = y(u1, v1, w) - (1 - la) * y(P1[0], P1[1], w) - la * y(P2[0], P2[1], w)
        rec("A concavity", val, max(abs(du), abs(dv)) ** 2 + delta ** 2 * max(abs(du), abs(dv)), (f8(u1), f8(v1), f8(du), f8(dv), f8(p)))
    # (C)
    # choose z+ and z- : u+>=u-, v+<=v-
    a, b = rnd_coord(), rnd_coord()
    mode = random.random()
    if mode < 0.25:   # the critical jumps: z+=(u,small), z-=(u,...)
        up = um = a; vm = abs(b); vp = vm * rnd_scale(1.0 * M) if random.random() < 0.7 else 0 * one + r * mpfr(random.random())
    elif mode < 0.5:  # jump that moves u up: z- close to 0 in u
        um = rnd_scale(1.3 * M) if random.random() < 0.5 else r * mpfr(random.uniform(-1, 5)); up = um + rnd_scale(1.3 * M)
        vm = abs(b); vp = vm
        if random.random() < 0.4: vp = vm * (1 - rnd_scale(0.2 * M))
    else:
        up, um = max(a, b), min(a, b)
        a2, b2 = rnd_coord(), rnd_coord(); vp, vm = min(a2, b2), max(a2, b2)
    if random.random() < 0.05: up = up + mpfr(random.uniform(0, 1))
    if (up - um) * (vp - vm) > 0: continue   # only admissible directions
    if random.random() < 0.5: zp, zm = (up, vp), (um, vm)
    else: zp, zm = (vp, up), (vm, um)
    pp = ybar(zp[0], zp[1], one)
    if pp > 0:
        u = zp[0] / N + (1 - one / N) * zm[0]; v = zp[1] / N + (1 - one / N) * zm[1]
        wp = omega_of_p(pp)
        left = ybar(u, v, one); right = pp / N + (1 - one / N) * ybar(zm[0], zm[1], wp)
        sc = max(abs(left), kappa * pp)
        name = "C (Gamma>0)" if ybar(zm[0], zm[1], wp) > ybar(zm[0], zm[1], one) else "C (Gamma=0)"
        rec(name, left - right, sc, (f8(zp[0]), f8(zp[1]), f8(zm[0]), f8(zm[1])))
print("d", d, "kappa=2^-%d" % M, "precision", prec, "bits, Kfactor", Kfac, "theta*Kd*ell =", float(theta * Kd * ell), "m =", float(2 * log(theta * Kd * ell / (1 + r)) - A))
for k in sorted(worst): print("%-14s tests %7d  violations %s  min of value/scale %s at %s" % (k, worst[k][0], worst[k][2] or 0, f8(worst[k][1]), worst[k][3]))
