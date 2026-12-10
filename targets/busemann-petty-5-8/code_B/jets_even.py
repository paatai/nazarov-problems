"""Jet recursion at the pole and the equator for (BP5) bodies of revolution in R^n, n = 2k+2 (constructor_B.md, Section 3).

Germs (all even), as in the n = 4 check of the hostile audit (paper code/jet_recursion_check.py):
  equator support  H = sum E_j w^{2j}, w = cos(alpha);    equator radial  g = sum e_j z^{2j}, z = sin(elevation)
  pole support     H = sum P_j s^{2j}, s = sin(alpha);    pole radial     g = sum p_j y^{2j}, y = sin(psi)
  g = rho^{n-1}.  C' = beta_k R^{n-1} Z.
Relations (Prop. 1.2 / (0.1)):
  (i)_j   [s -> 0]   e_j * beta_{k,j} = C' [1/H_pole]_{2j},   beta_{k,j} = int_0^1 x^{2j}(1-x^2)^{k-1} dx = (k-1)!/(2 P_k(j))
  (ii)_m  [s -> 1]   (k-1)! [g_pole]_{2m} = 2 C' [P_k(delta) (1/H_eq)]_{2m},  delta = t d/dt, t = s^2 = 1 - w^2,
                     i.e. delta = -(1-q) d/dq on series in q = w^2.
Recursion: free (R, Z, E_1..E_{k-1}); (ii)_m determines E_{m+k}; (i)_j determines P_j.
Checks (exact rational arithmetic):
  (1) with E_1..E_{k-1} of the ellipse E_{R,Z}, the recursion reproduces all jets of E_{R,Z} up to order 2J;
  (2) every equation is affine in its new unknown with the predicted pivot:
        (ii)_m: d/dE_{m+k} = (-1)^k 2 C' (m+k)!/(m! R^2);   (i)_j: d/dP_j = C'/Z^2;
      and triangularity (the radial coefficient of order 2j does not depend on support coefficients of order > 2j);
  (3) with E_1 perturbed (k >= 2), the recursion runs to order 2J without inconsistency (every relation is used exactly
      once), producing a non-ellipse formal solution; its equatorial curvature radius r_e = R + 2 E_1 differs from Z^2/R;
  (4) negative controls: a wrong C' makes (i)_0 fail; perturbing a determined coefficient (P_m or E_{m+k}) of the
      ellipse makes the corresponding relation fail at exactly that order and not before.
Run: nice -n 10 python3 jets_even.py > jets_even.txt
"""
from fractions import Fraction as F
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 24  # series length (powers 0..N-1 of the angle variable)
J = (N - 2) // 2 - 1                                  # orders m checked


def mul(a, b):
    c = [F(0)] * N
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j in range(N - i):
            if b[j] != 0:
                c[i + j] += x * b[j]
    return c


def add(*ss):
    return [sum(t) for t in zip(*ss)]


def scal(k, a):
    return [k * x for x in a]


def inv(a):
    b = [F(0)] * N
    b[0] = 1 / a[0]
    for n in range(1, N):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0]
    return b


def powr(a, r, a0r):
    """a^r for a series with a[0] > 0; a0r = a[0]^r supplied exactly."""
    b = [F(0)] * N
    b[0] = a0r
    for n in range(1, N):
        b[n] = sum((r * k - (n - k)) * a[k] * b[n - k] for k in range(1, n + 1)) / (n * a[0])
    return b


def deriv(a):
    return [(i + 1) * a[i + 1] for i in range(N - 1)] + [F(0)]


def compose(a, b):
    assert b[0] == 0
    res = [F(0)] * N
    p = [F(1)] + [F(0)] * (N - 1)
    for k in range(N):
        if a[k] != 0:
            res = add(res, scal(a[k], p))
        p = mul(p, b)
    return res


def revert(a):
    x = [F(0), F(1)] + [F(0)] * (N - 2)
    b = [F(0), 1 / a[1]] + [F(0)] * (N - 2)
    for _ in range(N):
        err = add(compose(a, b), scal(-1, x))
        if all(e == 0 for e in err):
            break
        b = add(b, scal(-1 / a[1], err))
    return b


def fact(k):
    r = 1
    for i in range(2, k + 1):
        r *= i
    return r


