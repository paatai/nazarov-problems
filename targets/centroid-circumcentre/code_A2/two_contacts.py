# Curated by Paata Ivanisvili
"""Rigorous check (ball arithmetic, python-flint) of the inequality E_d(s) < 0, 0 < s < eps_d, for 3 <= d < 1000.

Notation of constructor_A2.md:  n = d-1, h = (d+1)c_d/d, eps = d(1-h), phi = arcsin s, c = cos phi,
h_+ = h - s/d, h_- = h + s/d.   sigma = s/eps.
 (i)   0 < sigma <= 1/2  : closed lower bound L(s) > 0 of D(s)/s^2                       [Section 4]
 (ii)  1/2 <= sigma <= S : values of E at sample points and the concavity estimate          [Section 5]
 (iii) S <= sigma <= 1   : closed estimate                                                  [Section 5]
Every comparison below is a comparison of balls: `x < 0` is True only if the whole ball is negative.
"""
import sys, time
from flint import arb, ctx

ctx.prec = 160
PI2 = arb.pi() / 2


def W(m):
    """int_{-pi/2}^{pi/2} cos^m t dt"""
    return arb.pi().sqrt() * (arb(m + 1) / 2).gamma() / (arb(m) / 2 + 1).gamma()


def C(m, a):
    """int_0^a cos^m t dt, |a| <= pi/2 (odd in a); a = PI2 means the exact end point."""
    if a is PI2:
        return W(m) / 2
    x, y = a.sin(), a.cos()                                               # all terms of the series are positive
    return x * y ** (m + 1) * (x * x).hypgeom_2f1(arb(1), arb(m + 2) / 2, arb(3) / 2)


def Xi(d, h):
    """nd * int_0^{a0} cos^{d-2}a (cos a - h) da - h^d, cos a0 = h; strictly decreasing in h."""
    a0 = h.acos()
    n = d - 1
    return n * d * (C(d - 1, a0) - h * C(d - 2, a0)) - h ** d


def enclose_h(d):
    lo, hi = 1 - arb("0.9") / d, arb(1) - arb(10) ** (-9)
    lo, hi = arb(lo.mid()), arb(hi.mid())
    assert Xi(d, lo) > 0 and Xi(d, hi) < 0
    for _ in range(110):
        m = arb(((lo + hi) / 2).mid())
        v = Xi(d, m)
        if v > 0:
            lo = m
        elif v < 0:
            hi = m
        else:
            break
    assert Xi(d, lo) > 0 and Xi(d, hi) < 0
    return lo.union(hi)


def L(d, h, s):
    """lower bound of D(s)/s^2 for d >= 3; s may be a ball that contains 0"""
    n = d - 1
    c = (1 - s * s).sqrt()
    hp, hm = h - s / d, h + s / d
    X = lambda z: (1 / (z * z) - 1).sqrt()
    X1, X2, r0 = X(hp), X(hm), X(h)
    T = s / c
    a, b = (1 - T * X1) ** (n - 1), (1 + T * X2) ** (n - 1)
    G = 4 * h / (d * hp ** 2 * hm ** 2 * (X1 + X2))                      # (X1-X2)/s
    # (b-a)/s >= (n-1)(X1+X2)/c * a_min, a_min = min of the derivative factor (1-T X1)^{n-2}
    ba = (n - 1) * (X1 / (1 + (n - 1) * T * X1) + X2) / c
    eta2 = c / h + X2 + s * X2 / h - s / (1 + c)                          # lower bound of eta_2/s
    assert eta2 > 0 and T * X1 < 1
    v1 = n * hp ** (d - 3) / (2 * d * h ** d * X1)
    v2 = arb(n) / (2 * d * h ** 3 * r0)
    return (-(n - 1) / c * G * (1 - T * X2) ** (n - 2) + ba * eta2
            + a * (-2 / (1 + c) + c * n / (d * h * h) + 2 * X2 / h - G) + a * v1 + b * v2
            + arb(2) / 3 * (n - 1) * (n - 2) / (c * c) * X2 ** 3 / r0)


def check_small(d, h, eps, cells=64):
    worst = None
    for k in range(cells):
        sg = arb(2 * k + 1) / (4 * cells) + arb(0, 1) / (4 * cells)       # [k,k+1]/(2 cells)
        val = L(d, h, sg * eps)
        if not val > 0:
            if cells < 5000:
                return check_small(d, h, eps, 4 * cells)
            return False, None
        lb = (val * eps * eps).lower()
        worst = lb if worst is None or lb < worst else worst
    return True, worst


