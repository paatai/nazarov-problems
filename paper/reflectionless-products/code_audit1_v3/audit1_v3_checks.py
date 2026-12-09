#!/usr/bin/env python3
"""Independent checks of paper auditor 1 for version 3 (Sections 9 and 10).  Evidence only.

phi is computed by direct angular quadrature (no hypergeometric closed form):
  phi(u) = omega_{d-2} int_0^pi (u - cos t)(u^2 - 2u cos t + 1)^{-(s+1)/2} sin^{d-2} t dt.
(A) Lemma 9.7: Mellin closed form vs quadrature, including beta = 0.8, 0.9 (not covered by
    check_spheres_poisson.py, which uses beta in {0.3, 0.7}).
(B) Lemma 9.1(c),(d) and Lemma 9.2 on grids: the explicit bounds, phi(u) <= -c_0 u on (0,1) with
    c_0 = beta omega_{d-1} 2^{-1-s}/d, phi > 0 on (1, inf), rho^s phi(rho) + phi(1/rho) > 0.
(C) Lemma 9.9 at kappa = 1: direct sum Sigma_lambda(1) vs (2/Lambda) sum_{n>=1} Re M(1 + i xi_n).
(D) Lemma 10.2(a): Beta form, product form with h_beta, and the defining integral of B; residue 1 at beta;
    zeros at beta/2 and 1 + beta/2; Re B > 0 on a grid of the open strip; |B(x+iy)| |y|^{1-beta} bounded.
(E) Lemma 10.3: the even part G_e vs (G(u) + G(-u))/2, and hat G(xi) = B(kappa + i xi) by quadrature.
"""
import mpmath as mp

mp.mp.dps = 18
out = []


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    out.append(s)


def omega(n):
    """H^{n-1}(S^{n-1}) = 2 pi^{n/2} / Gamma(n/2), i.e. omega_{n-1} in the paper's notation."""
    return 2 * mp.pi ** (mp.mpf(n) / 2) / mp.gamma(mp.mpf(n) / 2)


def phi(u, d, s, delta=None):
    """phi(u); if delta is given, u = 1 + delta and delta is used exactly (no loss of digits near u = 1)."""
    if delta is not None:
        delta = mp.mpf(delta)
        u = 1 + delta
    else:
        u = mp.mpf(u)
        delta = u - 1
    if u < mp.mpf(1) / 2:
        # cancellation-free for small u: int cos t sin^{d-2} t dt = 0, and F - 1 via expm1/log1p
        def f(t):
            c = mp.cos(t)
            Fm1 = mp.expm1(-(s + 1) / 2 * mp.log1p(u * u - 2 * u * c))
            return (u * (Fm1 + 1) - c * Fm1) * mp.sin(t) ** (d - 2)
    else:
        # |u e_1 - y|^2 = (u-1)^2 + 4u sin^2(t/2) and u - cos t = (u-1) + 2 sin^2(t/2), without cancellation near u = 1
        def f(t):
            h = 2 * mp.sin(t / 2) ** 2
            return (delta + h) * (delta ** 2 + 2 * u * h) ** (-(s + 1) / 2) * mp.sin(t) ** (d - 2)
    e = abs(delta)
    pts = [mp.mpf(0)]
    if e > 0:
        p = e
        while p < mp.pi:
            pts.append(p)
            p *= 8
    pts.append(mp.pi)
    return omega(d - 1) * mp.quad(f, pts)


def M_closed(kap, d, s):
    b = s - d + 1
    return (mp.pi ** (mp.mpf(d) / 2) * mp.gamma(1 - b / 2) / mp.gamma((s + 1) / 2)
            * mp.gamma((d - 1 + kap) / 2) * mp.gamma((b + 1 - kap) / 2)
            * mp.rgamma((1 - kap) / 2) * mp.rgamma((d + 1 - b + kap) / 2))


def M_quad(kap, d, s):
    """int_0^inf u^{beta-kappa-1} phi(u) du; near u = 1 the substitution u = 1 -+ w^p, p = 1/(1-beta),
    removes the singularity |u-1|^{-beta}, and the offset u - 1 = -+w^p is passed to phi exactly."""
    b = s - d + 1
    p = 1 / (1 - b)

    def f(u):
        if u == 0:
            return mp.mpf(0)
        return u ** (b - kap - 1) * phi(u, d, s)

    def side(sgn):
        def g(w):
            if w == 0:
                return mp.mpf(0)
            dl = sgn * w ** p
            return (1 + dl) ** (b - kap - 1) * phi(None, d, s, delta=dl) * p * w ** (p - 1)
        return g
    a = (mp.mpf(1) / 2) ** (1 - b)
    return (mp.quad(f, [0, mp.mpf(1) / 2]) + mp.quad(side(-1), [0, a / 4, a])
            + mp.quad(side(1), [0, mp.mpf(1) / 4, 1]) + mp.quad(f, [2, 8, 64, mp.inf]))


