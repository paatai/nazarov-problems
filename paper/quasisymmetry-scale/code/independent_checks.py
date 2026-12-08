"""Independent numerical checks for main.tex (evidence only, not proof).

Single-threaded. Usage:  python3 independent_checks.py {lemma21|lemma22|lemma23|p3|q3|sign|signmid|terms} [args]

Conventions (as in main.tex, Sections 2 and 3): z = tan(theta/2) e^{i phi} (stereographic from the south pole),
x = |z|^2/(1+|z|^2) = sin^2(theta/2), F_{n,j}(x) = 2F1(-n, n+1; 1+j; x),
T_n[p](z) = p_0 P_n(cos theta) + 2 Re sum_{j>=1} p_j z^j F_{n,j}(x).

lemma21 : Lemma 3.3. (a) sympy: H_{n,j} = r^{n-j} P_n^{(j)}(x3/r) (x1+i x2)^j is a homogeneous harmonic polynomial of degree n;
          (b) mpmath: T_n[a t^j] = 2 j!(n-j)!/(n+j)! Re(a P_n^{(j)}(cos th) sin^j th e^{ij phi}) on the whole sphere
              (the basis of NPS Lemma 6.6 in arXiv v2; no Ferrers/DLMF sign conventions involved).
lemma22 : integral formula (3.7) of Lemma 3.5 for random polynomials of FULL degree n with large coefficients, straight and
          deformed paths (mpmath quad), and independently via an exact polynomial antiderivative (flint).
lemma23 : Lemma 3.8. Adversarial maximisation of |P_n'(1-w)| / ((lam/2) I_0(2 sqrt(lam |w|/2))) over complex w, P_n' computed by
          the Legendre recurrence (independent of the Taylor representation used in the proof); and the corollary
          |R_z'(t)| <= lam eps I_0(2 sqrt(2 lam) eps) for |t| <= |z| <= eps.
sign    : direct evaluation (Definition 3.1, arbitrary precision via python-flint) of u = T_n[f_N] built from the
          surrogate F(zeta) = exp(e^R (e^zeta - 1)), on a polar grid of B(north, c/n); reports max u off H,
          area fraction of {u>0} and of H.
signmid : as sign, but with midpoint (non-rigorous) Horner evaluation, for large n.
terms   : at sample points off H, evaluates the three terms of formula (4.6) (path integral along the contour
          Gamma of Step 2 in the proof of Proposition 4.8) and compares their sum with the direct value of u.
p3      : the path bound (P3) of Step 2 in the proof of Proposition 4.8, for the function b_R of Lemma 4.2, over many
          endpoints, R and rho.
q3      : Remark 6.1: the radii in Lemma C cannot be interchanged ("Q3" = the interchanged form), f = -P_n(cos theta).
"""
import sys
import math
import random

import mpmath as mp


