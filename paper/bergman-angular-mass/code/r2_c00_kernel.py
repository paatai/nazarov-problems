"""R2: rigorous (Arb ball arithmetic) evaluation of the kernel-norm bound

    C00 <= g(alpha) := 2 (alpha+1) Gamma(alpha) / Gamma(1+alpha/2)^2 ,   alpha > 0,

where (1+alpha) * Gamma(alpha)/Gamma(1+alpha/2)^2 is the exact value of
    sup_w (alpha+1)(1-|w|^2)^alpha * int_D |1 - z conj(w)|^{-2-alpha} dA(z)/pi
(Euler transformation + Gauss summation; see blind_reconstruction_A.md, R2).

Outputs: enclosures of g(1) and 16/pi, g(1.14), and a two-sided enclosure of inf_{alpha>0} g(alpha).
Run:  nice -n 10 python3 r2_c00_kernel.py > r2_c00_kernel.txt
"""
from flint import arb, fmpq, ctx

ctx.prec = 160


def g(al):
    return 2 * (al + 1) * al.gamma() / ((1 + al / 2).gamma()) ** 2


def dlog_g(al):
    # (log g)'(alpha) = 1/(alpha+1) + psi(alpha) - psi(1+alpha/2)
    return 1 / (al + 1) + al.digamma() - (1 + al / 2).digamma()


def ball(lo, hi):
    """arb ball containing the balls lo and hi, hence the real interval between them."""
    return lo.union(hi)


def main():
    print("== R2 constants ==")
    one = arb(1)
    print("g(1)           =", g(one))
    print("16/pi          =", 16 / arb.pi())
    print("g(1) - 16/pi   =", g(one) - 16 / arb.pi(), "(contains 0; exact identity Gamma(3/2)^2 = pi/4)")

    a114 = arb(fmpq(114, 100))
    g114 = g(a114)
    print("g(1.14)        =", g114)
    print("g(1.14) < 5.0543 certified:", bool(g114 < arb(fmpq(50543, 10000))))

    a_opt = arb(fmpq(1140780061, 10 ** 9))
    g_opt = g(a_opt)
    print("g(1.140780061) =", g_opt, " (upper bound for C00 from the best alpha found)")
    print("(log g)'(1.140780061) =", dlog_g(a_opt))

    # ---- rigorous lower bound for inf_{alpha>0} g(alpha) ----
    # (i)  0 < alpha <= 0.45:  Gamma(1+alpha/2) <= 1 and Gamma(alpha) = Gamma(1+alpha)/alpha >= m0/alpha,
    #      with m0 = min_{t>0} Gamma(t) > 0.8856, so g(alpha) >= 2*0.8856*(1+1/alpha) >= 2*0.8856*(1+1/0.45).
    m0_check = arb(fmpq(14616321, 10 ** 7)).gamma()   # Gamma near its minimiser 1.4616321...
    print("\nGamma(1.4616321) =", m0_check, " (min of Gamma on (0,inf) is 0.8856031944...)")
    low_small = 2 * arb(fmpq(8856, 10000)) * (1 + 1 / arb(fmpq(45, 100)))
    print("lower bound of g on (0,0.45]:", low_small)
    # (ii) alpha >= 2.45: g(alpha+2)/g(alpha) = 4 alpha (alpha+3)/(alpha+2)^2 >= 1 for alpha >= 0.4305...,
    #      so inf_{alpha >= 0.45} g = inf_{[0.45, 2.45]} g.
    al = arb(fmpq(45, 100))
    print("ratio g(a+2)/g(a) at a=0.45 (formula 4a(a+3)/(a+2)^2):", 4 * al * (al + 3) / (al + 2) ** 2,
          " vs direct:", g(al + 2) / g(al))
    # (iii) [0.45, 2.45]: mean-value form on subintervals I=[m-r, m+r]:
    #      g(alpha) >= g(m) - r * sup_I |g'|, with g' = g * (log g)' enclosed on the ball I.
    lo_total = None
    stack = [(arb(fmpq(45, 100)), arb(fmpq(245, 100)))]
    n_eval = 0
    target = g_opt - arb(fmpq(1, 10 ** 7))
    while stack:
        lo, hi = stack.pop()
        m = (lo + hi) / 2
        r = (hi - lo) / 2
        I = ball(lo, hi)
        gp = g(I) * dlog_g(I)
        lb = g(m) - r * abs(gp).upper()
        n_eval += 1
        lbv = arb(lb.lower())
        if lbv > target or r < arb(fmpq(1, 10 ** 9)):
            lo_total = lbv if lo_total is None else (lbv if lbv < lo_total else lo_total)
        else:
            stack.append((lo, m))
            stack.append((m, hi))
    print("\nsubintervals evaluated on [0.45,2.45]:", n_eval)
    print("certified: inf_{[0.45,2.45]} g >=", lo_total.str(12, radius=False))
    print("certified: inf_{alpha>0} g(alpha) lies in [%s, %s]" % (lo_total.str(12, radius=False),
                                                              arb(g_opt.upper()).str(12, radius=False)))


if __name__ == "__main__":
    main()