def angles(d, h, s):
    phi = s.asin()
    hp, hm = h - s / d, h + s / d
    a1 = phi + hp.acos()
    if a1 > PI2:
        a1 = PI2
    elif not a1 < PI2:
        raise ValueError("a1 not separated from pi/2")
    psi2 = hm.acos()
    return phi, a1, psi2 - phi, psi2


def E(d, h, s):
    n = d - 1
    phi, a1, a2, psi2 = angles(d, h, s)
    c = (1 - s * s).sqrt()
    y1 = arb(0) if a1 is PI2 else a1.cos()
    y2 = a2.cos()
    q1 = y1 ** n * ((s / n + (a1 - phi).cos()) / d - h / n)
    q2 = y2 ** n * ((-s / n + (a2 + phi).cos()) / d - h / n)
    val = c * (C(d - 1, a1) + C(d - 1, a2)) + s * (y2 ** n - y1 ** n) / n - h * (C(d - 2, a1) + C(d - 2, a2)) + q1 + q2
    return val, phi, psi2


def check_end(d, h, eps, S):
    """(iii): for S <= sigma <= 1:  4 psi2 q cos^{n-1}(phi-psi2) < 2/(nd) (h + n s/d) cos^n(phi+psi1),
    q = (eps-s)/d = 1 - h_-, psi2 = 2 arcsin sqrt(q/2).  Monotone quantities are taken at the worse end of each cell."""
    n = d - 1
    if d == 3:                                                            # Lipschitz estimate on [S,1]
        val, phi, psi2 = E(d, h, arb((S * eps).lower()))
        gap = eps.asin() - phi
        return val + W(d - 2) * gap < 0 and gap < psi2
    m = 16
    for k in range(m):
        sl = (S + (1 - S) * arb(k) / m) * eps
        sr = (S + (1 - S) * arb(k + 1) / m) * eps
        q = (eps - sl) / d                                                # largest q
        psi2 = 2 * (q / 2).sqrt().asin()                                  # largest psi2
        phil, phir = sl.asin(), sr.asin()
        low = phil - psi2                                                 # smallest value of phi - psi2
        cmax = low.cos() if low > 0 else arb(1)
        a1 = phir + (h - sr / d).acos()                                   # largest phi + psi1
        if not a1 < PI2:
            return False
        if not 4 * psi2 * q * cmax ** (n - 1) < arb(2) / (n * d) * (h + n * sl / d) * a1.cos() ** n:
            return False
    return True


def check_middle(d, h, eps, S):
    """(ii): sample points s_0 = eps/2 < s_1 < ... >= S eps"""
    rho = W(d - 2)
    s = arb((eps / 2).lower())
    end = S * eps
    val, phi, psi2 = E(d, h, s)
    if not val < 0:
        return False, 0
    count = 1
    while not s > end:
        step = (arb("1.2") * (-val) / rho).sqrt()                         # step^2 rho/8 = 0.15 |E|
        step = arb(step.mid())
        ok = False
        for _ in range(40):
            s1 = arb(min((s + step).mid(), ((eps * arb("0.9999")).mid())))
            v1, p1, ps1 = E(d, h, s1)
            gap = p1 - phi
            m = max(val.upper(), v1.upper())
            if v1 < 0 and arb(m) + gap * gap * rho / 8 < 0 and gap < psi2 + ps1:
                ok = True
                break
            step = step / 2
        if not ok:
            return False, count
        s, val, phi, psi2 = s1, v1, p1, ps1
        count += 1
    return True, count


def main(lo, hi):
    t0 = time.time()
    allok = True
    worst_all = None
    total = 0
    for d in range(lo, hi):
        h = enclose_h(d)
        eps = d * (1 - h)
        ok1, w = check_small(d, h, eps)
        S = None
        for cand in ("0.8", "0.85", "0.9", "0.94", "0.96", "0.97", "0.985", "0.995"):
            try:
                if check_end(d, h, eps, arb(cand)):
                    S = arb(cand)
                    break
            except ValueError:
                pass
        ok2, cnt = check_middle(d, h, eps, S) if S is not None else (False, 0)
        total += cnt
        good = ok1 and ok2 and S is not None
        allok &= good
        if w is not None:
            worst_all = w if worst_all is None or w < worst_all else worst_all
        if not good or d < 12 or d % 100 == 0:
            print(d, "h", h.str(12), "eps", eps.str(8), "small", ok1, None if w is None else float(w), "S", S, "middle", ok2, cnt, flush=True)
    print("d from", lo, "to", hi - 1, ": ALL VERIFIED" if allok else ": FAILED",
          "; min of eps^2 L on (i) >=", None if worst_all is None else round(float(worst_all), 4), "; sample points", total,
          "; %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:]] or [3, 1000]
    main(*a)
