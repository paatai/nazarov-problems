"""Evidence only: the odd-ratio mechanism (constructor_B.md section 3) at an actual cap crossing, L = 13, n = 1014.
g = Y + eps E + t h with m = n/2 = 507, m' = n/26 = 39, eps = n^-6, t = 2^-n n^-10 (L2-normalised Ferrers functions,
upward recursion in l as in code_hostile_lemmaT/spot2d.py).  At the first zero theta_i of p_h in I_n (eta = 0.005) and
the meridian phi'_0 = pi/(2m'):
  (1) Y(c) = 0 = h on the meridian, eps E(c) = +eps sin^n > 0;
  (2) shifted crossing: zero theta~ of a_* = p_h + 13 p/t (predicted |delta| <= 26 p/(t beta'));
  (3) Newton for the critical point of g near c~: value / eps E(c~) (predicted ~1) and Hessian sign (saddle);
  (4) g along the diagonal through c~ (predicted > 0) and through the unshifted c (predicted to dip below 0 at
      distance ~|delta| from c, with depth ~ (13 n p)^2/(4 sigma) >> eps E).
Run: timeout 900 nice -n 10 python3 spot_L13.py > spot_L13.txt
"""
import time
import mpmath as mp

N = 1014
m, mh = N // 2, N // 26
DPS = 1300
_coef = {}


def coefs(n, mu):
    key = (n, mu, mp.mp.prec)
    if key not in _coef:
        a = [None] * (n + 1)
        b = [None] * (n + 1)
        for l in range(mu + 1, n + 1):
            a[l] = mp.sqrt(mp.mpf(4 * l * l - 1) / (l * l - mu * mu))
            b[l] = mp.sqrt(mp.mpf((l - 1) ** 2 - mu * mu) / (4 * (l - 1) ** 2 - 1)) if l > mu + 1 else mp.mpf(0)
        c0 = mp.sqrt(mp.mpf(2 * mu + 1) / 2 * mp.factorial(2 * mu)) / (mp.mpf(2) ** mu * mp.factorial(mu))
        cn = mp.sqrt(mp.mpf(2 * n + 1) / (2 * n - 1)) * mp.sqrt(mp.mpf(n * n - mu * mu))
        _coef[key] = (a, b, c0, cn)
    return _coef[key]


def pbar(n, mu, th):
    a, b, c0, cn = coefs(n, mu)
    s, x = mp.sin(th), mp.cos(th)
    pm2, pm1 = mp.mpf(0), c0 * s ** mu
    for l in range(mu + 1, n + 1):
        pm2, pm1 = pm1, a[l] * (x * pm1 - b[l] * pm2)
    p = pm1
    dp = (n * x * p - cn * pm2) / s
    d2p = -x / s * dp + (mp.mpf(mu) ** 2 / s ** 2 - n * (n + 1)) * p
    return p, dp, d2p


def gall(th, ph, eps, t):
    (p, dp, d2p), (q, dq, d2q) = pbar(N, m, th), pbar(N, mh, th)
    s, c = mp.sin(th), mp.cos(th)
    S = s ** N
    dS = N * s ** (N - 1) * c
    d2S = N * (N - 1) * s ** (N - 2) * c * c - N * S
    cm, sm = mp.cos(m * ph), mp.sin(m * ph)
    cn, sn = mp.cos(N * ph), mp.sin(N * ph)
    ch, sh = mp.cos(mh * ph), mp.sin(mh * ph)
    G = p * cm - eps * S * cn + t * q * ch
    Gt = dp * cm - eps * dS * cn + t * dq * ch
    Gp = -m * p * sm + eps * N * S * sn - t * mh * q * sh
    Gtt = d2p * cm - eps * d2S * cn + t * d2q * ch
    Gtp = -m * dp * sm + eps * N * dS * sn - t * mh * dq * sh
    Gpp = -m * m * p * cm + eps * N * N * S * cn - t * mh * mh * q * ch
    return G, Gt, Gp, Gtt, Gtp, Gpp, p, q, dq


t0 = time.time()
mp.mp.dps = 40
MU = mp.mpf(1) / 26
eta = mp.mpf('0.005')
tha = mp.asin(MU) + eta
th = tha
prev = pbar(N, mh, th)[0]
while True:
    th2 = th + mp.mpf('0.00005')
    cur = pbar(N, mh, th2)[0]
    if mp.sign(cur) != mp.sign(prev):
        break
    th, prev = th2, cur
print("n = %d, m = %d, m' = %d, eta = %s, theta_a = %s; first zero of p_h above theta_a bracketed in [%s, %s]" % (
    N, m, mh, eta, mp.nstr(tha, 10), mp.nstr(th, 10), mp.nstr(th2, 10)))
mp.mp.dps = DPS
_coef.clear()
eps = mp.mpf(N) ** -6
t = mp.mpf(2) ** (-N) * mp.mpf(N) ** -10
vt = (th + th2) / 2
for _ in range(80):
    q, dq, _ = pbar(N, mh, vt)
    d = q / dq
    vt -= d
    if abs(d) < mp.mpf(10) ** (-DPS + 30):
        break
