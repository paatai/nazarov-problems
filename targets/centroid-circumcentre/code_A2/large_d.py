# Curated by Paata Ivanisvili
"""Ball arithmetic (python-flint) for the last inequality of Section 6 of constructor_A2.md (d >= 1000).

F(sigma,K,kappa,t1,t2) = -3.006 kappa/(x1+x2) e^{-w x2} + 0.4985 (1-0.1051 sigma)(x1+2)/(1+x1)^2 e^{-w x1}
                         + 0.9992 (1+x2/2)/(1+x2)^2 e^{w x2} + 1.498 K kappa^2 x2^3 ,
w = 1.5 K kappa sigma,  x1 = sqrt(1+sigma)(1+t1),  x2 = sqrt(1-sigma)(1+t2).
Claim: F > 0 for sigma in [0,3/4], K in [0.895,1.0002], kappa in [0.9987,1.0057], |t1|,|t2| <= 2.1e-4.
"""
from flint import arb, ctx

ctx.prec = 80


def ball(a, b):
    return arb(a).union(arb(b))


def F(sg, K, ka, t):
    w = arb("1.5") * K * ka * sg
    x1, x2 = (1 + sg).sqrt() * (1 + t), (1 - sg).sqrt() * (1 + t)
    return (-arb("3.006") * ka / (x1 + x2) * (-w * x2).exp()
            + arb("0.4985") * (1 - arb("0.1051") * sg) * (x1 + 2) / (1 + x1) ** 2 * (-w * x1).exp()
            + arb("0.9992") * (1 + x2 / 2) / (1 + x2) ** 2 * (w * x2).exp()
            + arb("1.498") * K * ka * ka * x2 ** 3)


def main():
    kappa = ball("0.9987", "1.0057")
    t = ball("-0.00021", "0.00021")
    N, M = 300, 40
    worst = None
    for i in range(N):
        sg = ball(arb(3 * i) / (4 * N), arb(3 * (i + 1)) / (4 * N))
        for j in range(M):
            K = ball(arb("0.895") + (arb("1.0002") - arb("0.895")) * j / M, arb("0.895") + (arb("1.0002") - arb("0.895")) * (j + 1) / M)
            v = F(sg, K, kappa, t)
            assert v > 0, (i, j, v)
            lo = float(v.lower())
            worst = lo if worst is None else min(worst, lo)
    print("F > 0 verified on [0,3/4] x [0.895,1.0002];  F >= %.4f" % worst)
    # part (b), sigma in [3/4,1]:  1.0002 x2^3 cosh(w x2) < 0.9873 (1-0.105(1+sigma)) e^{-w x1}
    K = ball("0.895", "1.0002")
    N = 400
    worst = None
    for i in range(N):
        sg = ball(arb(3) / 4 + arb(i) / (4 * N), arb(3) / 4 + arb(i + 1) / (4 * N))
        x2 = arb((1 - sg).upper()).sqrt() * (1 + arb("0.00021"))          # largest x2: the left side increases with x2
        x1 = (1 + sg).sqrt() * (1 + t)
        w = arb("1.5") * arb("1.0002") * kappa * sg                       # K = 1.0002 is the worst case (both sides monotone in K)
        diff = arb("0.9873") * (1 - arb("0.105") * (1 + sg)) * (-w * x1).exp() - arb("1.0002") * x2 ** 3 * (w * x2).cosh()
        assert diff > 0, (i, diff)
        worst = float(diff.lower()) if worst is None else min(worst, float(diff.lower()))
    print("part (b) verified on [3/4,1];  difference >= %.4f" % worst)


if __name__ == "__main__":
    main()
