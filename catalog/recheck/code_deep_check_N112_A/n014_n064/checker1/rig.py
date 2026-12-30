# Curated by Paata Ivanisvili
# Rigorous geometry constants (python-flint arb, outward rounding to rationals).
# imported by verify_cov.py, local.py, check_cover.py (and by the finder).  numpy is used only to FIND the polynomial majorants in _gb_const; they are verified in exact arithmetic.
from flint import arb, arb_poly, fmpq, fmpz, ctx
from functools import lru_cache
from math import comb
ctx.prec = 160


def Q(x):
    """exact rational from a decimal string / int / fmpq"""
    if isinstance(x, fmpq): return x
    if isinstance(x, int): return fmpq(x)
    if isinstance(x, str):
        s = x.strip(); neg = s.startswith('-'); s = s.lstrip('+-')
        e = 0
        if 'e' in s or 'E' in s:
            s, ee = s.replace('E', 'e').split('e'); e = int(ee)
        if '.' in s:
            i, f = s.split('.')
        else:
            i, f = s, ''
        num = fmpz(int((i or '0') + f)); den = fmpz(10) ** len(f)
        q = fmpq(num, den)
        if e > 0: q = q * fmpq(fmpz(10) ** e)
        if e < 0: q = q / fmpq(fmpz(10) ** (-e))
        return -q if neg else q
    raise TypeError(type(x))


DEN = 10 ** 7


def rdown(a, den=DEN):
    """rational <= the ball a"""
    v = (arb(a) * den).lower().floor()
    n_ = v.unique_fmpz()
    assert n_ is not None
    q = fmpq(n_, den); assert arb(q) <= arb(a); return q


def rup(a, den=DEN):
    v = (arb(a) * den).upper().ceil()
    n_ = v.unique_fmpz()
    assert n_ is not None
    q = fmpq(n_, den); assert arb(q) >= arb(a); return q


@lru_cache(maxsize=None)
def a0(n):
    """kappa_n/(2 kappa_{n-1}) = sqrt(pi) Gamma((n+1)/2) / (2 Gamma(n/2+1))"""
    return arb.pi().sqrt() * arb(fmpq(n + 1, 2)).gamma() / arb(fmpq(n + 2, 2)).gamma() / 2


@lru_cache(maxsize=None)
def Icoef(n, j):
    return [fmpq(comb(i + j, j), n * comb(n + j, j)) for i in range(n)]


def Iq(n, j, e):
    """I_j(e') of l.1857 for rational e', exact"""
    s = fmpq(0)
    for c in reversed(Icoef(n, j)):
        s = s * e + c
    return s


@lru_cache(maxsize=None)
def e_upper(n, C):
    """rational e' in [0,1] with I_0(e') >= a0/C, close to equality (needs 1/n < a0/C < 1)"""
    y = a0(n) / arb(C)
    lo, hi = fmpq(0), fmpq(1)
    assert arb(Iq(n, 0, hi)) >= y
    for _ in range(34):
        mid = (lo + hi) / 2
        if arb(Iq(n, 0, mid)) >= y: hi = mid
        else: lo = mid
    # keep a short denominator
    num = (arb(hi) * DEN * 10).upper().ceil().unique_fmpz()
    e = min(fmpq(num, DEN * 10), fmpq(1))
    assert arb(Iq(n, 0, e)) >= y
    return e


@lru_cache(maxsize=None)
def L0_low(n, C):
    """rational lower bound of L_0(C) (first comparison family), C rational"""
    y = a0(n) / arb(C)
    if not (y < 1): return rdown((arb(3) / (n + 2)).sqrt()) if y > 1 else fmpq(0)
    if not (y > fmpq(1, n)): return None  # C too large: treat by caller
    e = e_upper(n, C)
    return rdown((y / ((n + 2) * arb(Iq(n, 2, e)))).sqrt())