# ---------------- (A)
P("## (A) Lemma 9.7: closed form vs quadrature of int u^{beta-kappa-1} phi(u) du")
for d, s in [(2, mp.mpf('1.8')), (3, mp.mpf('2.9')), (4, mp.mpf('3.2'))]:
    b = s - d + 1
    for kap in [mp.mpf(1) - d + mp.mpf('0.4'), mp.mpf('0.5'), mp.mpf(1), 1 + b / 2, mp.mpc(1, 2)]:
        mq, mc = M_quad(kap, d, s), M_closed(kap, d, s)
        P(f"d={d} s={s} beta={mp.nstr(b,3)} kappa={mp.nstr(kap,4)}: quad={mp.nstr(mq,12)} closed={mp.nstr(mc,12)} |diff|={mp.nstr(abs(mq-mc),3)}")

# ---------------- (B)
P("## (B) Lemma 9.1(c),(d), Lemma 9.2 on grids")
for d, s in [(2, mp.mpf('1.2')), (2, mp.mpf('1.9')), (3, mp.mpf('2.5')), (5, mp.mpf('4.8'))]:
    b = s - d + 1
    om = omega(d)
    c0 = b * om * mp.mpf(2) ** (-1 - s) / d
    ins = [mp.mpf(i) / 50 for i in range(1, 50)] + [mp.mpf('0.999'), mp.mpf('0.99999')]
    outs = [1 + mp.mpf(10) ** (-k) for k in (5, 3, 2)] + [mp.mpf(x) for x in ('1.1', '1.5', '2', '3', '10', '100')]
    ok_c0 = all(phi(u, d, s) <= -c0 * u for u in ins)
    ok_b1 = all(abs(phi(u, d, s)) <= s * om * u * (1 - u) ** (-s - 1) for u in ins)
    ok_b2 = all(abs(phi(u, d, s)) <= om * abs(u - 1) ** (-s) for u in ins + outs)
    ok_pos = all(phi(u, d, s) > 0 for u in outs)
    sharp = [phi(r, d, s) * r ** s + phi(1 / r, d, s) for r in outs]
    ratio_small = phi(mp.mpf('1e-4'), d, s) / mp.mpf('1e-4')
    P(f"d={d} s={s}: phi<=-c0*u on (0,1) grid: {ok_c0}; |phi|<=s*om*u(1-u)^(-s-1): {ok_b1}; |phi|<=om|u-1|^(-s): {ok_b2}; "
      f"phi>0 outside: {ok_pos}; min phi^sharp on grid: {mp.nstr(min(sharp),8)} (>0: {min(sharp) > 0}); "
      f"phi(1e-4)/1e-4={mp.nstr(ratio_small,10)} vs -beta*om/d={mp.nstr(-b*om/d,10)}, -c0={mp.nstr(-c0,6)}")

# ---------------- (C)
P("## (C) Lemma 9.9 at kappa=1: direct sum vs Fourier series")
for d, s, lam in [(3, mp.mpf('2.9'), mp.mpf(2)), (2, mp.mpf('1.8'), mp.mpf(3)), (4, mp.mpf('3.2'), mp.mpf(10))]:
    b = s - d + 1
    L = mp.log(lam)
    om = omega(d)
    J1 = int(mp.ceil(45 / (b * L)))      # j -> +inf: terms ~ phi'(0) lam^{-j beta}
    J2 = int(mp.ceil(45 / (d * L)))      # j -> -inf: terms ~ om lam^{j d}
    direct = mp.fsum(lam ** (j * (1 - b)) * phi(lam ** (-j), d, s) for j in range(-J2, J1 + 1))
    # tail j > J1 with phi(u) = phi'(0) u + O(u^3), phi'(0) = -beta om/d
    direct += (-b * om / d) * lam ** (-(J1 + 1) * b) / (1 - lam ** (-b))
    f = lambda n: mp.re(M_closed(mp.mpc(1, 2 * mp.pi * n / L), d, s))
    N = 400
    head = mp.fsum(f(n) for n in range(1, N + 1))
    # tail: Re M(1 + i xi) ~ C xi^{beta-2}; fit C on the last term
    C = f(N) / (2 * mp.pi * N / L) ** (b - 2)
    tail = C * (2 * mp.pi / L) ** (b - 2) * mp.zeta(2 - b, N + 1)
    four = 2 / L * (head + tail)
    P(f"d={d} s={s} lam={lam}: Sigma(1) direct={mp.nstr(direct,12)} Fourier={mp.nstr(four,12)} rel.diff={mp.nstr(abs(direct-four)/abs(four),3)}; min_n<=N Re M(1+i xi_n)>0: {min(f(n) for n in range(1, 60)) > 0}")

