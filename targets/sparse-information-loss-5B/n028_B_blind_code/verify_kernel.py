# Curated by Paata Ivanisvili
# Rigorous proof (ball arithmetic) that the kernel P(v,w,t) = -H_t(v,w,t)/c_p of Section 16 is positive for t > 0.
# With (v,w) = R(cos w, sin w), w = pi/4 + x :  2*pi*P = sum_{n>=0} C_n(R,t) cos(2 n x),
#   C_n = (-1)^n sum_{l,i} beta_{l,i,n} (i+1) t^i (-1)^{i+1} g_{i+1},  g_j = Taylor coefficient of order j at c = lam_l t of
#   Lambda_{2n}(c) = q^{2n}/sqrt(c^2+R^2),  q = R/(sqrt(c^2+R^2)+c),
# and B'_{l,i}(-cos phi) = sum_n beta_{l,i,n} cos(n phi), B'_{l,i} = lam_l A_{l,i} - A_{l,i+1}.
import sys, time
from multiprocessing import Pool
from flint import arb_mat
from verify_potential import *
N1 = 140; IM = max(J, J5)
lams = [arb(1), lam2]; deg = [J, J5]
def lamA(k, l, i): return lams[l] * coef(k, l, i) - coef(k, l, i + 1)
def betas():
    # (-cos phi)^k = (-1)^k 2^{-k} sum_j binom(k,j) cos((k-2j) phi)
    tab = [[[lamA(k, l, i) for k in range(KT + 1)] for i in range(deg[l] + 1)] for l in (0, 1)]
    B = []
    for n in range(N1 + 1):
        w = (arb(1) / 2) ** n * (-1) ** n * (2 if n > 0 else 1); ks = []; k = n; j = 0
        while k <= KT:
            ks.append((k, w)); w = w * (k + 2) * (k + 1) / ((j + 1) * (k + 1 - j)) / 4; k += 2; j += 1
        # k > KT contributes less than 1e-15 to every beta : |coefficient| <= 200 r^k (Cauchy bound M < 8, V_i < 1)
        B.append([[sum((tab[l][i][k] * w for k, w in ks), arb(0)) + (arb(0, 1e-15) if l == 0 else 0) for i in range(deg[l] + 1)] for l in (0, 1)])
    return B
assert 200 * r ** (KT + 1) / (1 - r) < arb(1e-15)
BET = betas()
def tails():
    # n > N1. |beta_n| <= 2 e^{-n h} S, S = sup_{|Y|<=Yh}|B'|, cosh h = Yh < 1/r.  Cauchy estimates for g_j on the disc of radius
    # rho = max(c/2, 1/(2n)) about c >= 0 (Re >= c/2 or Re >= -1/(2n)): |q|^{2n} <= e^{1.1}, |1/sqrt(c^2+1)| <= 1.1 (R = 1), so
    # t^{i-d}|g_j| <= 3.31 (2n)^{j-i+d} 2^{i-d} lam^{-(i-d)}  if t^{i-d} rho^{-(i-d)} <= (2/lam)^{i-d}.
    Yh = arb(fmpq(1143, 1000)); h = (Yh + (Yh * Yh - 1).sqrt()).log(); out = [arb(0)] * 3
    for l in (0, 1):
        for i in range(deg[l] + 1):
            S = sum((abs(lamA(k, l, i)) * Yh ** k for k in range(KT + 1)), arb(0)) + (200 * (r * Yh) ** (KT + 1) / (1 - r * Yh) if l == 0 else 0)
            f = [2 * S * 3.31 * (i + 1) * (2 / lams[l]) ** i]            # coefficient of (2n)^{1}
            f.append(2 * S * 3.31 * (i + 1) * (i * (2 / lams[l]) ** max(i - 1, 0) + (i + 2) * lams[l] * (2 / lams[l]) ** i))
            f.append(2 * S * 3.31 * (i + 1) * (i * (i - 1) * (2 / lams[l]) ** max(i - 2, 0) + 2 * i * (i + 2) * lams[l] * (2 / lams[l]) ** max(i - 1, 0) + (i + 2) * (i + 3) * lams[l] ** 2 * (2 / lams[l]) ** i))
            for d in range(3): out[d] += f[d]
    # sum_{n>N1} (2n)^{d+1} e^{-nh} (and with the factor 4 n^2 for the second derivative in x)
    def ser(p):
        s = sum(((2 * arb(n)) ** p * (-n * h).exp() for n in range(N1 + 1, 400)), arb(0)); return s + (2 * arb(400)) ** p * (-400 * h).exp() * 100
    return [out[d] * ser(d + 1) for d in range(3)], [out[d] * ser(d + 3) for d in range(3)]
TAIL, TAIL2 = tails()
def harm(t, ds, R=None):
    """list of lists: d-th t-derivative of C_n, n <= N1, for d in ds"""
    ctx.cap = IM + 5; R = arb(1) if R is None else R
    out = [[arb(0)] * (N1 + 1) for d in ds]
    for l in (0, 1):
        lam = lams[l]; n_ = deg[l]
        c = arb_series([lam * t, 1]); s = (c * c + R * R).sqrt(); qs = R / (s + c); q2 = qs * qs; L = 1 / s
        tp = [arb(1)]
        for i in range(n_ + 1): tp.append(tp[-1] * t)
        W = []
        for d in ds:
            rows = []
            for i in range(n_ + 1):
                sg = (i + 1) * (-1) ** (i + 1)
                if d == 0: rows.append([(i + 1, sg * tp[i])])
                elif d == 1: rows.append(([(i + 1, sg * i * tp[i - 1])] if i > 0 else []) + [(i + 2, sg * (i + 2) * lam * tp[i])])
                else: rows.append(([(i + 1, sg * i * (i - 1) * tp[i - 2])] if i > 1 else []) + ([(i + 2, sg * 2 * i * (i + 2) * lam * tp[i - 1])] if i > 0 else []) + [(i + 3, sg * (i + 2) * (i + 3) * lam * lam * tp[i])])
            W.append(rows)
        for n in range(N1 + 1):
            bt = BET[n][l]; g = [L[j] for j in range(n_ + 5)]
            for a_, rows in enumerate(W):
                x = arb(0)
                for i in range(n_ + 1):
                    y = arb(0)
                    for (j, wt) in rows[i]: y += wt * g[j]
                    x += bt[i] * y
                out[a_][n] += -x if n % 2 else x
            L = L * q2
    return out