@lru_cache(maxsize=None)
def H0_up(n, C):
    """rational upper bound of H_0(C) (second comparison family)"""
    y = a0(n) / arb(C)
    assert y > fmpq(1, n) and y < 1
    b = (n * y - 1) / (n - 1)
    J2 = b ** 3 / 3 + (1 - b) * (b * b / n + 2 * b * (1 - b) / (n * (n + 1)) + 2 * (1 - b) ** 2 / (n * (n + 1) * (n + 2)))
    return rup((y / ((n + 2) * J2)).sqrt())


@lru_cache(maxsize=None)
def phi_cells(n, k, H, ncell=300):
    """cells of the one-parameter family of l.1852-1866 for y0=a0/H: list of (upper width W, upper bound of Phi_{2k})"""
    y0 = a0(n) / arb(H)
    emax = e_upper(n, H)
    js = list(range(0, 2 * k + 1)); pol = [arb_poly([arb(c) for c in Icoef(n, j)]) for j in js]
    vals = []
    for i in range(ncell + 1):
        e = emax * i / ncell
        e = emax if i == ncell else fmpq((e * DEN * 10).floor(), DEN * 10)
        I = [pj(arb(e)) for pj in pol]
        a = (y0 - I[0]) / (1 - I[0])
        # plateau length lies in [0,1): at the last node a<=0 is possible by rounding -> clip to the ball union [0]
        if i == ncell: a = arb(0)
        def J(jj):
            r = a ** (jj + 1) / (jj + 1)
            for l in range(jj + 1):
                r += comb(jj, l) * a ** (jj - l) * (1 - a) ** (l + 1) * I[l]
            return r
        J2, Jk = J(2), J(2 * k)
        vals.append((J2, Jk))
    pref = arb(1)
    for p in range(k): pref = pref * (fmpq(n, 2) + 1 + p) / (fmpq(1, 2) + p)
    out = []
    for i in range(ncell):
        W2 = y0 / ((n + 2) * vals[i][0])           # upper width^2 at the left end
        Phi = W2 ** k * vals[i + 1][1] * pref / y0  # moment at the right end
        out.append((W2.upper(), Phi.upper()))
    return out


def Fk_up(n, k, H, v, xs, ncell=300):
    """rational upper bounds of F_k(x) for each rational x in xs (F_k nondecreasing in x)"""
    cells = phi_cells(n, k, H, ncell)
    res = []
    run = []
    cur = None
    for W2, Phi in cells:
        cur = Phi if cur is None else (Phi if Phi > cur else cur) if not (Phi <= cur) else cur
        run.append((W2, cur))
    for x in xs:
        w2 = 1 / (arb(v) * arb(x)) ** 2
        best = run[0][1]
        for W2, c in run:
            if arb(W2) < w2: break       # certainly excluded cell (and all later ones: W decreasing)
            best = c
        res.append(rup(best, 10 ** 6))
    return res


def Fk_lin(n, k, H, v, kn, M=12):
    """linear upper bounds of F_k on the segments of the grid kn: rational lists c0,c1 with F_k(x) <= c0[i]+c1[i] x for kn[i]<=x<=kn[i+1], c1>=0.
    Proof: F_k is nondecreasing; with t_j=x0+(x1-x0)j/M and c0+c1 t_j >= F_k(t_{j+1}) for j<M one has F_k(x)<=F_k(t_{j+1})<=c0+c1 t_j<=c0+c1 x on [t_j,t_{j+1}]"""
    xs = []
    for x0, x1 in zip(kn, kn[1:]): xs += [x0 + (x1 - x0) * j / M for j in range(M)]
    xs.append(kn[-1]); cells = phi_cells(n, k, H); val = []; i = 0; cur = None; best = None; c0 = []; c1 = []
    for x in xs:                                                    # one scan through the cells: W2 decreasing, x increasing
        w2 = 1 / (arb(v) * arb(x)) ** 2
        while i < len(cells) and not (arb(cells[i][0]) < w2):
            P_ = arb(cells[i][1]); cur = P_ if cur is None or not (P_ <= cur) else cur; i += 1
        val.append(rup(cur if cur is not None else arb(cells[0][1]), 10 ** 6))
    for s_ in range(len(kn) - 1):
        y = val[s_ * M:(s_ + 1) * M + 1]; x0, x1 = kn[s_], kn[s_ + 1]; sl = (y[M] - y[0]) / (x1 - x0); sl = fmpq((sl * 10 ** 6).ceil(), 10 ** 6); lift = max(y[j + 1] - y[0] - sl * (x1 - x0) * j / M for j in range(M)); c = y[0] + max(lift, fmpq(0)) - sl * x0
        c0.append(fmpq((c * 10 ** 6).ceil(), 10 ** 6)); c1.append(sl)
    return c0, c1


