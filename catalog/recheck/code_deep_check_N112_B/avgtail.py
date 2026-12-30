# Curated by Paata Ivanisvili
"""Averaged tail bound.  a*sum_{j>=k} w_j <= E_xi row_k(xi), xi and X independent with law mu, row_k(xi)=E_mu B_k(X.xi/sqrt n).
For fixed xi the row integral is bounded through the marginal of the tilted law in direction xi: with g increasing, phi(u)=exp(1.5u/n) g(u/(n l^2)) has
phi''>=0, phi'''>=0, so among even log-concave marginals with the same second and fourth moment the law with density exp(-(|x|/s-r)_+) is extremal, and
its value Phi(M) increases with the standardized fourth moment M in [9/5,6].  The mean and the variance of M over xi are controlled by the fourth
cumulant bound, |T_4| and A_4; a quadratic majorant of Phi (linear program, then verified) gives the average."""
from hi_ind import *
from caps import RadLP, NodeLP, lin_nodes, GF
from scipy.optimize import linprog


def Hm(i, r):
    return r ** (i + 1) / (i + 1) + sum(factorial(i) * r ** j / factorial(j) for j in range(i + 1))


RG = np.concatenate([np.linspace(0, 6, 101)[:-1], np.linspace(6, 20, 29)[:-1], np.linspace(20, 40, 6)])      # Phi decreases in r, so r=40 serves for r>40
H0, H2, H4 = Hm(0, RG), Hm(2, RG), Hm(4, RG)
MG = H4 * H0 / H2 ** 2            # decreasing from 6 to 9/5
YS = np.arange(0, 1601) / 20.0     # y-grid for the integrals (step 1/20 up to 80)


