"""R3 (stronger form): exact column norm of the kernel 2K_alpha - 1, certified with Arb, giving C0 <= g(alpha).

Phi(x) := (1-x)^alpha * int_D |2(1 - z s)^{-2-alpha} - 1| dA(z)/pi ,  s = sqrt(x)   (column norm, |w| = s),
C0 <= (1+alpha) sup_{0<=x<1} Phi(x).   Lower bound: Phi(x) >= 2G(x) - (1-x)^alpha -> 2G(1), so sup Phi >= 2G(1).
Upper bounds used:
 (I)  weighted Cauchy-Schwarz with weight |1 - z s|^beta (beta real):
        Phi(x) <= B(x) := (1-x)^alpha sqrt( F(b/2,b/2) * [4 F(c,c) - 4 F(c,-b/2) + F(-b/2,-b/2)] ),
        F(p,q) := 2F1(p,q;2;x),  c := 2 + alpha - beta/2.     Certified B < 2G(1) on [0, x2] (Arb ball evaluation).
 (II) crude: Phi(x) <= h(x) = 2G(x) + (1-x)^alpha,  G = 2F1(1-alpha/2,1-alpha/2;2;.),  and for alpha >= 1 and x >= x2:
        G(1) - G(x) >= (1-x) G'(x),  so h(x) <= 2G(1) as soon as (1-x2)^(alpha-1) <= 2 G'(x2)
        (LHS decreasing, G' increasing),  G'(x) = ((1-alpha/2)^2/2) 2F1(2-alpha/2, 2-alpha/2; 3; x).
Hence sup Phi = 2G(1) exactly and C0 <= 2(1+alpha) G(1) = g(alpha).
Run:  nice -n 10 python3 r3_c0_exact_kernel.py > r3_c0_exact_kernel.out
"""
from flint import arb, fmpq, ctx

ctx.prec = 128


def F(p, q, c, x):
    return x.hypgeom_2f1(p, q, c)


def G1(al):
    return al.gamma() / ((1 + al / 2).gamma()) ** 2


def B(al, be, x):
    two = arb(2)
    A = F(be / 2, be / 2, two, x)
    cc = 2 + al - be / 2
    T = 4 * F(cc, cc, two, x) - 4 * F(cc, -be / 2, two, x) + F(-be / 2, -be / 2, two, x)
    return (1 - x) ** al * (A * T).sqrt()


def certify(al_q, be_q, x2_q, npieces):
    al, be, x2 = arb(al_q), arb(be_q), arb(x2_q)
    target = 2 * G1(al)
    # (I) on [0, x2], uniform pieces [k x2/n, (k+1) x2/n] as balls
    worst = None
    okI = True
    for k in range(npieces):
        lo = x2 * k / npieces
        hi = x2 * (k + 1) / npieces
        xb = lo.union(hi)
        v = B(al, be, xb)
        if not (v < target):
            okI = False
        ub = arb(v.upper())
        if worst is None or ub > worst:
            worst = ub
    # (II) on [x2, 1)
    Gp = (1 - al / 2) ** 2 / 2 * F(2 - al / 2, 2 - al / 2, arb(3), x2)
    lhs = (1 - x2) ** (al - 1)
    okII = bool(lhs <= 2 * Gp) and bool(al >= 1)
    return okI, okII, target, worst, lhs, 2 * Gp


def g(al):
    return 2 * (al + 1) * al.gamma() / ((1 + al / 2).gamma()) ** 2


def main():
    print("== R3 (strong form): sup_x Phi_alpha(x) = 2 G_alpha(1), hence C0 <= g(alpha) ==")
    # beta = 2 + alpha exactly is avoided: then 2F1(c, -beta/2; 2; x) has c - beta/2 = 0 and Arb's 1-x
    # transformation sits on a Gamma pole (infinite balls).  Any real beta is admissible in Cauchy-Schwarz.
    cases = [
        (fmpq(114, 100), fmpq(31, 10), fmpq(95, 100), 4000),
        (fmpq(1140780061, 10 ** 9), fmpq(31, 10), fmpq(95, 100), 4000),
        (fmpq(1), fmpq(29, 10), fmpq(95, 100), 4000),
    ]
    for al_q, be_q, x2_q, n in cases:
        okI, okII, target, worst, lhs, rhs = certify(al_q, be_q, x2_q, n)
        print("\nalpha = %s, beta = %s, x2 = %s, pieces = %d" % (al_q, be_q, x2_q, n))
        print("   target 2G(1)                        ", target.str(12))
        print("   (I)  max of B over pieces of [0,x2]  ", worst.str(12), "  certified < target:", okI)
        print("   (II) (1-x2)^(alpha-1) =", lhs.str(10), " <= 2G'(x2) =", rhs.str(10), " certified:", okII)
        if okI and okII:
            print("   ==> C0 <= g(alpha) =", g(arb(al_q)).str(15))
            print("   ==> C0 < 5.0543 :", bool(g(arb(al_q)) < arb(fmpq(50543, 10000))))


if __name__ == "__main__":
    main()