# ----------------------------------------------------------------------------------------------------------
def lemma21():
    import sympy as sp
    x1, x2, x3 = sp.symbols('x1 x2 x3', real=True)
    s = sp.symbols('s')
    print("(a) sympy: H_{n,j} = r^{n-j} P_n^{(j)}(x3/r) (x1+i x2)^j harmonic homogeneous polynomial?")
    for (n, j) in [(3, 1), (4, 2), (5, 5), (6, 3), (7, 4), (8, 1)]:
        Pj = sp.diff(sp.legendre(n, s), s, j)          # parity n-j
        # r^{n-j} P^{(j)}(x3/r) as a polynomial: substitute and simplify with r^2 = x1^2+x2^2+x3^2
        poly = sp.Poly(sp.expand(Pj), s)
        expr = 0
        r2 = x1**2 + x2**2 + x3**2
        for (k,), cf in poly.terms():
            # term cf s^k, k = n-j-2m  ->  cf x3^k r^{n-j-k} = cf x3^k (r2)^m
            m2 = n - j - k
            assert m2 % 2 == 0
            expr += cf * x3**k * r2**(m2 // 2)
        H = sp.expand(expr * (x1 + sp.I * x2)**j)
        lap = sp.expand(sp.diff(H, x1, 2) + sp.diff(H, x2, 2) + sp.diff(H, x3, 2))
        deg_ok = all(sum(mon) == n for mon in sp.Poly(H, x1, x2, x3).monoms())
        print(f"  n={n} j={j}: Laplacian == 0: {lap == 0};  homogeneous of degree n: {deg_ok}")

    print("(b) mpmath: T_n[a t^j] vs 2 j!(n-j)!/(n+j)! Re(a P_n^{(j)}(cos th) sin^j th e^{ij phi}), whole sphere")
    mp.mp.dps = 60
    random.seed(11)
    worst = mp.mpf(0)
    for n in [5, 12, 25, 40]:
        for j in [1, 2, n // 2, n]:
            for _ in range(6):
                th = mp.mpf(random.uniform(0.01, math.pi - 0.05))
                ph = mp.mpf(random.uniform(0, 2 * math.pi))
                a = mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
                z = mp.tan(th / 2) * mp.expj(ph)
                xx = abs(z) ** 2 / (1 + abs(z) ** 2)
                T = 2 * mp.re(a * z ** j * mp.hyp2f1(-n, n + 1, 1 + j, xx))
                Pj = mp.diff(lambda y: mp.legendre(n, y), mp.cos(th), j)
                ref = 2 * mp.factorial(j) * mp.factorial(n - j) / mp.factorial(n + j) * \
                    mp.re(a * Pj * mp.sin(th) ** j * mp.expj(j * ph))
                scale = mp.factorial(j) * mp.factorial(n - j) / mp.factorial(n + j) * mp.factorial(n + j) / \
                    (mp.factorial(n - j) * 2 ** j * mp.factorial(j))  # = P_n^{(j)}(1) normalisation ~ 2^{-j}
                err = abs(T - ref) / max(abs(ref), mp.mpf(10) ** -40, scale * mp.mpf(10) ** -30)
                worst = max(worst, err)
    print(f"  max relative discrepancy over 96 samples (n<=40, theta up to pi-0.05): {mp.nstr(worst, 3)}")


# ----------------------------------------------------------------------------------------------------------
def legendre_and_deriv(n, x):
    """P_n(x), P_n'(x) by the three-term recurrence and P'_{k+1} = P'_{k-1} + (2k+1) P_k (complex x ok)."""
    p0, p1 = mp.mpf(1), x
    d0, d1 = mp.mpf(0), mp.mpf(1)
    if n == 0:
        return p0, d0
    for k in range(1, n):
        p2 = ((2 * k + 1) * x * p1 - k * p0) / (k + 1)
        d2 = d0 + (2 * k + 1) * p1
        p0, p1, d0, d1 = p1, p2, d1, d2
    return p1, d1


def T_direct(n, coeffs, z):
    z = mp.mpc(z)
    xx = abs(z) ** 2 / (1 + abs(z) ** 2)
    val = coeffs[0] * legendre_and_deriv(n, (1 - abs(z) ** 2) / (1 + abs(z) ** 2))[0]
    for j in range(1, len(coeffs)):
        val += 2 * mp.re(coeffs[j] * z ** j * mp.hyp2f1(-n, n + 1, 1 + j, xx))
    return val


def rhs_integral(n, coeffs, z, path):
    z = mp.mpc(z)
    s = 1 + abs(z) ** 2
    alpha, beta = (1 - abs(z) ** 2) / s, 2 * mp.conj(z) / s

    def integrand(t):
        dP = legendre_and_deriv(n, alpha + beta * t)[1]
        return beta * dP * mp.polyval(coeffs[::-1], t)

    tot = mp.mpc(0)
    for A, B in zip(path[:-1], path[1:]):
        A, B = mp.mpc(A), mp.mpc(B)
        tot += mp.quad(lambda u: integrand(A + u * (B - A)) * (B - A), [0, 0.25, 0.5, 0.75, 1])
    p_z = mp.polyval(coeffs[::-1], z)
    return 2 * mp.re(p_z) - coeffs[0] * legendre_and_deriv(n, alpha)[0] - 2 * mp.re(tot)


def lemma22():
    mp.mp.dps = 50
    random.seed(5)
    print("Integral formula (3.7) with random p of full degree n, coefficients up to 10^6, straight and deformed paths")
    worst = mp.mpf(0)
    for n in [3, 10, 25, 40]:
        coeffs = [mp.mpf(random.uniform(-1, 1))] + [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) * 10 ** random.uniform(0, 6)
                                                    for _ in range(n)]
        for z in [mp.mpc(0.07, 0.03), mp.mpc(-0.2, 0.35), mp.mpc(0.9, -1.3)]:
            T = T_direct(n, coeffs, z)
            I1 = rhs_integral(n, coeffs, z, [0, z])
            I2 = rhs_integral(n, coeffs, z, [0, mp.mpc(-0.5, 0.8), mp.mpc(1.1, 0.4), z])
            sc = sum(abs(c) for c in coeffs) * (1 + abs(z)) ** n
            e = max(abs(T - I1), abs(T - I2)) / sc
            worst = max(worst, e)
            print(f"  n={n:2d} z={mp.nstr(z, 3):>14s}: T={mp.nstr(T, 14):>22s}  straight={mp.nstr(I1, 14):>22s}"
                  f"  deformed={mp.nstr(I2, 14):>22s}")
    print(f"  max |difference| / (sum|p_j| (1+|z|)^n) = {mp.nstr(worst, 3)}")


# ----------------------------------------------------------------------------------------------------------
def lemma23():
    mp.mp.dps = 40
    print("Kernel bound |P_n'(1-w)| <= (lam/2) I_0(2 sqrt(lam|w|/2)): adversarial grid over w")
    for n in [1, 2, 5, 20, 80, 300]:
        lam = n * (n + 1)
        worst, arg_w = mp.mpf(0), None
        for lr in [k / 4 for k in range(-40, 21)]:          # |w| from 1e-10 to 1e5 times 1/lam (log grid)
            r = mp.mpf(10) ** lr / lam
            for k in range(24):
                w = r * mp.expj(2 * mp.pi * k / 24)
                lhs = abs(legendre_and_deriv(n, 1 - w)[1])
                rhs = lam / mp.mpf(2) * mp.besseli(0, 2 * mp.sqrt(lam * r / 2))
                q = lhs / rhs
                if q > worst:
                    worst, arg_w = q, (mp.nstr(r * lam, 3), k * 15)
        print(f"  n={n:4d}: max ratio = {mp.nstr(worst, 8)} at lam|w| = {arg_w[0]}, arg w = {arg_w[1]} deg")
    print("Corollary |R_z'(t)| <= lam eps I_0(2 sqrt(2 lam) eps), |t|<=|z|<=eps, eps = tan(c/2n)")
    random.seed(3)
    for n in [10, 100, 1000]:
        lam = n * (n + 1)
        worst = mp.mpf(0)
        for c in [0.5, 1.0, 2.0, 2.4]:
            eps = mp.tan(mp.mpf(c) / (2 * n))
            for _ in range(200):
                z = eps * mp.sqrt(random.random()) * mp.expj(random.uniform(0, 2 * math.pi))
                t = abs(z) * mp.sqrt(random.random()) * mp.expj(random.uniform(0, 2 * math.pi))
                sz = 1 + abs(z) ** 2
                dR = 2 * mp.conj(z) / sz * legendre_and_deriv(n, (1 - abs(z) ** 2 + 2 * t * mp.conj(z)) / sz)[1]
                bound = lam * eps * mp.besseli(0, 2 * mp.sqrt(2 * lam) * eps)
                worst = max(worst, abs(dR) / bound)
        print(f"  n={n:5d}: max |R_z'(t)|/bound over 800 samples = {mp.nstr(worst, 6)}")


# ----------------------------------------------------------------------------------------------------------
def surrogate_coeffs(R, jmax, prec_bits):
    """Taylor coefficients of exp(x(e^zeta-1)), x = e^R (exact recurrence F' = x e^zeta F), as flint arb."""
    from flint import arb, ctx
    ctx.prec = prec_bits
    x = arb(R).exp()
    inv_fact = [arb(1)]
    for k in range(1, jmax + 2):
        inv_fact.append(inv_fact[-1] / k)
    phi = [arb(1)]
    for j in range(jmax):
        s = arb(0)
        for k in range(j + 1):
            s += phi[j - k] * inv_fact[k]
        phi.append(x * s / (j + 1))
    return phi


def hyp_row(n, N, X):
    """F_{n,j}(X) for j = 1..N (X small, arb), by direct summation of the terminating series."""
    from flint import arb, ctx
    tiny = arb(2) ** (-(ctx.prec + 20))
    A = [arb(1)]
    for k in range(n):
        A.append(A[-1] * (k - n) * (n + 1 + k) * X / (k + 1))
        if k > 10 and abs(A[-1]) < tiny:
            break
    out = [None] * (N + 1)
    for j in range(1, N + 1):
        tot, poch = arb(0), arb(1)
        for k in range(len(A)):
            if k > 0:
                poch *= (j + k)
            tot += A[k] / poch
        out[j] = tot
    return out


def build_u_radial(n, c, R, rho, N, phi, r):
    """Real cosine coefficients b_j(r) = phi_j (rho r/eps)^j F_{n,j}(r^2/(1+r^2)), so that u = sum_j b_j cos(j psi)."""
    from flint import arb
    eps = (arb(c) / (2 * n)).tan()
    X = r * r / (1 + r * r)
    F = hyp_row(n, N, X)
    q = arb(rho) * r / eps
    b = [arb(0)] * (N + 1)
    qp = arb(1)
    for j in range(1, N + 1):
        qp *= q
        b[j] = phi[j] * qp * F[j]
    return b


MIDPOINT = False


def cos_sum(b, psi):
    """sum_{j>=1} b_j cos(j psi) = Re sum b_j w^j, w = e^{i psi}, by complex Horner. In interval mode the radius
    can grow by up to |cos psi|+|sin psi| per step (box 'wrapping effect'), but remains a rigorous bound; with
    MIDPOINT = True radii are discarded after every step (non-rigorous, used only for the largest run)."""
    from flint import acb
    N = len(b) - 1
    w = acb(psi.cos(), psi.sin())
    acc = acb(0)
    for j in range(N, 0, -1):
        acc = acc * w + b[j]
        if MIDPOINT:
            acc = acc.mid()
    return (acc * w).real


def choose_N(phi, rho, n, tol=1e-12):
    from flint import arb
    tail, N = arb(0), n
    for j in range(len(phi) - 1, 0, -1):
        tail += abs(phi[j]) * arb(rho) ** j
        if tail > arb(tol):
            N = j
            break
    return min(N + 5, n)


def sign(n=600, R=1.5, rho=3.0, a=3.0, cs=(1.0, 2.0, 2.3, 2.5, 2.7), nr=20, nphi=180):
    from flint import arb, ctx
    mx = float(math.exp(math.exp(R) * (math.exp(rho) - 1)))
    digits = int(math.log10(mx)) + 70
    prec = int(3.33 * digits) + 64
    phi = surrogate_coeffs(R, n, prec)
    N = choose_N(phi, rho, n)
    print(f"n={n} R={R} rho={rho} N={N} max|F| on |zeta|<=rho ~ 1e{math.log10(mx):.1f}, working precision {prec} bits")
    pi = arb.pi()
    for c in cs:
        ctx.prec = prec
        eps = (arb(c) / (2 * n)).tan()
        worst_off = -1e300
        pos = tot = Hs = 0.0
        max_rad, uncertified = 0.0, 0
        for ir in range(nr):
            r = eps * (ir + arb(0.5)) / nr
            b = build_u_radial(n, c, R, rho, N, phi, r)
            w = float((r * (eps / nr) * 4 / (1 + r * r) ** 2).mid())
            for ip in range(nphi):
                psi = 2 * pi * (ip + arb(0.5)) / nphi
                u = cos_sum(b, psi)
                rad = float(u.rad())
                if rad > 1e-3:
                    raise RuntimeError("precision loss: radius %s" % rad)
                max_rad = max(max_rad, rad)
                uf = float(u.mid())
                if abs(uf) <= rad:
                    uncertified += 1
                zr = float((arb(rho) * r / eps).mid())
                ps = float(psi.mid())
                re_z, im_z = zr * math.cos(ps), zr * math.sin(ps)
                inH = abs(im_z) <= math.pi / 2 and re_z >= -a * math.exp(-R)
                tot += w
                Hs += w if inH else 0.0
                pos += w if uf > 0 else 0.0
                if not inH:
                    worst_off = max(worst_off, uf)
        J0 = float(mp.besselj(0, c))
        print(f"  c={c:4.2f} J0(c)={J0:+.4f}  max u off H = {worst_off:+.5f}   area frac(u>0) = {pos / tot:.4f}   "
              f"area frac(H) = {Hs / tot:.4f}   [max interval radius {max_rad:.1e}, sign-uncertified points "
              f"{uncertified}/{nr * nphi}]", flush=True)


# ----------------------------------------------------------------------------------------------------------
def terms(n=400, R=1.5, rho=2.5, c=2.0, npts=8, seed=7):
    """Formula (4.6) at points off H: u = 2Re h(z) - P_n(cos th) - 2Re int_gamma R_z' h dt, gamma = (eps/rho) Gamma."""
    from flint import arb
    mx = float(math.exp(math.exp(R) * (math.exp(rho) - 1)))
    digits = int(math.log10(mx)) + 40
    prec = int(3.33 * digits) + 64
    phi = surrogate_coeffs(R, n, prec)
    N = choose_N(phi, rho, n)
    mp.mp.dps = digits
    phim = [mp.mpf(p.mid().str(digits, radius=False)) for p in phi[:N + 1]]
    eps = mp.tan(mp.mpf(c) / (2 * n))
    a_par = 3.0
    random.seed(seed)
    print(f"n={n} R={R} rho={rho} c={c} N={N}; columns: zeta1, direct u, 2Re h, -P_n, -2Re path integral, sum - direct")
    cnt = 0
    while cnt < npts:
        zeta1 = mp.mpc(random.uniform(-rho, rho), random.uniform(-rho, rho))
        if abs(zeta1) > rho:
            continue
        if abs(mp.im(zeta1)) <= mp.pi / 2 and mp.re(zeta1) >= -a_par * mp.e ** (-R):
            continue                                    # inside H
        cnt += 1
        z = eps * zeta1 / rho
        # direct value (Definition 3.1) with p_j = phi_j/2 (rho/eps)^j
        xx = abs(z) ** 2 / (1 + abs(z) ** 2)
        u_dir = mp.mpf(0)
        for j in range(1, N + 1):
            u_dir += mp.re(phim[j] * zeta1 ** j * mp.hyp2f1(-n, n + 1, 1 + j, xx))
        # h(t) = 1/2 + f_N(t) = (1/2) sum_{j<=N} phi_j (rho t/eps)^j   (phi_0 = 1)
        h = lambda t: mp.polyval(phim[::-1], rho * t / eps) / 2
        s = 1 + abs(z) ** 2
        alpha, beta = (1 - abs(z) ** 2) / s, 2 * mp.conj(z) / s
        if mp.re(zeta1) <= 0:
            Gam = [0, zeta1]
        else:
            sg = 1 if mp.im(zeta1) > 0 else -1
            Gam = [0, mp.mpc(0, sg * mp.pi / 2), zeta1]
        path = [eps * g / rho for g in Gam]
        tot = mp.mpc(0)
        for A, B in zip(path[:-1], path[1:]):
            A, B = mp.mpc(A), mp.mpc(B)
            tot += mp.quad(lambda u: beta * legendre_and_deriv(n, alpha + beta * (A + u * (B - A)))[1]
                           * h(A + u * (B - A)) * (B - A), [0, 0.1, 0.3, 0.6, 1])
        t1 = 2 * mp.re(h(z))
        t2 = -legendre_and_deriv(n, alpha)[0]
        t3 = -2 * mp.re(tot)
        print(f"  zeta1={mp.nstr(zeta1, 3):>16s}  u={mp.nstr(u_dir, 8):>12s}  2Re h={mp.nstr(t1, 6):>11s}  "
              f"-P_n={mp.nstr(t2, 6):>10s}  path={mp.nstr(t3, 6):>11s}  diff={mp.nstr(t1 + t2 + t3 - u_dir, 3)}",
              flush=True)


# ----------------------------------------------------------------------------------------------------------
def p3(Rs=(0.0, 0.5, 1.0, 2.0, 4.0, 8.0), rhos=(2.0, 10.0, 50.0), nrand=300, seed=11, m=20001):
    """(P3) in Step 2 of the proof of Proposition 4.8: int_Gamma b |dzeta| <= 5 e^{-R/2} + rho e^{-e^R/2} for every
    endpoint zeta1 off H, |zeta1| <= rho, with b = 1[zeta + R in Pi_+] exp(e^R (e^{Re zeta} cos Im zeta - 1))
    (the majorant of |F_R| - kappa_R from Lemma 4.2)."""
    import numpy as np
    rng = np.random.default_rng(seed)
    a_par = 3.0
    u = np.linspace(0.0, 1.0, m) ** 3                   # nodes clustered at the start of each segment

    def b(zeta, R):
        x, y = zeta.real, zeta.imag
        ind = (x >= -R) & (np.abs(y) <= np.pi / 2)
        return np.where(ind, np.exp(np.exp(R) * (np.exp(np.minimum(x, 50.0)) * np.cos(y) - 1)), 0.0)

    def seg(A, B, R):
        s = u * abs(B - A)
        return np.trapezoid(b(A + u * (B - A), R), s)

    print("(P3): max over endpoints of int_Gamma b |dzeta| / (5 e^{-R/2} + rho e^{-e^R/2}); case-wise constants in brackets")
    for R in Rs:
        for rho in rhos:
            bound = 5 * math.exp(-R / 2) + rho * math.exp(-math.exp(R) / 2)
            cands = [rho * np.exp(1j * psi) for psi in np.linspace(np.pi / 2, 3 * np.pi / 2, 361)]
            cands += [rho * np.exp(1j * psi) for psi in (0.6, 1.0, 1.4, -0.6, -1.0, -1.4)]
            while len(cands) < 361 + 6 + nrand:
                z1 = complex(rng.uniform(-rho, rho), rng.uniform(-rho, rho))
                if abs(z1) <= rho:
                    cands.append(z1)
            worst, worst_z, worst_case = 0.0, None, 0.0
            for z1 in cands:
                if abs(z1.imag) <= np.pi / 2 and z1.real >= -a_par * math.exp(-R):
                    continue                            # inside H: not needed
                if z1.real <= 0:
                    val = seg(0j, z1, R)
                    psi = math.atan2(z1.imag, z1.real)
                    case = (1.97 * math.exp(-R / 2) if abs(math.sin(psi)) >= 2 ** -0.5
                            else 2 * math.sqrt(2) * math.exp(-R) + rho * math.exp(-math.exp(R) / 2))
                else:
                    sg = 1.0 if z1.imag > 0 else -1.0
                    val = seg(0j, 1j * sg * np.pi / 2, R) + seg(1j * sg * np.pi / 2, z1, R)
                    case = 1.4 * math.exp(-R / 2)
                if val / bound > worst:
                    worst, worst_z = val / bound, z1
                worst_case = max(worst_case, val / case)
            print(f"  R={R:4.1f} rho={rho:5.1f}: max ratio to (P3) bound = {worst:.4f} at zeta1 = {worst_z:.3f};"
                  f"  [max ratio to case-wise constant = {worst_case:.4f}]", flush=True)


# ----------------------------------------------------------------------------------------------------------
def q3(ns=(20, 50, 200), deltas=(0.01, 0.05), m=1200):
    """Remark 6.1 of main.tex: Lemma C with the two radii interchanged ("Q3") fails for f = -P_n(cos theta),
    s = (1+delta) theta_{n,1}. eps := ratio(f, B(north, s)); Q3 would give a zero x with ratio(f, B(x, 2s)) <= 4 eps. The zeros of f are the nodal
    circles theta = theta_{n,k}; by rotational symmetry it suffices to take x at polar angle theta_{n,k}, phi = 0."""
    import numpy as np
    from scipy.special import eval_legendre, roots_legendre

    def ratio(n, alpha, R):
        # geodesic polar coordinates (r, t) about x = (sin alpha, 0, cos alpha); area element sin r dr dt (midpoint rule)
        r = (np.arange(m) + 0.5) * R / m
        t = (np.arange(2 * m) + 0.5) * np.pi / m
        rr, tt = np.meshgrid(r, t, indexing="ij")
        x = np.array([math.sin(alpha), 0.0, math.cos(alpha)])
        e1 = np.array([math.cos(alpha), 0.0, -math.sin(alpha)])
        e2 = np.array([0.0, 1.0, 0.0])
        p3c = (np.cos(rr) * x[2] + np.sin(rr) * (np.cos(tt) * e1[2] + np.sin(tt) * e2[2]))
        f = -eval_legendre(n, np.clip(p3c, -1.0, 1.0))
        w = np.sin(rr)
        return float((w * (f > 0)).sum() / w.sum())

    print("Q3 test: f = -P_n(cos theta), s = (1+delta) theta_{n,1}; eps = ratio(f, B(north, s)); "
          "min over zeros x of ratio(f, B(x, 2s)) vs 4 eps")
    for n in ns:
        th = np.sort(np.arccos(roots_legendre(n)[0]))   # nodal angles theta_{n,k}, increasing
        for d in deltas:
            s = (1 + d) * th[0]
            eps = ratio(n, 0.0, s)
            mins = min(ratio(n, a, 2 * s) for a in th[th < math.pi / 2 + 1e-12])
            print(f"  n={n:4d} delta={d:.2f}: s*sqrt(lam) = {s * math.sqrt(n * (n + 1)):.3f}, eps = {eps:.4f}, 4 eps = {4 * eps:.4f}, "
                  f"min_x ratio(f, B(x, 2s)) = {mins:.4f}  ->  Q3 {'FAILS' if mins > 4 * eps else 'holds'}", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "lemma21"
    if cmd == "p3":
        p3()
    if cmd == "q3":
        q3()
    if cmd == "lemma21":
        lemma21()
    elif cmd == "lemma22":
        lemma22()
    elif cmd == "lemma23":
        lemma23()
    elif cmd in ("sign", "signmid"):
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 600
        rho = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
        cs = tuple(float(v) for v in sys.argv[4:]) or (1.0, 2.0, 2.3, 2.5, 2.7)
        if cmd == "signmid":
            MIDPOINT = True
            sign(n=n, rho=rho, cs=cs, nr=16, nphi=144)
        else:
            sign(n=n, rho=rho, cs=cs)
    elif cmd == "terms":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 400
        c = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
        terms(n=n, c=c)