def rj(n, J):
    r = {0: fmpq(1)}; j = 0
    while j < J:
        r[j + 2] = -fmpq(j + 1, j + n - 1) * r[j]; j += 2
    return r


def Pj(n, J, xi):
    P = [fmpq(1), xi]
    for j in range(1, J):
        P.append(((2 * j + n - 2) * xi * P[j] - j * P[j - 1]) / (j + n - 2))
    return P


def P_tail(n, xi, N):
    """bound of |P_j(xi)| for all j>=2N : E (xi^2+(1-xi^2)U^2)^N, U coordinate on S^{n-2}, exact rational"""
    # E U^{2i} = prod_{l<i} (1+2l)/(n-1+2l)
    s = fmpq(0); mom = fmpq(1); a = xi * xi; b = 1 - a
    for i in range(N + 1):
        s += comb(N, i) * a ** (N - i) * b ** i * mom
        mom = mom * fmpq(1 + 2 * i, n - 1 + 2 * i)
    return s


def Sn_up(n):
    """upper bound of S_n (l.2016-2018): a(K) <= (n-1) log S_n for every K=-K"""
    return rup((((arb.pi() * (n + 2)).log() * fmpq(n, 2) - (arb(fmpq(n, 2)) + 1).lgamma() - fmpq(12296, 10000) * n) / (n - 1)).exp())


# lines V <= al Delta + be n in the position E tau = Id (V = E|tau-Id|^2, Delta = -E log det tau): numbers of vlines.json, proved by vlemma.py; the last one, V <= n/5, is Lemma 6.1 with w(x) = x
V_LINES = ((fmpq(2248888, 10 ** 6), fmpq(1164, 10 ** 5)), (fmpq(14593433, 10 ** 7), fmpq(49138, 10 ** 6)), (fmpq(11307598, 10 ** 7), fmpq(74723, 10 ** 6)), (fmpq(6137284, 10 ** 7), fmpq(12409, 10 ** 5)), (fmpq(0), fmpq(1, 5)))


@lru_cache(maxsize=None)
def sB_low(n, u, H):
    """rational lower bound of sB for s>=u, C<=H.  B>=1-.35 e, e=log(s C^(1/n)) (l. 2385-2414);  B>=exp(d-e) if psi(d):=d+log(1+(al d+be)/3)/2<=e (LEMMA_29_30.md), so sB>=H^(-1/n)exp(d) for psi(d)<=log u+log(H)/n"""
    h = arb(H).log() / n; e = arb(u).log() + h; best = rdown(arb(u) * (1 - fmpq(35, 100) * e)); D = 10 ** 9
    for al, be in V_LINES:
        ok = lambda k: bool(arb(fmpq(k, D)) + (1 + arb((al * fmpq(k, D) + be) / 3)).log() / 2 <= e)
        if not ok(0): continue
        a, b = 0, D                                                   # psi increases; psi(0)<=e; e<1
        while b - a > 1:
            c = (a + b) // 2
            if ok(c): a = c
            else: b = c
        best = max(best, rdown((arb(fmpq(a, D)) - h).exp()))
    return best