ph0 = mp.pi / (2 * mh)
G, Gt, Gp, Gtt, Gtp, Gpp, p, q, dq = gall(vt, ph0, eps, t)
EE = eps * mp.sin(vt) ** N
print("(1) crossing c = (theta_i, phi'_0): theta_i = %s, p_h'(theta_i) = %s" % (mp.nstr(vt, 15), mp.nstr(dq, 8)))
print("    p(theta_i) = %s, t = %s, p/t = %s, eps E(c) = eps sin^n = %s" % (mp.nstr(p, 5), mp.nstr(t, 5), mp.nstr(p / t, 5),
                                                                        mp.nstr(EE, 5)))
print("    cos(m phi'_0) = %s, cos(m' phi'_0) = %s, cos(n phi'_0) = %s" % (mp.nstr(mp.cos(m * ph0), 3),
                                                                        mp.nstr(mp.cos(mh * ph0), 3), mp.nstr(mp.cos(N * ph0), 5)))
print("    g(c)/(eps E(c)) = %s   (should be 1: Y = h = 0 on the meridian)" % mp.nstr(G / EE, 12))
# (2) shifted crossing: zero of a_* = p_h + 13 p / t
ts = vt
for _ in range(80):
    p_, dp_, _ = pbar(N, m, ts)
    q_, dq_, _ = pbar(N, mh, ts)
    a_ = q_ + 13 * p_ / t
    da_ = dq_ + 13 * dp_ / t
    d = a_ / da_
    ts -= d
    if abs(d) < mp.mpf(10) ** (-DPS + 30):
        break
delta = ts - vt
print("(2) shifted crossing theta~ = theta_i + delta, delta = %s;  -13 p/(t p_h') = %s" % (
    mp.nstr(delta, 8), mp.nstr(-13 * p / (t * dq), 8)))
# chart sign s_c: d_{z1} d_{z2} F~ > 0, z2 = s_c (phi - phi')/26
G, Gt, Gp, Gtt, Gtp, Gpp, p, q, dq = gall(ts, ph0, eps, t)
sc = int(mp.sign(Gtp))
print("    at c~: dG/dphi / (eps n sin^n) = %s (only eps E contributes), d2G/dtheta dphi sign = %d" % (
    mp.nstr(Gp / (eps * N * mp.sin(ts) ** N), 5), sc))
EEt = eps * mp.sin(ts) ** N
# (3) Newton for the critical point near c~
x, y = ts, ph0
for it in range(60):
    G, Gt, Gp, Gtt, Gtp, Gpp, _, _, _ = gall(x, y, eps, t)
    det = Gtt * Gpp - Gtp * Gtp
    dx = -(Gpp * Gt - Gtp * Gp) / det
    dy = -(-Gtp * Gt + Gtt * Gp) / det
    x += dx
    y += dy
    if abs(dx) + abs(dy) < mp.mpf(10) ** (-DPS + 40):
        break
G, Gt, Gp, Gtt, Gtp, Gpp, _, _, _ = gall(x, y, eps, t)
print("(3) critical point: theta - theta~ = %s, phi - phi' = %s; g(crit)/(eps E(c~)) = %s; Hessian det < 0: %s" % (
    mp.nstr(x - ts, 5), mp.nstr(y - ph0, 5), mp.nstr(G / EEt, 15), (Gtt * Gpp - Gtp * Gtp) < 0))
# (4) diagonals
q_ = 1 - MU ** 2 / mp.sin(tha) ** 2
bp = N * mp.sqrt(q_) / mp.sqrt(mp.pi)
rc = bp / (40 * mp.sqrt(2) * N * N * mp.sqrt(N + mp.mpf(1) / 2))
print("(4) r_c = %s" % mp.nstr(rc, 6))


def diag(center, xi):
    return gall(center + xi, ph0 + 26 * sc * xi, eps, t)[0]


samples = [mp.mpf(k) / 16 * rc * mp.mpf(5) / 8 for k in range(-16, 17) if k != 0]
samples += [delta * mp.mpf(k) / 4 for k in range(-12, 13) if k != 0]
vals = [diag(ts, xi) for xi in samples]
print("    shifted diagonal: %d samples (|xi| up to 5r/8, and at the scale of delta); min g/(eps E(c~)) = %s; all > 0: %s" % (
    len(samples), mp.nstr(min(v / EEt for v in vals), 8), all(v > 0 for v in vals)))
vals0 = [(xi, diag(vt, xi)) for xi in [delta * mp.mpf(k) / 4 for k in range(-12, 13) if k != 0]]
neg = [(xi, v) for xi, v in vals0 if v < 0]
print("    unshifted diagonal (through c): samples at the scale of delta; negative values found: %d" % len(neg))
if neg:
    xi, v = min(neg, key=lambda a: a[1])
    print("      most negative: xi/delta = %s, g = %s = %s * eps E(c)" % (mp.nstr(xi / delta, 4), mp.nstr(v, 5), mp.nstr(v / EE, 5)))
print("time %.0f s" % (time.time() - t0))
