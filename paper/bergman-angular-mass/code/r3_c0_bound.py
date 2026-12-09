"""R3: rigorous (Arb) certificate for  C0 <= 3 (1+alpha)  at specific alpha in (0,1).

For f in L^1_a with Im f(0) = 0 and u = Re f:  f(z) = int_D (2 K_alpha(z,w) - 1) u(w) dA_alpha(w),
K_alpha(z,w) = (1 - z conj w)^{-2-alpha},  dA_alpha = (alpha+1)(1-|w|^2)^alpha dA/pi.  Triangle inequality in the kernel
and the exact column norm of K_alpha give  C0 <= (1+alpha) * sup_{0<=x<1} h(x),
    h(x) = 2 G(x) + (1-x)^alpha,      G(x) = 2F1(1-alpha/2, 1-alpha/2; 2; x)   (nonnegative Taylor coefficients).
h(0) = 3.  We certify h(x) <= 3 on [0,1) by:
  (a) [0, x0]:  G(x)-1 <= x (G(x0)-1)/x0  and  (1-x)^alpha <= 1 - alpha x  (concavity, 0<alpha<=1),
                so h(x) <= 3 - x (alpha - 2 (G(x0)-1)/x0) <= 3  once  2 (G(x0)-1) <= alpha x0;
  (b) [x0, x1]: on each piece [a,b]:  h(x) <= 2 G(b) + (1-a)^alpha  (monotonicity), check < 3;
  (c) [x1, 1):  h(x) <= 2 G(1) + (1-x1)^alpha,  G(1) = Gamma(alpha)/Gamma(1+alpha/2)^2 (Gauss), check < 3.
Run:  nice -n 10 python3 r3_c0_bound.py > r3_c0_bound.txt
"""
from flint import arb, fmpq, ctx

ctx.prec = 128


def G(al, x):
    return x.hypgeom_2f1(1 - al / 2, 1 - al / 2, arb(2))


def G1(al):
    return al.gamma() / ((1 + al / 2).gamma()) ** 2


def certify(al_q, x0_q, one_minus_x1_q, npieces):
    al = arb(al_q)
    out = {}
    # (c)
    om1 = arb(one_minus_x1_q)
    c_bound = 2 * G1(al) + om1 ** al
    out["2G(1)"] = 2 * G1(al)
    out["(c) bound on [x1,1)"] = c_bound
    ok_c = bool(c_bound < 3)
    # (a)
    x0 = arb(x0_q)
    slope = al - 2 * (G(al, x0) - 1) / x0
    out["(a) slope alpha - 2(G(x0)-1)/x0"] = slope
    ok_a = bool(slope >= 0)
    # (b): geometric partition of [x0, x1] in the variable t = 1-x, from t0 = 1-x0 down to t1 = 1-x1
    t0 = fmpq(1) - x0_q
    t1 = one_minus_x1_q
    # t_k = t0 * q^k, q = (t1/t0)^(1/npieces);  endpoints t_k are computed as balls (they contain the exact reals)
    tq0, tq1 = arb(t0), arb(t1)
    ratio = (tq1 / tq0) ** (arb(1) / npieces)
    worst = None
    ok_b = True
    t_prev = tq0
    for k in range(1, npieces + 1):
        t_next = tq1 if k == npieces else tq0 * ratio ** k
        # piece x in [a,b] = [1 - t_prev, 1 - t_next]
        b_ball = 1 - t_next
        bound = 2 * G(al, b_ball) + t_prev ** al
        ub = arb(bound.upper())
        if worst is None or ub > worst:
            worst = ub
        if not (bound < 3):
            ok_b = False
        t_prev = t_next
    out["(b) max piece bound on [x0,x1]"] = worst
    return ok_a, ok_b, ok_c, out


def main():
    print("== R3: certificate  sup_{[0,1)} (2G(x) + (1-x)^alpha) = 3  ==")
    cases = [
        (fmpq(786, 1000), fmpq(90, 100), fmpq(5, 10000), 4000),
        (fmpq(79, 100), fmpq(90, 100), fmpq(4, 1000), 2000),
        (fmpq(87, 100), fmpq(90, 100), fmpq(1, 1000), 2000),
    ]
    for al_q, x0_q, om1_q, n in cases:
        ok_a, ok_b, ok_c, out = certify(al_q, x0_q, om1_q, n)
        print("\nalpha = %s, x0 = %s, 1-x1 = %s, pieces = %d" % (al_q, x0_q, om1_q, n))
        for k, v in out.items():
            print("   %-36s %s" % (k, v.str(10)))
        print("   certified (a) %s  (b) %s  (c) %s" % (ok_a, ok_b, ok_c))
        if ok_a and ok_b and ok_c:
            bound = 3 * (1 + arb(al_q))
            print("   ==> C0 <= 3(1+alpha) =", bound.str(10))

    # non-rigorous: optimal alpha for this method, root of 2 G_alpha(1) = 3
    print("\nNon-rigorous: root alpha_c of 2*Gamma(a)/Gamma(1+a/2)^2 = 3 (bisection on Arb values):")
    lo, hi = arb(fmpq(78, 100)), arb(fmpq(79, 100))
    for _ in range(60):
        mid = (lo + hi) / 2
        if 2 * G1(mid) > 3:
            lo = mid
        else:
            hi = mid
    print("   alpha_c ~", lo.str(12), "  3(1+alpha_c) ~", (3 * (1 + lo)).str(12))
    for aq in [fmpq(785, 1000), fmpq(7855, 10000)]:
        print("   2G(1) at alpha=%s: %s" % (aq, (2 * G1(arb(aq))).str(10)))


if __name__ == "__main__":
    main()
