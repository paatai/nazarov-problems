"""R1 checks: p1(x,y) = 1/2 (x/y)^{mu/2} e^{-(x+y)/2} I_mu(sqrt(xy)).
(F2a) p1 <= 1/(2 sqrt(2 pi mu)); (F2b) sqrt(y) p1 <= 1/(2 sqrt(e)).
Also: exact sup p1 = mu^mu e^{-mu}/(2 Gamma(mu+1)); mixture identity; total mass = P(G_mu <= x/2)."""
import mpmath as mp

mp.mp.dps = 30


def p1(x, y, mu):
    x, y, mu = mp.mpf(x), mp.mpf(y), mp.mpf(mu)
    z = mp.sqrt(x * y)
    # e^{-(x+y)/2} I_mu(z) computed stably via besseli with scaling
    return mp.mpf(1) / 2 * (x / y) ** (mu / 2) * mp.e ** (-(x + y) / 2) * mp.besseli(mu, z, maxterms=10**6)


def p1_mix(x, y, mu, K=400):
    x, y, mu = mp.mpf(x), mp.mpf(y), mp.mpf(mu)
    s = mp.mpf(0)
    for k in range(K):
        s += mp.e ** (-x / 2) * (x / 2) ** (k + mu) / mp.gamma(k + mu + 1) * mp.mpf(1) / 2 * mp.e ** (-y / 2) * (y / 2) ** k / mp.factorial(k)
    return s


def main():
    print("mixture identity check:")
    for (x, y, mu) in [(3, 2, 12.5), (30, 5, 12.5), (0.5, 7, 0.3), (250, 40, 125)]:
        a, b = p1(x, y, mu), p1_mix(x, y, mu, K=600)
        print(f"  x={x} y={y} mu={mu}: p1={mp.nstr(a,12)} mix={mp.nstr(b,12)}")
    print("total mass vs P(G_mu<=x/2):")
    for (x, mu) in [(20, 12.5), (40, 12.5), (3, 0.7)]:
        tot = mp.quad(lambda y: p1(x, y, mu), [0, 1, 10, 50, 200, mp.inf])
        print(f"  x={x} mu={mu}: int p1 dy={mp.nstr(tot,12)}  gammainc={mp.nstr(mp.gammainc(mu,0,mp.mpf(x)/2,regularized=True),12)}")
    print("(F2a): sup_{x,y} p1 * 2 sqrt(2 pi mu) (grid max) and exact formula ratio")
    for mu in [0.05, 0.5, 1, 3, 12.5, 125, 1250]:
        exact = mp.mpf(mu) ** mu * mp.e ** (-mu) / (2 * mp.gamma(mu + 1))
        bound = 1 / (2 * mp.sqrt(2 * mp.pi * mu))
        # grid search
        best = mp.mpf(0)
        for i in range(-30, 31):
            x = 2 * mu * mp.e ** (mp.mpf(i) / 10) if mu > 0.2 else mp.e ** (mp.mpf(i) / 5)
            for j in range(-40, 21):
                y = mp.e ** (mp.mpf(j) / 4) * max(1, mu) / 50
                v = p1(x, y, mu)
                if v > best:
                    best = v
        print(f"  mu={mu}: grid sup/bound={mp.nstr(best/bound,8)}  exact sup/bound={mp.nstr(exact/bound,8)}  grid<=exact: {best <= exact*(1+mp.mpf('1e-20'))}")
    print("(F2b): sup sqrt(y) p1 * 2 sqrt(e) (grid)")
    for mu in [0.001, 0.05, 0.5, 1, 3, 12.5, 125, 1250]:
        best = mp.mpf(0)
        arg = None
        for i in range(-40, 31):
            x = mp.e ** (mp.mpf(i) / 6) * max(mu, 1)
            for j in range(-30, 31):
                y = mp.e ** (mp.mpf(j) / 6) * max(mu, 1)
                v = mp.sqrt(y) * p1(x, y, mu)
                if v > best:
                    best, arg = v, (x, y)
        print(f"  mu={mu}: sup sqrt(y)p1 ~ {mp.nstr(best,8)}  ratio to 1/(2sqrt e)={mp.nstr(best*2*mp.sqrt(mp.e),8)} at x={mp.nstr(arg[0],5)}, y={mp.nstr(arg[1],5)}")


if __name__ == "__main__":
    main()