SIN = [F(0)] * N
COS = [F(0)] * N
for kk in range(N):
    if kk % 2 == 1:
        SIN[kk] = F((-1) ** (kk // 2), fact(kk))
    else:
        COS[kk] = F((-1) ** (kk // 2), fact(kk))


def even_series(coefs):
    a = [F(0)] * N
    for j, c in enumerate(coefs):
        if 2 * j < N:
            a[2 * j] = F(c)
    return a


def radial_from_support(coefs, where, power):
    """support germ (even series in w = cos(alpha) at the equator, s = sin(alpha) at the pole) ->
    g = rho^power as an even series in z = sin(elevation) (equator) or y = sin(psi) (pole)."""
    h = compose(even_series(coefs), SIN)
    hp = deriv(h)
    Ya = add(mul(h, COS), scal(-1, mul(hp, SIN)))
    Yb = add(mul(h, SIN), mul(hp, COS))
    rho2 = add(mul(Ya, Ya), mul(Yb, Yb))
    r0 = F(coefs[0])
    rho = powr(rho2, F(1, 2), r0)
    tt = mul(Yb, inv(rho))
    ang = revert(tt)
    g = powr(rho2, F(power, 2), r0 ** power)
    return compose(g, ang)


def ellipse_support_eq(R, Z):  # sqrt(R^2 (1-w^2) + Z^2 w^2)
    a = [F(0)] * N
    a[0] = F(R) ** 2
    a[2] = F(Z) ** 2 - F(R) ** 2
    return powr(a, F(1, 2), F(R))


def ellipse_support_pole(R, Z):  # sqrt(Z^2 (1-s^2) + R^2 s^2)
    a = [F(0)] * N
    a[0] = F(Z) ** 2
    a[2] = F(R) ** 2 - F(Z) ** 2
    return powr(a, F(1, 2), F(Z))


def Pk_poly(k, x):
    r = F(1)
    for j in range(k):
        r *= (x + j + F(1, 2))
    return r


def beta_kj(k, j):
    return F(fact(k - 1)) / (2 * Pk_poly(k, F(j)))


def apply_delta_q(a):
    """a = even series in w (coefficients a[2j] of w^{2j} = q^j). delta = -(1-q) d/dq."""
    qc = [a[2 * j] for j in range(N // 2)]
    d = [(j + 1) * qc[j + 1] for j in range(len(qc) - 1)] + [F(0)]   # d/dq
    res = [-(d[j] - (d[j - 1] if j >= 1 else 0)) for j in range(len(qc))]  # -(1-q) d/dq
    out = [F(0)] * N
    for j, c in enumerate(res):
        out[2 * j] = c
    return out


def Pk_delta(k, a):
    acc = a
    for j in range(k):
        acc = add(apply_delta_q(acc), scal(j + F(1, 2), acc))
    return acc


def eq_ii(k, Ecoefs, gpole, Cp, m):
    """(ii)_m residual: (k-1)! [g_pole]_{2m} - 2C' [P_k(delta)(1/H_eq)]_{2m}."""
    rhs = Pk_delta(k, inv(even_series(Ecoefs)))
    return fact(k - 1) * gpole[2 * m] - 2 * Cp * rhs[2 * m]


def eq_i(k, geq, Pcoefs, Cp, j):
    """(i)_j residual: e_j beta_{k,j} - C' [1/H_pole]_{2j}."""
    return geq[2 * j] * beta_kj(k, j) - Cp * inv(even_series(Pcoefs))[2 * j]


def run(k, R, Z, Efree, label, out, ellE=None, ellP=None):
    n = 2 * k + 2
    Cp = beta_kj(k, 0) * R ** (n - 1) * Z
    E = [R] + list(Efree) + [F(0)] * (J + k)
    P = [Z] + [F(0)] * (J + k)
    ok_aff = True
    ok_piv = True
    Jmax = J
    # P_1..P_{k-1} from (i)_j using e_j (needs E_0..E_j only)
    for j in range(1, k):
        geq = radial_from_support(E[:j + 1], "eq", n - 1)
        d = [eq_i(k, geq, P[:j] + [F(c)], Cp, j) for c in (0, 1, 2)]
        ok_aff &= (d[2] - d[1]) == (d[1] - d[0])
        ok_piv &= (d[1] - d[0]) == Cp / Z ** 2
        P[j] = -d[0] / (d[1] - d[0])
    m = 0
    while m + k <= Jmax:
        gpole = radial_from_support(P[:m + 1], "pole", n - 1)
        c = [eq_ii(k, E[:m + k] + [F(v)], gpole, Cp, m) for v in (0, 1, 2)]
        ok_aff &= (c[2] - c[1]) == (c[1] - c[0])
        ok_piv &= (c[1] - c[0]) == (-1) ** k * 2 * Cp * F(fact(m + k), fact(m)) / R ** 2
        E[m + k] = -c[0] / (c[1] - c[0])
        j = m + k
        geq = radial_from_support(E[:j + 1], "eq", n - 1)
        d = [eq_i(k, geq, P[:j] + [F(v)], Cp, j) for v in (0, 1, 2)]
        ok_aff &= (d[2] - d[1]) == (d[1] - d[0])
        ok_piv &= (d[1] - d[0]) == Cp / Z ** 2
        P[j] = -d[0] / (d[1] - d[0])
        m += 1
    res = dict(E=E[:Jmax + 1], P=P[:Jmax + 1], aff=ok_aff, piv=ok_piv)
    if ellE is not None:
        res['matchE'] = all(E[i] == ellE[2 * i] for i in range(Jmax + 1))
        res['matchP'] = all(P[i] == ellP[2 * i] for i in range(Jmax + 1))
    out.append(f"  [{label}] affine in each new unknown: {ok_aff}; pivots as predicted: {ok_piv}")
    return res


def triangularity_check(k, R, Z, out):
    n = 2 * k + 2
    ok = True
    for (where, c0) in (("eq", R), ("pole", Z)):
        base = [c0, F(1, 3), F(-2, 7), F(5, 11), F(1, 13)]
        g1 = radial_from_support(base, where, n - 1)
        for mm in range(1, 4):
            pert = base[:mm + 1] + [F(3, 5), F(-4, 9)]
            g2 = radial_from_support(pert, where, n - 1)
            ok &= all(g1[2 * j] == g2[2 * j] for j in range(mm + 1))
    out.append(f"  triangularity (radial coefficient of order 2j independent of support coefficients of order > 2j): {ok}")


def main():
  out = []
  for k in (int(a) for a in (sys.argv[2:] if len(sys.argv) > 2 else ["1", "2", "3"])):
    n = 2 * k + 2
    out.append(f"n = {n} (k = {k}), series length N = {N}, orders checked m <= J = {J}")
    for (R, Z) in [(F(1), F(3, 5)), (F(2), F(7, 3)), (F(5, 4), F(5, 4))]:
        ellE = ellipse_support_eq(R, Z)
        ellP = ellipse_support_pole(R, Z)
        out.append(f" (R,Z) = ({R},{Z})")
        triangularity_check(k, R, Z, out)
        r = run(k, R, Z, [ellE[2 * i] for i in range(1, k)], "ellipse free data", out, ellE, ellP)
        out.append(f"  (1) recursion with ellipse free data reproduces E_{{R,Z}}: equator {r['matchE']}, pole {r['matchP']}"
                   f" (orders 0..{2 * J})")
        Cp = beta_kj(k, 0) * R ** (n - 1) * Z
        # negative control: wrong C'
        geq0 = radial_from_support([R], "eq", n - 1)
        out.append(f"  (4a) (i)_0 residual with C' -> 11/10 C': {geq0[0] * beta_kj(k, 0) - F(11, 10) * Cp / Z}")
        # negative control: perturb one determined coefficient of the ellipse and find the first failing relation
        for which in ("P2", "E%d" % (k + 1)):
            Ep = [ellE[2 * i] for i in range(J + 1)]
            Pp = [ellP[2 * i] for i in range(J + 1)]
            if which == "P2":
                Pp[2] += F(1, 100)
            else:
                Ep[k + 1] += F(1, 100)
            first = None
            for mm in range(0, J - k + 1):
                gpole = radial_from_support(Pp[:mm + 1], "pole", n - 1)
                if eq_ii(k, Ep[:mm + k + 1], gpole, Cp, mm) != 0:
                    first = first or f"(ii)_{mm}"
                    break
            for jj in range(0, J + 1):
                geq = radial_from_support(Ep[:jj + 1], "eq", n - 1)
                if eq_i(k, geq, Pp[:jj + 1], Cp, jj) != 0:
                    first = (first + ", " if first else "") + f"(i)_{jj}"
                    break
            out.append(f"  (4b) ellipse with {which} += 1/100: first failing relations: {first}")
        if k >= 2:
            Ef = [ellE[2 * i] for i in range(1, k)]
            Ef[0] += F(1, 10)
            r2 = run(k, R, Z, Ef, "E_1 perturbed by 1/10", out)
            re = R + 2 * r2['E'][1]
            out.append(f"  (3) E_1 -> E_1 + 1/10: recursion consistent to order {2 * J}; r_e = R + 2E_1 = {re}"
                       f" vs Z^2/R = {Z ** 2 / R}; differs from ellipse jets: "
                       f"{any(r2['E'][i] != ellE[2 * i] for i in range(J + 1))}")
            out.append(f"      first equator support coefficients E_0..E_{min(J, k + 2)}: "
                       f"{[str(x) for x in r2['E'][:min(J, k + 2) + 1]]}")
            out.append(f"      ellipse:                                       "
                       f"{[str(ellE[2 * i]) for i in range(min(J, k + 2) + 1)]}")
    print("\n".join(out))
    sys.stdout.flush()
    out = []


if __name__ == "__main__":
    main()