# ---------------- (D)
P("## (D) Lemma 10.2: the symbol B")


def B_beta(z, b):
    return mp.beta(z, 1 - b) - mp.beta(b - z, 1 - b)


def B_prod(z, b):
    hb = 2 / mp.pi * mp.gamma(1 - b) * mp.cos(mp.pi * b / 2)
    return -hb * mp.gamma(z) * mp.gamma(b - z) * mp.sin(mp.pi * (z - b / 2))


def B_int(z, b):
    k = lambda x: mp.sign(x) * abs(x) ** (-b)
    f = lambda u: u ** (z - 1) * (k(1 - u) + u ** (-b))
    return mp.quad(f, [0, mp.mpf(1) / 2, 1, 2, mp.inf])


for b in [mp.mpf('0.3'), mp.mpf('0.9')]:
    zs = [mp.mpc(b + (1 - b / 2) * mp.mpf('0.3'), 0.7), mp.mpc(1 + b / 4, -2), mp.mpc(b + 0.05, 5)]
    e1 = max(abs(B_beta(z, b) - B_prod(z, b)) / abs(B_prod(z, b)) for z in zs)
    zs2 = [mp.mpc(b + 0.2, 1), mp.mpc(1 + b / 2 - 0.1, -0.5), mp.mpc(1 + b - 0.2, 0.3)]
    e2 = max(abs(B_int(z, b) - B_prod(z, b)) / abs(B_prod(z, b)) for z in zs2 if b < z.real < 1 + b)
    res = (mp.mpf('1e-12')) * B_prod(b + mp.mpf('1e-12'), b)
    neg = 0
    for i in range(1, 40):
        x = b + (1 - b / 2) * mp.mpf(i) / 40
        for y in [mp.mpf(10) ** e for e in (-4, -2, -1, 0, 0.5, 1, 1.5, 2, 3, 4)]:
            if mp.re(B_prod(mp.mpc(x, y), b)) <= 0:
                neg += 1
    gro = max(abs(B_prod(mp.mpc(x, y), b)) * y ** (1 - b) for x in [b + mp.mpf('0.01'), 1 + b / 2]
              for y in [mp.mpf(10) ** e for e in (1, 2, 3, 4, 5)])
    P(f"beta={b}: Beta vs product rel.err={mp.nstr(e1,3)}; integral vs product rel.err={mp.nstr(e2,3)}; "
      f"(z-beta)B(z) at z=beta+1e-12: {mp.nstr(res,12)}; B(beta/2)={mp.nstr(B_prod(b/2,b),3)}, B(1+beta/2)={mp.nstr(B_prod(1+b/2,b),3)}; "
      f"#(Re B<=0) on 39x10 grid of open strip: {neg}; max |B(x+iy)| y^(1-beta), y in [10,1e5]: {mp.nstr(gro,6)}")

# ---------------- (E)
P("## (E) Lemma 10.3: kernel G")
for b, kap in [(mp.mpf('0.5'), mp.mpf('0.9')), (mp.mpf('0.8'), mp.mpf('1.4'))]:
    al = kap - b
    k = lambda x: mp.sign(x) * abs(x) ** (-b) if x != 0 else mp.mpf(0)
    G = lambda u: mp.e ** (-al * u) * (1 + k(mp.e ** u - 1))
    Ge = lambda u: mp.cosh(al * u) - mp.sinh((kap - b / 2) * abs(u)) / (2 * mp.sinh(abs(u) / 2)) ** b
    errs = max(abs((G(u) + G(-u)) / 2 - Ge(u)) for u in [mp.mpf(x) for x in ('0.01', '0.3', '1', '2.5', '7')])
    xi = mp.mpf('1.7')
    gh = mp.quad(lambda u: G(u) * mp.e ** (-1j * u * xi), [-mp.inf, -5, -1, 0, 1, 5, mp.inf])
    P(f"beta={b} kappa={kap}: max|(G(u)+G(-u))/2 - G_e(u)|={mp.nstr(errs,3)}; hat G(1.7)={mp.nstr(gh,10)} vs B(kappa+1.7i)={mp.nstr(B_prod(mp.mpc(kap, xi), b),10)}")

with open(__file__.replace(".py", "_output.txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