@lru_cache(maxsize=None)
def lines_proved():
    """the four lines with al>0 are those of vlines.json, and vlemma.py proves them (about 6 s)"""
    import vlemma
    J = vlemma.lines(); assert [(Q(repr(z['alpha'])), Q(repr(z['beta']))) for z in J] == list(V_LINES[:4]) and all(vlemma.prove_line(z)[0] for z in J); return True


def transport_const(n, L, H, u, v, R, y0, kn):
    """constants of (T'):  <D(y/y0)> + 1 - C <rho^n L_*(x/y0)> - 2 s B y0 >= 0,  D(z)=1-2(z-1)+k(z-1)^2,  beta=sB_low (l.2385-2430)
    returns (k, beta, [L_* lower bound on each radial segment]);  beta <= s B on the box"""
    zeta = 1 / (R * y0); k = max(fmpq(3), 2 / zeta + 1 / zeta ** 2)
    beta = sB_low(n, u, H)
    Ls = []
    for x in kn[:-1]:
        w = x / y0
        if w <= 1: Ls.append(fmpq(0)); continue
        a = min(w - 1, 1 / k); q = 1 - 1 / (w * w * (1 - 2 * a + k * a * a)); Ls.append(max(fmpq(0), fmpq((q * 10 ** 7).floor(), 10 ** 7)))
    return k, beta, Ls


def capC(n, b):
    """normalised measure of a cap of radius b (0<b<pi, exact rational or ball) in S^(n-1): I_{sin^2 b}((n-1)/2,1/2)/2, resp. 1 minus it for b>pi/2"""
    b = arb(b); hp = arb.pi() / 2; v = (b.sin() ** 2).beta_lower(arb(fmpq(n - 1, 2)), arb(fmpq(1, 2)), regularized=True) / 2
    if b < hp: return v
    if b > hp: return 1 - v
    return v.union(1 - v)


def _cap_float(n, b): return float(capC(n, fmpq(int(b * 10 ** 6), 10 ** 6)).mid())


def _cap_phi(n, r, il, b1, M):
    """lower bound of Phi_r(C(b1)) = int (-psi'(d)) C(b1+d) dd, psi(d)=(il-1/(r cos d))_+^2 (lower Riemann sum), b1 rational"""
    from math import acos
    d0 = acos(min(1.0, 1 / (float(arb(r).mid()) * float(arb(il).mid())))) + 1e-5; st = fmpq(int(d0 / M * 10 ** 7) + 1, 10 ** 7); s = arb(0); prev = None
    for i in range(M + 1):
        d = st * i; z = arb(il) - 1 / (arb(r) * arb(d).cos()); psi = z * z if z > 0 else (arb(0) if z <= 0 else (z * z).union(arb(0)))
        if prev is not None:
            df = (prev[1] - psi).lower()
            if df > 0: s += df * prev[2].lower()
        prev = (d, psi, capC(n, min(b1 + d, fmpq(3))))
    return s.lower()


@lru_cache(maxsize=20000)
def cap_kappa(n, r, il, ih, V1, b, M=30):
    """isoperimetric cap inequality: <(y-iota)^2> >= kappa * sigma(rho>=r), il<=iota<=ih, r>1/il.   E={rho>=r}: dist(v,E)<=d gives h(v)>=r cos d,
    sigma(dist(.,E)<=d) >= C(b+d) if sigma(E)=C(b) (Levy), so <(y-iota)^2> >= Phi_r(sigma(E)); Phi_r(S)/S is nonincreasing (C log-concave).
    sigma(E) <= ih r^-m (Markov); if <(y-iota)^2> <= V1 is known, sigma(E) <= C(b) as soon as Phi_r(C(b)) >= V1.
    b = rational cap radius (part of the certificate).  Returns a rational lower bound of kappa (0 if the choice of b is not justified)."""
    if r * il <= 1: return fmpq(0)
    ph = _cap_phi(n, r, il, b, M); Cb = capC(n, b)
    if not (Cb >= arb(ih) * arb(r) ** (-(n - 1)) or (V1 is not None and ph >= arb(V1))): return fmpq(0)     # sigma(E) <= C(b) by Markov or by V1
    k = ph / Cb
    if not (k > 0): return fmpq(0)
    kf = float(k.lower()); from math import floor, log10
    e = 6 - int(floor(log10(kf))); return rdown(k, 10 ** max(e, 1))


