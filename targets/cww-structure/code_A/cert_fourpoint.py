# Curated by Paata Ivanisvili
"""Certified (ball arithmetic) verification of the two auxiliary inequalities (B') and (FI) used in the
four-point lemma for M(a,b) = (a+b)/sqrt(4+(b-a)^2) on [1, sqrt 3].

Coordinates: a point y is written y = sqrt3 - T*theta, 0 <= T <= sqrt3-1, 0 <= theta <= 1; all quantities are divided
by the powers of T (and of the total extent H) that they contain, so that the closed parameter boxes, including
T = 0 and H = 0, are covered.
"""
import sys, time
from flint import arb, ctx
ctx.prec = 64
S3 = arb(3).sqrt()
TMAX = S3 - 1

def ball(lo, hi):
    lo = arb(lo); hi = arb(hi)
    return arb((lo + hi) / 2 * 1).union(lo).union(hi)

def low(x):
    return x.lower()

def upp(x):
    return x.upper()

def fin(v):
    """an undefined ball (nan) stops the program, so it cannot be skipped in a minimum or maximum"""
    if not v.is_finite():
        raise ArithmeticError("non-finite ball")
    return v

# ---------------------------------------------------------------------------------------------------------------
# (B'):  S(T) = inf_{0<=k<=1/2} s(T,k)  versus  K(T) = sup_{0<=k<=1/2} khat(T,k)   (k = h/T, left point theta = 1)
def s_fun(T, k):
    """(-P_bb - P_b^2)/(T^2 k) at a = sqrt3 - T, h = T k"""
    a = S3 - T; h = T * k
    d = 1 + h * h; U = 1 + a * h + 2 * h * h
    D = 2 * d * d * U
    Dp = D * (4 * h / d + (a + 4 * h) / U)
    n1 = a * (S3 + a) - 3 * (a * a - 1) * k + 2 * T * T * k * k * k          # n = T^3 k^2 n1
    n2 = 2 * a * (S3 + a) - 9 * (a * a - 1) * k + 10 * T * T * k * k * k     # n' = T^2 k n2
    return (n2 / D - T * k * n1 * Dp / (D * D)) / 2 - T * T * T * T * k * k * k * n1 * n1 / (D * D)

def khat(T, k):
    """k(a,b)/T, k = mu(3-mu^2+3h^2)/(2 d^2 V) at a = sqrt3 - T, b = a + 2 T k"""
    h = T * k; tb = 1 - k; mu = S3 - T * tb; d = 1 + h * h; V = d - mu * h
    return mu * (tb * (S3 + mu) + 3 * T * k * k) / (2 * d * d * V)

def certify_B(nT=100, nk=150):
    worst = None
    for i in range(nT):
        T = ball(TMAX * i / nT, TMAX * (i + 1) / nT)
        smin = None; kmax = None
        for j in range(nk):
            k = ball(arb(j) / (2 * nk), arb(j + 1) / (2 * nk))
            s = low(fin(s_fun(T, k))); q = upp(fin(khat(T, k)))
            smin = s if smin is None or s < smin else smin
            kmax = q if kmax is None or q > kmax else kmax
        # needed: s_min >= exp(0.026) * k_max / 6   (R(y3,N') <= 0.0056, -P(p,y4) <= -P(1,sqrt 3) < 0.0204)
        m = smin / (arb("0.026").exp() * kmax / 6)
        if not (m > 1):
            return False, i, m
        worst = low(m) if worst is None or low(m) < worst else worst
    return True, worst, None

# ---------------------------------------------------------------------------------------------------------------
# (FI): for y1 <= y2 <= y3 <= q in [1, sqrt3]:
#   R(y1,q) - R(y2,q) >= R(M(y1,y3), M(y2,q)) - P(M(y1,q), M(y2,y3)).
# y1: theta 1, q: 1-H, y2: 1-H r2, y3: 1-H r3, 0 <= r2 <= r3 <= 1.  Both sides are integrals over p in [y1,y2].
class Pt:
    __slots__ = ("th", "x")
    def __init__(self, T, th):
        self.th = th; self.x = S3 - T * th

def pairdata(T, H, ra, rb):
    """pair a: theta 1-H ra, b: theta 1-H rb (rb >= ra). Returns kk = h/(T H), mu, d, thetabar"""
    kk = (rb - ra) / 2
    tb = 1 - H * (ra + rb) / 2
    mu = S3 - T * tb
    h = T * H * kk
    d = 1 + h * h
    return kk, mu, d, tb, h

def midpos(T, H, ra, rb):
    """M(a,b) = sqrt3 - T (1 - H r): returns r (r-coordinate of the mean)"""
    kk, mu, d, tb, h = pairdata(T, H, ra, rb)
    rd = d.sqrt()
    # theta_M = thetabar + T mu H^2 kk^2/(rd(1+rd));  r = (1-theta_M)/H
    return (ra + rb) / 2 - T * mu * H * kk * kk / (rd * (1 + rd))

