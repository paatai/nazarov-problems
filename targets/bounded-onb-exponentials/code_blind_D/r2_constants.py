"""Blind reconstruction D, level 2: explicit constant for R2 (m = 3).

Above regime (D > 1.17(n+1), L = 3): the level-1 test-function argument (section 2.2-2.3 of the report) with
  c_R(3) = lambda_min of the Gram matrix G_J(a,b) = int_{-1/3}^{1/3} U_a U_b dmu (a,b < 3)   [exact Remez constant],
  K(eps) from the C^2 quintic cutoff, Lambda_1 = (4 sqrt(m) K / c_R)^(2/3), C_expl = max((9/8)^(1/4), 0.64195*2 sqrt(m) b_3 (1+a(delta_eps))/c_R).
For n >= n_1 (so that Lambda >= Lambda_1 and the R4 hypothesis hold whenever D > 1.17(n+1)) this applies; for n < n_1 the
trivial bound sqrt(n+3) (Borwein-Erdelyi, eq. (BE) of the paper, weight 1_{3I}).
"""
import mpmath as mp

mp.mp.dps = 40
m = 3
phi0 = mp.acos(mp.mpf(1) / 3)
I = lambda s: (mp.pi - 2 * phi0) if s == 0 else (mp.sin(s * (mp.pi - phi0)) - mp.sin(s * phi0)) / s
G = mp.matrix(m, m)
for a in range(m):
    for b in range(m):
        G[a, b] = (I(a - b) - I(a + b + 2)) / mp.pi
ev = mp.eigsy(G)[0]
cR = min(ev[i] for i in range(m))
print(f"G_J = {[[float(G[a, b]) for b in range(m)] for a in range(m)]}")
print(f"c_R(3) = lambda_min(G_J) = {mp.nstr(cR, 12)}   (level-1 Chebyshev/Nikolskii bound: {float(1 / (3 * mp.pi / (4 * mp.sqrt(mp.mpf(8) / 9)) * 9 * 17 ** 2)):.3e})")

b3 = mp.sqrt(mp.mpf(9) / 8)
mm3 = 2 / mp.sqrt(3 * mp.pi) * (mp.mpf(8) / 9) ** (mp.mpf(1) / 8)
a = lambda d: 2 / mp.pi * (mp.log(mp.cot(d / 4)) + d + mp.sqrt(2 * d / mp.sin(d / 2)))
sphi0 = mp.sin(phi0)


def consts(eps):
    eps = mp.mpf(eps)
    s1 = sphi0 / (1 + eps / 2)
    t1 = mp.sqrt(1 - s1 ** 2)
    g0 = sphi0 * (eps / 2) / ((1 + eps / 2) * (1 + eps))
    w = t1 - mp.mpf(1) / 3
    L0 = 2 * (mp.pi - 2 * mp.acos(t1))
    L1 = 4
    L2 = 4 * (phi0 - mp.acos(t1)) * (10 / mp.sqrt(3) / w ** 2 + mp.mpf(15) / 8 * t1 / w)
    K = (L2 / g0 ** 2 + (3 * L1 + L0) / g0 ** 3 + 3 * L0 / g0 ** 4) / (2 * mp.pi)
    Lam1 = max(1, (4 * mp.sqrt(m) * K / cR) ** (mp.mpf(2) / 3))
    de = phi0 - mp.asin(sphi0 / (1 + eps))
    Cexp = max((mp.mpf(9) / 8) ** 0.25, mm3 * 2 * mp.sqrt(m) * b3 * (1 + a(de)) / cR)
    # n_1: for n >= n_1 and D > 1.17(n+1): Lambda = 1.5 D > 1.755 (n+1) >= Lam1, and sqrt(2) D >= (1+eps)(n+3)
    s = mp.sqrt(2) * mp.mpf('1.17')
    nR4 = mp.ceil((3 * (1 + eps) - s) / (s - (1 + eps)))
    n1 = int(max(nR4, mp.ceil(Lam1 / mp.mpf('1.755')) - 1, 2))
    return dict(eps=eps, K=K, Lam1=Lam1, delta=de, Cexp=Cexp, n1=n1, triv=mp.sqrt(n1 + 2))


best = None
for e in [0.1, 0.2, 0.3, 0.4, 0.45, 0.5, 0.55, 0.6, 0.63]:
    c = consts(e)
    tot = max(c["Cexp"], c["triv"])
    print(f"eps={e:4}: K={mp.nstr(c['K'], 6)} Lambda_1={mp.nstr(c['Lam1'], 6)} delta={mp.nstr(c['delta'], 5)} "
          f"C_expl={mp.nstr(c['Cexp'], 6)} n_1={c['n1']} sqrt(n_1+2)={mp.nstr(c['triv'], 6)}  max={mp.nstr(tot, 6)}")
    if best is None or tot < best[0]:
        best = (tot, e)
print(f"best eps = {best[1]}: above-regime/finitely-many-n constant = {mp.nstr(best[0], 6)}")