def parallel_const(n, L, R, eps, y0=None, alpha=None):
    """constants of (P''), l.2449-2462 with a free reference y0, z=y/y0, w=x/y0, P0=log C-n log y0 >= P0low >= 0, omega=min(1,z^4), b=<omega>:
      b P0 <= <Psi t^2/y0^2+((n-2)Psi-1)(z-1)t/y0+(4n+16/b_*)(z-1)^2+n(z-1)/(1+eps)+n eps(w-1)/(1+eps)>,
      b >= 1-4<(1-z)_+> >= 1-alpha-<(z-1)^2>/alpha+2<z-1>          [4(1-z)_+ <= alpha+(1-z)^2/alpha+2(1-z)]
    so 0 <= <Psi t^2/y0^2+((n-2)Psi-1)(z-1)t/y0+k2 (z-1)^2+lin (z-1)+n eps(w-1)/(1+eps)-c0>, k2=4n+16/b_*+P0/alpha, lin=n/(1+eps)-2 P0, c0=P0(1-alpha).
    returns (y0, Psi upper, k2 upper, lin, c0)  (lin, c0 are exact for the rational P0low); y0=None means y0=L^(1/n) rounded down, P0=0"""
    if y0 is None: y0 = rdown(arb(L) ** fmpq(1, n)); P0 = fmpq(0)
    else: P0 = rdown(arb(L).log() - n * arb(y0).log(), 10 ** 6)
    if P0 < 0: return None
    xi = 1 / (1 + eps); Psi = rup(-(1 - arb(xi)).log() - arb(xi))
    zm = min(fmpq(1), 1 / (R * y0)); k2 = 4 * n + 16 / zm ** 4 + (P0 / alpha if P0 > 0 else 0); k2 = fmpq((k2 * 1000).ceil(), 1000)
    return y0, Psi, k2, n / (1 + eps) - 2 * P0, P0 * (1 - alpha) if P0 > 0 else fmpq(0)


# ---------------------------------------------------------------- a priori bound of <(y-iota)^2> (l.2223-2253 of main.tex; formulas and checks as in the
# coordinator's part3_largeC_27_89.py):  G=<|grad z|^2> <= gam{-1+(n-9/2)(1/n+d2)+D4^(1-1/P) H},  V_z <= n(n+2) d2/(2 m^2)+G/(4(n+2)),  z=y/iota
def _pair_ok(xi, lam, m):
    """<y^(n-6)(1-xi y^3)^2> <= lam (A-1)+(1-xi)^2 (normalisation <y^m>=1): pointwise polynomial inequality, double zero at y=1 removed, all y>0"""
    from flint import fmpq_poly
    K = lam + 5 * (1 - xi) ** 2 + 6 * xi * (1 - xi); c = [fmpq(0)] * (m + 3)
    c[m + 1] += m * lam; c[m] += m * ((1 - xi) ** 2 - lam); c[0] += K; c[m] -= K; c[m - 5] -= m; c[m - 2] += 2 * m * xi; c[m + 1] -= m * xi * xi
    q, r = divmod(fmpq_poly(c), fmpq_poly([1, -2, 1]))
    if r != 0: return False

    def pos_on(l, rr, depth=0):
        a = q(fmpq_poly([l, rr - l])); D = q.degree(); sh = fmpq_poly([a[D - i] for i in range(D + 1)])(fmpq_poly([1, 1]))       # (1+u)^D a(u/(1+u)) = u^D rev(1+1/u)
        if all(sh[i] > 0 for i in range(D + 1)): return True
        if depth > 12: return False
        mid = (l + rr) / 2; return pos_on(l, mid, depth + 1) and pos_on(mid, rr, depth + 1)
    if not (pos_on(fmpq(0), fmpq(1)) and pos_on(fmpq(1), fmpq(2))): return False
    sh = q(fmpq_poly([2, 1])); return all(sh[i] >= 0 for i in range(sh.degree() + 1))