def fi_box(T, H, r2, r3, n):
    """lower bound of the average over p of [kappa(p,q) - rho(p)]/(T^3 H^2)"""
    r13 = midpos(T, H, arb(0), r3)
    r1q = midpos(T, H, arb(0), arb(1))
    tot = arb(0)
    for j in range(n):
        rp = r2 * ball(arb(j) / n, arb(j + 1) / n)
        # kappa(p,q) = -R_a(p,q)
        kk, mu, d, tb, h = pairdata(T, H, rp, arb(1))
        V = d - mu * h; U = d + mu * h
        kap = kk * kk * mu * (tb * (S3 + mu) + 3 * T * H * H * kk * kk) / (2 * d * d * V)
        alq = U / (2 * d * d.sqrt())
        rpq = midpos(T, H, rp, arb(1))
        # R_b(M13, M(p,q))
        k2 = (rpq - r13) / 2; h2 = T * H * k2; th13 = 1 - H * r13; a = S3 - T * th13
        d2 = 1 + h2 * h2; V2 = 1 - a * h2; kt = H * k2
        Rb = k2 * k2 * (a * (S3 + a) * th13 - 5 * (a * a - 1) * kt - 4 * a * T * kt * kt
                        - (2 * a * a - 4) * T * T * kt * kt * kt - 4 * a * T * T * T * kt * kt * kt * kt) / (2 * d2 * d2 * V2)
        # -P_b(M(y1,q), M(p,y3)), any order of the arguments
        kk3, mu3, d3, tb3, h3 = pairdata(T, H, rp, r3)
        U3 = d3 + mu3 * h3
        al3 = U3 / (2 * d3 * d3.sqrt())
        rp3 = midpos(T, H, rp, r3)
        k4 = (rp3 - r1q) / 2; h4 = T * H * k4; tb4 = 1 - H * (rp3 + r1q) / 2; mu4 = S3 - T * tb4
        d4 = 1 + h4 * h4; U4 = d4 + mu4 * h4
        Pb = k4 * k4 * mu4 * (tb4 * (S3 + mu4) + 3 * T * H * H * k4 * k4) / (2 * d4 * d4 * U4)
        tot += kap - Rb * alq - Pb * al3
    return low(tot / n)

def certify_FI(maxdepth=14, verbose=True):
    """adaptive subdivision in (T,H,r2,r3); boxes with r2 > r3 are discarded"""
    stack = []
    n0 = (3, 3, 4, 4)
    for i in range(n0[0]):
        for j in range(n0[1]):
            for k in range(n0[2]):
                for l in range(n0[3]):
                    stack.append(((arb(i) / n0[0], arb(i + 1) / n0[0]), (arb(j) / n0[1], arb(j + 1) / n0[1]),
                                  (arb(k) / n0[2], arb(k + 1) / n0[2]), (arb(l) / n0[3], arb(l + 1) / n0[3]), 0))
    cnt = 0; ok = 0; worst = None; deep = 0
    while stack:
        b = stack.pop()
        cnt += 1
        if b[2][0] > b[3][1]:
            continue
        T = TMAX * ball(*b[0]); H = ball(*b[1]); r2 = ball(*b[2]); r3 = ball(*b[3])
        v = fi_box(T, H, r2, r3, 12)
        if v > 0:
            ok += 1
            worst = v if worst is None or v < worst else worst
            continue
        if b[4] >= maxdepth:
            return False, cnt, b
        deep = max(deep, b[4] + 1)
        # split the coordinate cyclically (r2, r3, H, T)
        w = [b[0][1] - b[0][0], b[1][1] - b[1][0], 2 * (b[2][1] - b[2][0]), 2 * (b[3][1] - b[3][0])]
        i = max(range(4), key=lambda t: float(w[t]))
        mid = (b[i][0] + b[i][1]) / 2
        for part in ((b[i][0], mid), (mid, b[i][1])):
            nb = list(b); nb[i] = part; nb[4] = b[4] + 1
            stack.append(tuple(nb))
        if verbose and cnt % 20000 == 0:
            print("  boxes", cnt, "open", len(stack), flush=True)
    return True, cnt, (ok, worst, deep)

def constants():
    """-P(1,sqrt3) and an upper bound for R(y3,N') <= sup k * ((sqrt3-1)/2)^3/12"""
    a = arb(1); b = S3; h = (b - a) / 2; d = 1 + h * h; m2 = (a + h) * (a + h) / d
    P = (1 + b * h).log() - 3 * d.log() / 2 + (a * a - m2) / 2
    R = (1 - a * h).log() - 3 * d.log() / 2 + (b * b - m2) / 2
    ks = max(upp(fin(T * khat(T, ball(arb(j) / 200, arb(j + 1) / 200)))) for i in range(50) for j in range(100)
             for T in [TMAX * ball(arb(i) / 50, arb(i + 1) / 50)])
    return -P, R, ks * TMAX * TMAX * TMAX / 96

if __name__ == "__main__":
    t0 = time.time()
    c = constants()
    print("-P(1,sqrt3) =", c[0].str(8), " R(1,sqrt3) =", c[1].str(8), " bound for R(y3,N') =", c[2].str(8), " sum < 0.026:", c[0] + c[2] < arb("0.026"))
    r = certify_B()
    print("(B') certified:", r[0], " smallest quotient (must be > 1):", r[1].str(6) if r[0] else r, " time %.1f" % (time.time() - t0), flush=True)
    r = certify_FI()
    if r[0]:
        print("(FI) certified: True  boxes", r[1], " accepted", r[2][0], " smallest lower bound", r[2][1].str(5), " depth", r[2][2], " time %.1f" % (time.time() - t0))
    else:
        print("(FI) FAILED", r)
