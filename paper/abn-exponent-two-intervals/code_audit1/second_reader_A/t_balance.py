# Curated by Paata Ivanisvili
"""Lemma 3.1 on explicit functions. P-periodic f = f_- + f_+ (frequencies in tSigma_-, tSigma_+), tiny on S=(-w,w) although
f_-, f_+ are large there.  (b): t(Ky-y)(x0) >= 2 t g lambda - 4 log2/pi for x0 with (x0-2rho,x0+2rho) in S, y(x0)>0;
(a): t(Ky-y) >= -t(s1+s2) lambda everywhere.  Control: how close to equality, i.e. would a larger constant be refuted?"""
import numpy as np, math, sys
from flint import arb, acb, acb_mat, arb_mat, ctx
ctx.prec = 700

def run(tg, sm, sp, rho, P, w, epsexp, n=4096):
    Kp = [k for k in range(int(math.ceil(tg / 2 * P)), int((tg / 2 + sp) * P) + 1)]
    Km = [k for k in range(-int((tg / 2 + sm) * P), -int(math.ceil(tg / 2 * P)) + 1)]
    K = Km + Kp
    m = len(K)
    pi = arb.pi()
    W = arb(w)
    def el(d):
        return 2 * W if d == 0 else (2 * pi * d * W / P).sin() * P / (pi * d)
    cache = {}
    def e2(d):
        d = abs(d)
        if d not in cache: cache[d] = el(d).mid()
        return cache[d]
    eps = arb(10) ** epsexp
    A = arb_mat(m, m, [e2(K[j] - K[i]) + (eps if i == j else 0) for i in range(m) for j in range(m)])
    l = arb_mat(m, 1, [1 if k > 0 else -1 for k in K])
    c = A.solve(l, algorithm="approx")
    c = [c[i, 0].mid() for i in range(m)]
    x = (np.arange(n) / n - .5) * P
    roots = [acb(0, 2 * pi * j / n).exp().mid() for j in range(n)]
    fp, fm, f = np.zeros(n), np.zeros(n), np.zeros(n)
    for i in range(n):
        j = i - n // 2
        sp_ = acb(0); sm_ = acb(0)
        for k, ck in zip(K, c):
            z = roots[(j * k) % n] * ck
            if k > 0: sp_ += z
            else: sm_ += z
        fp[i] = float(abs(sp_).mid().log()); fm[i] = float(abs(sm_).mid().log()); f[i] = float(abs(sp_ + sm_).mid().log())
    inS = np.abs(x) < w
    M = f[inS].max()
    # test value of N: log N = log(80 sup_S|f|) + pi tg rho (the lemma is tested with this N; |Phi|<=10 sup_S|f| is not verified separately)
    logN = M + math.log(80) + math.pi * tg * rho
    bp, bm = np.maximum(fp - logN, 0) / math.pi, np.maximum(fm - logN, 0) / math.pi    # t*b
    y = bp + bm
    # K by Fourier multipliers
    q = np.fft.fftfreq(n, d=1.0 / n)
    gx, gw = np.polynomial.legendre.leggauss(200)
    th = (gx + 1) * np.pi / 4                       # v = rho sin th, w = rho cos th
    v, u = rho * np.sin(th), rho * np.cos(th)
    mult = np.zeros(n)
    for i, k in enumerate(q):
        a = 2 * np.pi * abs(k) / P
        inner = 2 * u if a == 0 else 2 * np.sin(a * u) / a
        mult[i] = np.sum(gw * np.pi / 4 * u * np.exp(-a * v) * inner) * 2 / (np.pi * rho ** 2)
    Ky = np.real(np.fft.ifft(np.fft.fft(y) * mult))
    lam = 4 * rho / (3 * np.pi)
    D = Ky - y
    ok = (np.abs(x) < w - 2 * rho) & (y > 0)
    i0 = np.where(ok)[0]
    rhs = 2 * tg * lam - 4 * math.log(2) / math.pi
    print("tg %g s- %g s+ %g rho %g w %g eps 1e%d: log sup_S|f| %.1f, log|f+(0)| %.1f, logN %.1f; points for (b) %d" % (tg, sm, sp, rho, w, epsexp, M, fp[n // 2], logN, len(i0)))
    if len(i0):
        print("   (b) min t(Ky-y) = %.4f   required 2tg*lambda-4log2/pi = %.4f   2tg*lambda = %.4f   ratio to 2tg*lambda %.4f" % (D[i0].min(), rhs, 2 * tg * lam, D[i0].min() / (2 * tg * lam)))
    print("   (a) min t(Ky-y) = %.4f   required >= %.4f ;  min where y=0: %.2e ; integral of Ky-y %.1e" % (D.min(), -(sm + sp) * lam, D[y == 0].min() if (y == 0).any() else 0, D.mean()), flush=True)

for a in ((30, 20, 20, .2, 6, .6, -90), (30, 20, 20, .2, 6, .6, -120), (30, 25, 12, .2, 6, .6, -100), (40, 25, 25, .15, 5, .5, -110), (24, 10, 25, .25, 6, .7, -110)):
    run(*a, n=2048)