@lru_cache(maxsize=None)
def _gb_const(n):
    """(gam, H, pairs) for dimension n"""
    import numpy as np
    lb = lambda a, b: arb(a).lgamma() + arb(b).lgamma() - arb(a + b).lgamma(); up = lambda x: arb(x.upper()); m = n - 1
    P = fmpq(n + 4, 5); e = (fmpq(n - 3) - 3 * P) / 2; assert e > 0 and 4 * (n - fmpq(9, 2)) >= 2 * (n - 4)
    a1, a2 = arb(fmpq(2 * n - 9, 2)), arb(n - 4); N = 1500; s = arb(0)
    for i in range(N):                                               # upper Riemann sum of t^4 (1-t^2)^e L(sqrt(1-t^2))^P, L increasing
        l, r = arb(fmpq(i, N)), arb(fmpq(i + 1, N)); w = 1 - l * l; q = w.sqrt() if i else arb(1); w = w if i else arb(1)
        s += r ** 4 * w ** arb(e) * ((a1 * (q ** 3 + 2 * q * q) + a2 * (2 * q + 1)) / (1 + q) ** 2) ** arb(P)
    H = up(((s / N / (lb(fmpq(1, 2), fmpq(n - 1, 2)).exp() / 2)).log() / arb(P)).exp()); gam = up((lb(fmpq(1, 2), fmpq(n - 1, 2)) - lb(fmpq(1, 2), fmpq(n - 2, 2))).exp())
    y = np.exp(np.linspace(np.log(.3), np.log(4), 20000)); pairs = []
    for z in (6, 7, 8, 9, 10):
        x = z / 10; lhs = y ** -5 * (1 - x * y ** 3) ** 2 - (1 - x) ** 2 - (5 * (1 - x) ** 2 + 6 * x * (1 - x)) * (y ** -float(m) - 1) / m; den = (y - 1) + (y ** -float(m) - 1) / m; ok = np.abs(y - 1) > 3e-3
        xi, lam = fmpq(z, 10), fmpq(int(np.ceil(np.max(lhs[ok] / den[ok]) * 1000 + 2)), 1000)
        if _pair_ok(xi, lam, m): pairs.append((xi, lam))
    return gam, H, tuple(pairs), P


def CMAX(n):
    """every non-ball in covariance position has C < CMAX(n): l. 2203-2252 of main.tex, proved in ball arithmetic by the coordinator's program part3_largeC_27_89.py (27<=n<=89: exactly these thresholds;
    n=25, 26 with 1.40: the same program, output in data/largeC_25_26.txt)"""
    return fmpq(140, 100) if 25 <= n <= 26 else fmpq(139, 100) if 27 <= n <= 40 else fmpq(135, 100) if 41 <= n <= 89 else None