def gk(k, y):
    return y ** (k // 2) * (1 + y / 4) / (1 + y) ** (k // 2 - 1)


def check_third(k, beta=Fraction(45, 100), ymax=18):
    """g, g', g''>=0 and g'''+3 b g''+3 b^2 g'+b^3 g>=0 on [0,ymax], b>=beta: exact polynomial signs"""
    import sympy as sp
    y = sp.symbols('y')
    m = k // 2
    g = y ** m * (1 + y / 4) / (1 + y) ** (m - 1)
    b = sp.Rational(beta.numerator, beta.denominator)
    d = [g, sp.diff(g, y), sp.diff(g, y, 2), sp.diff(g, y, 3)]
    for e in (d[1], d[2], d[3] + 3 * b * d[2] + 3 * b * b * d[1] + b ** 3 * d[0]):
        num = sp.Poly(sp.numer(sp.together(e)), y)
        den = sp.Poly(sp.denom(sp.together(e)), y)
        assert den.eval(1) > 0 and all(c >= 0 for c in den.all_coeffs())
        while num.eval(0) == 0:
            num = sp.Poly(sp.quo(num.as_expr(), y, y), y)
        assert num.eval(1) > 0 and num.count_roots(0, ymax) == 0, (k, e)
    return True


class Rho:
    """rho_j(t)=int_0^1 (n-1) w^{n-2} G_j(w t^) dw, G_j(s)=s^{j+1} exp(1.5(1-s^2)), t^=t sqrt((n+2)/n); E_Omega phi_j(Y)=E_mu rho_j phi_j(X)/E_mu rho_0.
    rho_j is unimodal and rho_j'=(n-1)(G_j-rho_j)/t."""
    def __init__(s, n, nodes):
        s.n = n; q = (Q(Fraction(n + 2, n))).sqrt()
        s.val = {}
        for j in (0, 2, 4):
            out, G = [], []
            for x in nodes:
                th = Q(Fraction(x)) * q
                t2 = Q("1.5") * th * th; S = ZERO_; term = th ** (j + 1)
                for i in range(0, 80):
                    S += term * (n - 1) / (n + j + 2 * i); term = term * (-t2) / (i + 1)
                S += arb(0, 1e-20)
                out.append(S * Q("1.5").exp()); G.append(th ** (j + 1) * (Q("1.5") - t2).exp())
            s.val[j] = (out, G)

    def rng(s, j):
        """lower and upper bounds on the cells"""
        out, G = s.val[j]; m = len(out) - 1
        L, H = np.zeros(m), np.zeros(m)
        for i in range(m):
            a, b = out[i], out[i + 1]
            L[i] = min(lo(a), lo(b)) * (1 - 1e-13) - 1e-18
            hi = max(up(a), up(b))
            if not (G[i + 1] >= b) and not (G[i] <= a):                 # increasing at the left end, decreasing at the right end
                q = Q(Fraction(s.n + 2, s.n)).sqrt()
                pk = ((Q(j) + 1) / 3).sqrt() / q                         # maximum of G_j
                hi = max(hi, up(G[i]), up(G[i + 1]), up((Q(Fraction(j + 1, 3))) ** Q(Fraction(j + 1, 2)) * (Q("1.5") - Q(Fraction(j + 1, 2))).exp()) if up(pk) > s.nod[i] and lo(pk) < s.nod[i + 1] else 0)
            H[i] = hi * (1 + 1e-13) + 1e-18
        return L, H


ZERO_ = arb(0)


def rho_table(n, R):
    nodes = [Fraction(float(x)) for x in R.l] + [Fraction(float(R.h[-1]))]
    r = Rho.__new__(Rho); r.nod = [float(x) for x in nodes]; Rho.__init__(r, n, nodes)
    out = {j: r.rng(j) for j in (0, 2, 4)}; out["nodes"] = {}
    for j in (0, 2, 4):
        v = np.array([float(x.mid()) for x in r.val[j][0]])
        out["nodes"][j] = (v[:-1], v[1:], float(out[j][1][0]))
    return out


def curv(j):
    """sup over [0,2.45] of |G_j''|, G_j(s)=s^{j+1}exp(1.5(1-s^2)); |rho_j''(t)|<=(n+2)/n sup|G_j''|"""
    s = np.linspace(0, 2.45, 24501)
    g = np.exp(1.5 - 1.5 * s * s) * (j * (j + 1) * s ** max(j - 1, 0) - 3 * (2 * j + 3) * s ** (j + 1) + 9 * s ** (j + 3))
    return float(np.abs(g).max()) * 1.05 + .05          # grid step 1e-4, third derivative below 400


CURV = {j: curv(j) for j in (0, 2, 4)}


def m_stats(n, R, rt, A2, A4, T4, b1=1.00001):
    """upper bounds for the mean of M(xi) and of its standard deviation, xi~mu"""
    S = NodeLP(R); nd = {j: rt["nodes"][j][:2] + (S.w2 * CURV[j], rt["nodes"][j][2], 0.0) for j in (0, 2, 4)}
    mean_ = lambda *parts: S.sup(*lin_nodes(parts))
    e0lo, e0hi = -mean_((-1, nd[0])), mean_((1, nd[0]))
    e2lo, e2hi = -mean_((-1, nd[2])), mean_((1, nd[2]))
    e4hi = mean_((1, nd[4])); e4lo = -mean_((-1, nd[4]))
    sbar4 = (e2lo / e0hi) ** 2
    # K=sup E rho_4 E rho_0/(E rho_2)^2 : sqrt(K)<=kap if E[(al rho_4+rho_0/al)/2-kap rho_2]<=0 for some al
    al = np.sqrt((e0lo + e0hi) / (e4lo + e4hi))
    kap = (al * e4hi + e0hi / al) / 2 / e2lo * (1 + 1e-6)
    for _ in range(4):
        z = mean_((al / 2, nd[4]), (1 / (2 * al), nd[0]), (-kap, nd[2]))
        if z > -1e-6:
            break
        kap += z / e2lo * (1 - 1e-6)
    # the last value of kap is verified once more (z<=0), otherwise a larger one is taken
    while mean_((al / 2, nd[4]), (1 / (2 * al), nd[0]), (-kap, nd[2])) > 0:
        kap += 1e-5
    K = kap ** 2 * GF
    mid2, mid4 = (e2lo + e2hi) / 2, (e4lo + e4hi) / 2
    d2 = R.sup(np.maximum((rt[2][0] - mid2) ** 2, (rt[2][1] - mid2) ** 2)); d4 = R.sup(np.maximum((rt[4][0] - mid4) ** 2, (rt[4][1] - mid4) ** 2))
    S0 = np.sqrt(d2 * A2) / e0lo                                    # |traceless part of the tilted covariance|
    sd_s2 = A2 * np.sqrt(d2) / n / e0lo                             # L2(xi) norm of s^2(xi)-mean
    T4t = b1 ** 2 * np.sqrt(28.223 * n) + 3 * S0 ** 2               # |STF E_Omega Y^4|
    c40, c42 = 3 * n / (n + 2), 6 * n / (n + 4)
    mean_m = T4t * T4 / n ** 2
    sd_m = c42 * A2 * np.sqrt(d4) / n / e0lo + np.sqrt(A4) * T4t / n ** 2
    err = 6 * 2 * b1 * sd_s2 / sbar4                                 # || M - m/sbar^4 ||
    return (c40 * K + mean_m / sbar4 + err) * GF, (sd_m / sbar4 + err) * GF, dict(K=K, e0=(e0lo, e0hi), e2=(e2lo, e2hi), e4=(e4lo, e4hi), S0=S0, sd_s2=sd_s2, T4t=T4t)


def quad_average(Phi, mean, sd):
    """sup of E Phi(M) for E M<=mean, sd(M)<=sd; Phi given on the r-grid (step function on [MG[i+1],MG[i]] bounded by Phi[i])"""
    Mhi, Mlo = MG * (1 + 1e-12), np.append(MG[1:], 1.8) * (1 - 1e-12)
    sc = Phi[0]
    # Phi <= al0 + al1 (M-mean) + al2 (M-mean)^2, al1>=0, al2>=0 : minimize al0+al2 sd^2.  (If E M<mean, replace M by M+mean-E M: Phi increases.)
    A, b = [], []
    for M in (Mhi, Mlo):
        A.append(np.stack([-np.ones(len(M)), -(M - mean), -(M - mean) ** 2], 1)); b.append(-Phi / sc)
    r = linprog([1, 0, sd ** 2], A_ub=np.vstack(A), b_ub=np.concatenate(b), bounds=[(None, None), (0, None), (0, None)], method="highs")
    if r.status != 0:
        return sc
    a0, a1, a2 = r.x; a1, a2 = max(a1, 0.0), max(a2, 0.0)
    # verification: minimum of the quadratic on each interval
    v = mean - a1 / (2 * a2) if a2 > 0 else -np.inf
    x = np.clip(v, Mlo, Mhi)
    q = np.minimum.reduce([a1 * (M - mean) + a2 * (M - mean) ** 2 for M in (Mhi, Mlo, x)])
    a0 = float(np.max(Phi / sc - q))
    return min((a0 + a2 * sd ** 2) * sc * (1 + 1e-9) + 1e-12 * sc, sc)


def avg_tails(n, L, v, Tm, mean, sd, ks=(10, 12, 14)):
    """bounds of a*sum_{j>=k} w_j"""
    N = Q(n); J0 = 2.35; out = {}               # (sqrt 3+sqrt(k-2))^2>=3(1+J0^2) for k>=10
    if not Tm * Q(Fraction(n + 2, n)).sqrt() < Q("2.35"):
        return out
    b1 = 1.00001
    lam = np.sqrt(b1 * H0 / H2)                                       # scale of the extremal law with second moment b1
    # masses of the cells [y_i,y_{i+1}] under exp(-(y-r)_+)/H0
    Y0, Y1 = YS[:-1], YS[1:]
    F = lambda y, r: np.where(y <= r, y, r + 1 - np.exp(-np.maximum(y - r, 0)))
    W = np.array([(F(Y1, r) - F(Y0, r)) / h for r, h in zip(RG, H0)]) * (1 + 1e-12)
    qs = np.arange(1, 921) * J0 / 920
    for k in ks:
        best = None
        wp = k * k * comb(k, k // 2) / 2 ** k
        for d in (19,):                                         # near the optimum for n=95..114
            l = lo(L * (-Q(d) / N).exp()) * (1 - 1e-14)
            if l < .56:
                continue
            um = n * J0 ** 2
            phi_ = lambda u: np.exp(1.5 * u / n) * gk(k, u / (n * l * l))
            # quadratic Taylor extension beyond um (derivatives of phi at um bounded by exact formulas)
            f0, f1, f2 = taylor(k, l, n, um)
            u = (lam[:, None] * Y1[None, :]) ** 2; ub = np.maximum(u - um, 0)
            val = np.where(u <= um, phi_(np.minimum(u, um)), f0 + f1 * ub + f2 / 2 * ub ** 2)
            c = lam ** 2; y = 80.0                                       # beyond y=80: quadratic extension times exponential decay
            Phi = (np.sum(W * val, axis=1) + np.exp(-(y - RG)) / H0 * 4 * (f0 + f1 * c * y * y + f2 * c * c * y ** 4)) * GF
            Phi = np.maximum.accumulate(Phi[::-1])[::-1]
            main = (1 + 2 * up(v)) / l * np.exp(1.5 * (l * l - 1)) * quad_average(Phi, mean, sd)
            gi = float(np.sum(gk(k, qs ** 2 / l ** 2))) * J0 / 920
            short = .31 * np.sqrt(n) * (n - 1) / (n - 1 - (k + 1)) * np.exp(-d) / l ** 2 * gi
            l0 = lo(L) * np.exp(-46 / n)
            deep = 8 * n ** 3 * (n - 1) / (n - 6) * np.exp(-46) / l0 ** 6
            val = (main + short + deep) * (n - 4) * (n - 6) * wp * (1 + 1e-8)
            if best is None or val < best[0]:
                best = (val, d, main / (main + short + deep), Phi[0] * (1 + 2 * up(v)) / l * np.exp(1.5 * (l * l - 1)) * (n - 4) * (n - 6) * wp)
        out[k] = best
    return out


def taylor(k, l, n, um):
    """phi, phi', phi'' at um for phi(u)=exp(1.5u/n) g(u/(n l^2)), rounded up"""
    y = um / (n * l * l); m = k // 2; be = 1.5 / n; s = 1 / (n * l * l)
    g = gk(k, y)
    # logarithmic derivatives of g: L1=m/y+1/(4+y)-(m-1)/(1+y), L2=-m/y^2-1/(4+y)^2+(m-1)/(1+y)^2
    L1 = m / y + 1 / (4 + y) - (m - 1) / (1 + y); L2 = -m / y ** 2 - 1 / (4 + y) ** 2 + (m - 1) / (1 + y) ** 2
    g1, g2 = g * L1, g * (L2 + L1 * L1)
    E = np.exp(be * um)
    return E * g * GF, E * (be * g + s * g1) * GF, E * (be * be * g + 2 * be * s * g1 + s * s * g2) * GF


def avg_data(n, dat, R, rt, T4):
    """{k: bound of a*sum_{j>=k} w_j}"""
    mean, sd, inf = m_stats(n, R, rt, up(dat['A'][2]), up(dat['A4f']), T4)
    t = avg_tails(n, dat['L'], dat['v'], dat['e']['Tm'], mean, sd)
    return {k: Q(Fraction(float(v[0]))) for k, v in t.items()}, (mean, sd)
