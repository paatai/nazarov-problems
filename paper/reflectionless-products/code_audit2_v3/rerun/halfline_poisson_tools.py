"""Theorem L family nu_{lam,kappa} = sum_j lam^{-j kappa} delta_{lam^{-j}}.
Paper numbering (version 3): helper module of check_halfline_poisson.py (Theorem Q, Section 10); the output of
running this file directly (crude series acceleration) is not cited in the paper.

Checks (evidence only):
 (a) D(kappa) = W(lam) - W(1) from the series of the paper's Lemma geometric(c)
     versus the Poisson form  D = (lam^p - 1)/L * sum_n Re M(kappa + 2 pi i n/L),  p = kappa - beta, L = log lam;
 (b) sign of D on (beta, 1+beta/2] and the zero kappa* in (1+beta/2, 1+beta);
 (c) the phase formula on Re z = beta:  arg M(beta+iw) = -pi/2 + S0(w),
     S0 = sum_n [Delta(n+b/2) - Delta(n+1-b/2)],  Delta(y) = atan((y+b/2)/w) - atan(y/w),  and 0 < S0 < pi/2.
"""
import mpmath as mp

mp.mp.dps = 30


def M(z, b):
    R = lambda x: mp.gamma(x) * mp.rgamma(x + 1 - b)
    return mp.gamma(1 - b) * (R(z) - R(b - z))


def D_direct(kap, lam, b):
    t1 = (lam - 1) ** (-b) * (1 + lam ** kap)
    s1 = mp.nsum(lambda j: lam ** (-j * kap) * ((1 - lam ** (-j)) ** (-b) - (lam - lam ** (-j)) ** (-b)), [1, mp.inf])
    s2 = mp.nsum(lambda m: lam ** (m * kap) * ((lam ** m - lam) ** (-b) - (lam ** m - 1) ** (-b)), [2, mp.inf])
    return t1 - s1 - s2


def D_poisson(kap, lam, b):
    L = mp.log(lam)
    p = kap - b
    w = 2 * mp.pi / L
    s = M(kap, b) + 2 * mp.nsum(lambda n: mp.re(M(kap + 1j * w * n, b)), [1, mp.inf])
    return (lam ** p - 1) / L * s


def S0(w, b):
    a = lambda y: mp.atan(y / w)
    Dl = lambda y: a(y + b / 2) - a(y)
    return mp.nsum(lambda n: Dl(n + b / 2) - Dl(n + 1 - b / 2), [0, mp.inf])


if __name__ == "__main__":
    out = []
    for b in [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8")]:
        out.append(f"beta={b}")
        for lam in [mp.mpf("1.25"), mp.mpf(2), mp.mpf(5), mp.mpf(30)]:
            for kap in [b + mp.mpf("0.05"), (1 + b) / 2 + 0.01, 1 + b / 2, 1 + 0.75 * b]:
                d1 = D_direct(kap, lam, b)
                d2 = D_poisson(kap, lam, b)
                out.append(f"  (a) lam={mp.nstr(lam,4)} kappa={mp.nstr(kap,6)}: D_direct={mp.nstr(d1,14)}  D_poisson={mp.nstr(d2,14)}  diff={mp.nstr(abs(d1-d2),3)}")
            # (b) sign scan of D on (b, 1+b/2] and root
            mn = min(D_direct(b + (1 - b / 2) * mp.mpf(i) / 40, lam, b) for i in range(1, 41))
            root = mp.findroot(lambda k: D_direct(k, lam, b), (1 + b / 2 + 1e-6, 1 + b - 1e-6), solver="bisect")
            out.append(f"  (b) lam={mp.nstr(lam,4)}: min D on 40-pt grid of (b,1+b/2] = {mp.nstr(mn,8)} (>0);  kappa* = {mp.nstr(root,12)}")
        for w in [mp.mpf("0.01"), mp.mpf("0.5"), mp.mpf(2), mp.mpf(10), mp.mpf(100)]:
            ph = mp.arg(M(b + 1j * w, b))
            s0 = S0(w, b)
            out.append(f"  (c) w={mp.nstr(w,4)}: arg M(b+iw) + pi/2 = {mp.nstr(ph + mp.pi/2, 14)}, S0 = {mp.nstr(s0, 14)}, Re M = {mp.nstr(mp.re(M(b+1j*w,b)),8)}")
    txt = "\n".join(out)
    print(txt)
    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write(txt + "\n")