NG = 500                                     # grid in x in [-pi/2,0]
DX = arb.pi() / (2 * NG)
COS = arb_mat(NG + 1, N1 + 1, [(2 * n * DX * j).cos() for j in range(NG + 1) for n in range(N1 + 1)])
def sup(x): return arb(x.upper()) if x > 0 or x.contains(0) else arb(0)
def ab(x): return arb(abs(x).upper())
def lowmin(Cs):                              # rigorous lower bound of min_x sum C_n cos(2 n x), n <= N1
    vals = COS * arb_mat(N1 + 1, 1, Cs)
    mn = min((vals[j, 0] for j in range(NG + 1)), key=lambda z: float(z.lower()))
    B2 = sum((4 * n * n * ab(Cs[n]) for n in range(N1 + 1)), arb(0))
    return mn, B2 * DX * DX / 8
def box(args):
    """t in [t0,t1]: returns a rigorous lower bound; mode 1: dP/dt ; mode 0: P / t"""
    t0, t1, mode = args; tc = arb((t0 + t1) / 2); h = arb((t1 - t0) / 2 * 1.0000001); T = arb((t0 + t1) / 2, (t1 - t0) / 2 * 1.0000001)
    if mode == 1:
        (C1,), (C2,) = harm(tc, [1]), harm(T, [2])
        mn, e = lowmin(C1); rem = h * (sum((ab(x) for x in C2), arb(0)) + TAIL[2]) + e + TAIL[1] + TAIL2[1] * DX * DX / 8
        return float((mn - rem).lower())
    C0, C1 = harm(tc, [0, 1]); (C2,) = harm(T, [2])
    # |F(t)-F(tc)-F'(tc)(t-tc)| <= h^2/2 sup|F''|; check both ends
    rem = h * h / 2 * (sum((ab(x) for x in C2), arb(0)) + TAIL[2]) + TAIL[0] + h * TAIL[1] + (TAIL2[0] + h * TAIL2[1]) * DX * DX / 8
    lo = None
    for sg in (-1, 1):
        mn, e = lowmin([a_ + sg * h * b_ for a_, b_ in zip(C0, C1)]); x = float((mn - e - rem).lower()); lo = x if lo is None else min(lo, x)
    return lo / t1
def adapt(args):
    """subdivide until verified; returns (number of boxes, smallest certified lower bound)"""
    t0, t1, mode = args; stack = [(t0, t1)]; cnt = 0; mn = None
    while stack:
        x0, x1 = stack.pop(); v = box((x0, x1, mode)); cnt += 1
        if v > 0:
            w = v * x0 ** 3 if (mode == 0 and x0 >= 1) else v
            mn = w if mn is None else min(mn, w)
        else:
            if x1 - x0 < 1e-7 * max(x1, 1): return (cnt, -1.0, x0, x1)
            xm = (x0 + x1) / 2; stack += [(xm, x1), (x0, xm)]
    return (cnt, mn)
def small_R(j):
    m = 2000; Rr = arb((j + 0.5) / (10 * m), 0.5001 / (10 * m)); C0 = harm(arb(1), [0], Rr)[0]
    return float((C0[0] - sum((ab(x) for x in C0[1:]), arb(0)) - 2 * TAIL[0]).lower())   # for R <= 1/10, t = 1 the tail is <= 2 TAIL[0]
if __name__ == '__main__':
    assert checkE()
    print("harmonic tails:", [x.str(3) for x in TAIL], [x.str(3) for x in TAIL2]); t0 = time.time()
    A = [(k / 4000, (k + 1) / 4000, 1) for k in range(80)]                       # 0 <= t <= 0.02 : dP/dt > 0 and P(.,0) = 0
    B = []; t = 0.02
    while t < 10.0: d = 0.01 * t if t < 1 else 0.02 * t; B.append((t, t + d, 0)); t += d
    with Pool(8) as p:
        ra = p.map(adapt, A, chunksize=2); print("0<=t<=0.02: dP/dt >= %.4f, %d boxes" % (min(x[1] for x in ra), sum(x[0] for x in ra)), "time %.1f" % (time.time() - t0), flush=True)
        rb = p.map(adapt, B, chunksize=2)
        l1 = [x for g, x in zip(B, rb) if g[0] < 1]; l2 = [x for g, x in zip(B, rb) if g[0] >= 1]
        print("0.02<=t<=1: P/t >= %.4f, %d boxes ; 1<=t<=10: t^2 P >= %.4f, %d boxes" % (min(x[1] for x in l1), sum(x[0] for x in l1), min(x[1] for x in l2), sum(x[0] for x in l2)), "time %.1f" % (time.time() - t0), flush=True)
        rc = p.map(small_R, range(2000), chunksize=20)
        print("t=1, R<=1/10: C_0 - sum|C_n| >= %.4f" % min(rc), " last end point of B: %.3f" % B[-1][1], "time %.1f" % (time.time() - t0))