@lru_cache(maxsize=None)
def T2_const(n, L, H, u, v, R, t, ys, M=400):
    """constants of the transport inequality (T2), t>0, ys>1/t:   <rho^n (min(rho^2/t^2,1) - 2 beta/t + 1) + (k2/L) (y-ys)^2> >= 0.
    Proof: T_0 = Brenier map of the standard Gaussian Z=R_2 omega to the isotropic law ~exp(-|x|^2_{K/s}/2), T_0=R_1 rho(theta)theta/s, R_i chi_n-distributed, R_1 independent of theta~nu, R_2 of omega~sigma,
    E T_0.Z = nB, sB>=beta=sB_low.  s T_0.Z = R_1R_2 rho(theta)theta.omega <= R_1R_2 min(rho(theta),h(omega)) <= t R_1 sqrt(psi(rho(theta))) R_2 sqrt(phi(omega)),
    psi=min(rho^2/t^2,1), phi=max(1,h^2/t^2); so 2sB/t <= E_nu psi+<phi>.  phi <= 1+k2 (y-ys)^2 on y=1/h>=1/R; multiply by 1/C=<rho^n> <= 1/L.
    returns (beta, k2): beta<=sB on the box, k2 upper bound of max (1/(t y)^2-1)/(y-ys)^2 on [1/R,1/t] (upper Riemann bound)"""
    beta = sB_low(n, u, H); a, b = 1 / R, 1 / t; k2 = fmpq(0)
    if ys <= b: return None
    if a < b:
        for i in range(M):
            y0, y1 = a + (b - a) * i / M, a + (b - a) * (i + 1) / M; g = (1 / (t * y0) ** 2 - 1) / (ys - y1) ** 2
            if g > k2: k2 = g
    return beta, fmpq((k2 * 1000).ceil(), 1000)


def D4_bound(n, L, v):
    """|Pi_4 D|^2 <= this number (D=rho^(n+4)/v^2, C>=L, s<=v).  The law exp(-|x|_K)/(n!|K|) divided by sqrt(n+1)s is isotropic, even, log-concave, so the trace-free part of its fourth moment has
    squared norm <= 28.223 n (Prop. "fourth", l. 1411-1486); its fourth moment is n(n+2)(n+3)C/((n+1)s^4) <rho^(n+4) theta^(4)>, and |Pi_4 F|^2 = n(n+2)(n+4)(n+6)/24 |<F STF theta^(4)>|^2"""
    q = fmpq((n + 1), n * (n + 2) * (n + 3)) * v * v / L; b = fmpq(28223, 1000) * n * fmpq(n * (n + 2) * (n + 4) * (n + 6), 24) * q * q; return fmpq((b * 10 ** 6).ceil(), 10 ** 6)


def V1_apriori(n, L, v, il, ih):
    a = apriori(n, L, v, il, ih); return None if a is None else a[0]


@lru_cache(maxsize=2000)
def apriori(n, L, v, il, ih):
    """rational upper bounds of <(y-iota)^2>, <|grad y|^2> and <Y^2> (Y = degree two part of f) for all solutions with C>=L, s<=v, il<=iota<=ih"""
    m = n - 1; gam, H, pairs, P = _gb_const(n); sh = arb(v) * arb(il) ** fmpq(-1, m); Ah = arb(il) ** fmpq(-n, m) / arb(L); up = lambda x: arb(x.upper())
    if Ah > sh: Ah = sh                                              # A <= s in the normalisation <rho^m>=1
    T = Ah * sh ** 4; D4 = 6 * (n + 1) * T / (n * (n + 2) * (n + 3)); av = None
    for xi, lam in pairs:
        z = up(arb(lam) * (Ah - 1) + (1 - arb(xi)) ** 2); av = z if av is None or z < av else av
    if av is None: return None
    if not (av > 0): av = arb(0)
    d2 = up(8 * (n + 4) * T / (n * (n + 2) ** 2) * av); G = up(gam * (-1 + (n - arb(fmpq(9, 2))) * (arb(fmpq(1, n)) + d2) + D4 ** arb(1 - 1 / P) * H))
    if not (G > 0): G = arb(0)
    V = n * (n + 2) * d2 / (2 * m * m) + G / (4 * (n + 2)); i2 = arb(ih) ** 2; return rup(V * i2, 10 ** 9), rup(G * i2, 10 ** 9), rup(n * (n + 2) * d2 / 2 * i2, 10 ** 9)
