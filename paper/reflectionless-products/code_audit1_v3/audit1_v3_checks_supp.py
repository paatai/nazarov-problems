#!/usr/bin/env python3
"""Supplement to audit1_v3_checks.py.  Evidence only.

In audit1_v3_checks.py the plain tanh-sinh rule is truncated at the endpoints, and some integrands have
strong algebraic endpoint singularities: u^{beta-kappa} at u = 0 in (A) for (d,s) = (4,3.2) and
kappa >= 1; t^{-beta} in the angular integral of phi(1), the j = 0 term of the direct sum in (C); and
|1-u|^{-beta}, u^{z-1-beta}, u^{z-beta-2} in the defining integral of B in (D).  The truncation error
is about eps^{gamma+1} for an endpoint singularity x^gamma, which explains the larger differences there.
Here every such singularity is removed by a power substitution, phi(1) is also computed in closed form,
  phi(1) = omega_{d-2} 2^{d-2-s} B((d-s)/2, (d-1)/2),
the Fourier tail in (C) gets a two-term fit, and the residue in (D) is computed at higher precision.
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
    """Same as in audit1_v3_checks.py; u = 1 + delta with delta exact if delta is given."""
    if delta is not None:
        delta = mp.mpf(delta)
        u = 1 + delta
    else:
        u = mp.mpf(u)
        delta = u - 1
    if u < mp.mpf(1) / 2:
        def f(t):
            c = mp.cos(t)
            Fm1 = mp.expm1(-(s + 1) / 2 * mp.log1p(u * u - 2 * u * c))
            return (u * (Fm1 + 1) - c * Fm1) * mp.sin(t) ** (d - 2)
    else:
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


def phi1_closed(d, s):
    return omega(d - 1) * mp.mpf(2) ** (d - 2 - s) * mp.beta((d - s) / 2, mp.mpf(d - 1) / 2)


def phi1_subst(d, s):
    """phi(1) by quadrature after t = v^q, q = 2/(1-beta), which removes the endpoint singularity t^{-beta}."""
    b = s - d + 1
    q = 2 / (1 - b)

    def g(v):
        if v == 0:
            return mp.mpf(0)
        t = v ** q
        h = 2 * mp.sin(t / 2) ** 2
        return h * (2 * h) ** (-(s + 1) / 2) * mp.sin(t) ** (d - 2) * q * v ** (q - 1)
    return omega(d - 1) * mp.quad(g, [0, mp.mpf(1) / 2, 1, mp.pi ** (1 / q)])


def M_closed(kap, d, s):
    b = s - d + 1
    return (mp.pi ** (mp.mpf(d) / 2) * mp.gamma(1 - b / 2) / mp.gamma((s + 1) / 2)
            * mp.gamma((d - 1 + kap) / 2) * mp.gamma((b + 1 - kap) / 2)
            * mp.rgamma((1 - kap) / 2) * mp.rgamma((d + 1 - b + kap) / 2))


def M_quad2(kap, d, s):
    """int_0^inf u^{beta-kappa-1} phi(u) du with all endpoint singularities removed:
    u = v^q on (0,1/2], q = 2/(beta - Re kappa + 1);  u = 1 -+ w^p near 1, p = 1/(1-beta);
    u = 2 v^{-r} on [2,inf), r = 2/(d + Re kappa - 1)."""
    b = s - d + 1
    p = 1 / (1 - b)
    q = max(mp.mpf(1), 2 / (b - mp.re(kap) + 1))
    r = max(mp.mpf(1), 2 / (d + mp.re(kap) - 1))

    def f0(v):
        if v == 0:
            return mp.mpf(0)
        u = v ** q
        return u ** (b - kap - 1) * phi(u, d, s) * q * v ** (q - 1)

    def side(sgn):
        def g(w):
            if w == 0:
                return mp.mpf(0)
            dl = sgn * w ** p
            return (1 + dl) ** (b - kap - 1) * phi(None, d, s, delta=dl) * p * w ** (p - 1)
        return g

    def finf(v):
        if v == 0:
            return mp.mpf(0)
        u = 2 * v ** (-r)
        return u ** (b - kap - 1) * phi(u, d, s) * 2 * r * v ** (-r - 1)
    a = (mp.mpf(1) / 2) ** (1 - b)
    v0 = (mp.mpf(1) / 2) ** (1 / q)
    return (mp.quad(f0, [0, v0 / 2, v0]) + mp.quad(side(-1), [0, a / 4, a])
            + mp.quad(side(1), [0, mp.mpf(1) / 4, 1]) + mp.quad(finf, [0, mp.mpf(1) / 2, 1]))


# ---------------- (A')
P("## (A') Lemma 9.7: closed form vs quadrature with all endpoint singularities removed")
cases = [(2, '1.8', [mp.mpf('-0.6'), mp.mpf('1.4')]), (3, '2.9', [mp.mpf('-1.6'), mp.mpf('1.45')]),
         (4, '3.2', [mp.mpf('-2.6'), mp.mpf(1), mp.mpf('1.1'), mp.mpc(1, 2)])]
for d, s_, ks in cases:
    s = mp.mpf(s_)
    b = s - d + 1
    for kap in ks:
        mq, mc = M_quad2(kap, d, s), M_closed(kap, d, s)
        P(f"d={d} s={s} beta={mp.nstr(b,3)} kappa={mp.nstr(kap,4)}: quad={mp.nstr(mq,14)} closed={mp.nstr(mc,14)} |diff|={mp.nstr(abs(mq-mc),3)}")
with mp.workdps(24):
    d, s, kap = 4, mp.mpf('3.2'), mp.mpf('1.1')
    mq, mc = M_quad2(kap, d, s), M_closed(kap, d, s)
    P(f"same at 24 digits: d={d} s={s} kappa={kap}: quad={mp.nstr(mq,14)} closed={mp.nstr(mc,14)} |diff|={mp.nstr(abs(mq-mc),3)}")

# ---------------- (C')
P("## (C') Lemma 9.9 at kappa=1: direct sum (phi(1) exact) vs Fourier series (two-term tail fit)")
for d, s, lam in [(3, mp.mpf('2.9'), mp.mpf(2)), (2, mp.mpf('1.8'), mp.mpf(3)), (4, mp.mpf('3.2'), mp.mpf(10))]:
    b = s - d + 1
    L = mp.log(lam)
    om = omega(d)
    p1c, p1s, p1q = phi1_closed(d, s), phi1_subst(d, s), phi(1, d, s)
    J1 = int(mp.ceil(45 / (b * L)))
    J2 = int(mp.ceil(45 / (d * L)))
    direct = mp.fsum(lam ** (j * (1 - b)) * phi(lam ** (-j), d, s) for j in range(-J2, J1 + 1) if j != 0) + p1c
    direct += (-b * om / d) * lam ** (-(J1 + 1) * b) / (1 - lam ** (-b))
    f = lambda n: mp.re(M_closed(mp.mpc(1, 2 * mp.pi * n / L), d, s))
    N = 400
    head = mp.fsum(f(n) for n in range(1, N + 1))
    A = mp.matrix([[mp.mpf(N) ** (b - 2), mp.mpf(N) ** (b - 3)],
                   [mp.mpf(N // 2) ** (b - 2), mp.mpf(N // 2) ** (b - 3)]])
    C1, C2 = mp.lu_solve(A, mp.matrix([f(N), f(N // 2)]))
    tail = C1 * mp.zeta(2 - b, N + 1) + C2 * mp.zeta(3 - b, N + 1)
    four = 2 / L * (head + tail)
    P(f"d={d} s={s} lam={lam}: phi(1) closed={mp.nstr(p1c,12)} subst-quad={mp.nstr(p1s,12)} plain-quad={mp.nstr(p1q,12)}; "
      f"Sigma(1) direct={mp.nstr(direct,12)} Fourier={mp.nstr(four,12)} rel.diff={mp.nstr(abs(direct-four)/abs(four),3)}")


# ---------------- (D')
def B_prod(z, b):
    hb = 2 / mp.pi * mp.gamma(1 - b) * mp.cos(mp.pi * b / 2)
    return -hb * mp.gamma(z) * mp.gamma(b - z) * mp.sin(mp.pi * (z - b / 2))


def B_int2(z, b):
    """int_0^inf u^{z-1}[k(1-u) + u^{-beta}] du, beta < Re z < 1 + beta, with the singularities removed:
    u = v^q on (0,1/2], q = 2/(Re z - beta); u = 1 -+ w^p, p = 1/(1-beta); u = 2 v^{-r} on [2,inf),
    r = 2/(beta + 1 - Re z), with k(1-u) + u^{-beta} = -u^{-beta} expm1(-beta log1p(-1/u)) for u > 1."""
    p = 1 / (1 - b)
    q = 2 / (mp.re(z) - b)
    r = 2 / (b + 1 - mp.re(z))

    def f0(v):
        if v == 0:
            return mp.mpf(0)
        u = v ** q
        return u ** (z - 1) * ((1 - u) ** (-b) + u ** (-b)) * q * v ** (q - 1)

    def fl(w):
        if w == 0:
            return mp.mpf(0)
        u = 1 - w ** p
        return u ** (z - 1) * (w ** (-p * b) + u ** (-b)) * p * w ** (p - 1)

    def fr(w):
        if w == 0:
            return mp.mpf(0)
        dl = w ** p
        return (1 + dl) ** (z - 1) * ((1 + dl) ** (-b) - w ** (-p * b)) * p * w ** (p - 1)

    def finf(v):
        if v == 0:
            return mp.mpf(0)
        u = 2 * v ** (-r)
        return u ** (z - 1) * (-u ** (-b) * mp.expm1(-b * mp.log1p(-1 / u))) * 2 * r * v ** (-r - 1)
    v0 = (mp.mpf(1) / 2) ** (1 / q)
    a = (mp.mpf(1) / 2) ** (1 / p)
    return (mp.quad(f0, [0, v0]) + mp.quad(fl, [0, a]) + mp.quad(fr, [0, 1]) + mp.quad(finf, [0, 1]))


P("## (D') Lemma 10.2: defining integral of B with the singularities removed; residue at beta at 40 digits")
for b in [mp.mpf('0.3'), mp.mpf('0.9')]:
    zs2 = [mp.mpc(b + 0.2, 1), mp.mpc(1 + b / 2 - 0.1, -0.5), mp.mpc(1 + b - 0.2, 0.3)]
    e2 = max(abs(B_int2(z, b) - B_prod(z, b)) / abs(B_prod(z, b)) for z in zs2)
    with mp.workdps(40):
        bb = mp.mpf(str(b))
        res = [(eps * B_prod(bb + eps, bb)) for eps in (mp.mpf('1e-6'), mp.mpf('1e-12'))]
    P(f"beta={b}: integral vs product rel.err={mp.nstr(e2,3)}; (z-beta)B(z)-1 at z=beta+1e-6: {mp.nstr(res[0]-1,3)}, "
      f"at z=beta+1e-12: {mp.nstr(res[1]-1,3)}")

with open(__file__.replace(".py", "_output.txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
