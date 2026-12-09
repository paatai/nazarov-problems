"""Blind reconstruction B -- numerical checks for R4 (and a consistency test of R3).

Paper numbering: R4 = Lemma lem:geometric and Theorem L(ii); R3 = Theorem K (via Theorem L(iii)).

nu = sum_{q in lambda^Z} q^kappa delta_q.  Field differences (absolutely convergent):
    Delta(p) = W(p) - W(1) = sum_q q^kappa [k(p-q) - k(1-q)]      (k(0) = 0).
For q >= lambda^{m0} > 4 max(p,1) the terms are summed exactly:
    sum_{m>=m0} q^kappa[(q-1)^{-b} - (q-p)^{-b}] = sum_{n>=1} (b)_n/n! (1-p^n) lambda^{m0(kappa-b-n)}/(1-lambda^{kappa-b-n}).
D(kappa) = Delta(lambda).  Claims checked:
  * D(beta) = 1, D -> -oo as kappa -> 1+beta, a root kappa* in (beta, 1+beta);
  * at kappa*, Delta(lambda^{-i}) = 0 for i = -6..10 (field constant on the atoms);
  * R3 consistency: D(kappa) > 0 on (beta/2, beta]  (no reflectionless member with kappa < beta).
"""
import mpmath as mp

mp.mp.dps = 30


def k(x, b):
    if x > 0:
        return x ** (-b)
    if x < 0:
        return -((-x) ** (-b))
    return mp.mpf(0)


def Delta(p, lam, kap, b):
    lam = mp.mpf(lam); p = mp.mpf(p)
    eps = mp.mpf(10) ** (-mp.mp.dps - 2)
    m0 = 2
    while lam ** (m0 - 1) < 4 * max(p, 1):
        m0 += 1
    m1 = int(mp.floor(mp.log(min(p, 1) / 4) / mp.log(lam)))      # lam^{m1} <= min(p,1)/4
    s = mp.mpf(0)
    # atoms q = lam^m, m1 < m < m0, summed directly
    for m in range(m1 + 1, m0):
        q = lam ** m
        s += q ** kap * (k(p - q, b) - k(1 - q, b))
    # exact tail m >= m0:  q^kap[(q-1)^{-b} - (q-p)^{-b}] = sum_n (b)_n/n! (1-p^n) q^{kap-b-n}
    for n in range(1, 4000):
        e = kap - b - n
        term = mp.rf(b, n) / mp.factorial(n) * (1 - p ** n) * lam ** (m0 * e) / (1 - lam ** e)
        s += term
        if abs(term) < eps:
            break
    # exact tail m <= m1:  q^kap[(p-q)^{-b} - (1-q)^{-b}] = sum_{n>=0} (b)_n/n! (p^{-b-n} - 1) q^{kap+n}
    for n in range(0, 4000):
        e = kap + n
        term = mp.rf(b, n) / mp.factorial(n) * (p ** (-b - n) - 1) * lam ** (m1 * e) / (1 - lam ** (-e))
        s += term
        if n > 0 and abs(term) < eps:
            break
    return s


def D(kap, lam, b):
    return Delta(lam, lam, kap, b)


def main():
    for b in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        for lam in [mp.mpf('1.25'), mp.mpf(2), mp.mpf(5), mp.mpf(30)]:
            Db = D(b, lam, b)
            # scan (beta, 1+beta) for sign changes
            grid = [b + (1 - mp.mpf('1e-6')) * mp.mpf(i) / 100 for i in range(1, 101)]
            vals = [D(x, lam, b) for x in grid]
            changes = [i for i in range(len(vals) - 1) if vals[i] * vals[i + 1] < 0]
            i0 = changes[0]
            kstar = mp.findroot(lambda x: D(x, lam, b), (grid[i0], grid[i0 + 1]), solver='anderson')
            dev = max(abs(Delta(lam ** (-i), lam, kstar, b)) for i in range(-6, 11))
            # R3 consistency on (beta/2, beta]
            low = [b / 2 + (b / 2) * mp.mpf(i) / 40 for i in range(1, 41)]
            dlow = [D(x, lam, b) for x in low]
            print(f"beta={mp.nstr(b,2)} lambda={mp.nstr(lam,4)}: D(beta)={mp.nstr(Db,25)}  "
                  f"sign changes on grid: {len(changes)}  kappa*={mp.nstr(kstar,18)}  "
                  f"max_i|W(lam^-i)-W(1)|={mp.nstr(dev,3)}  min D on (b/2,b]={mp.nstr(min(dlow),6)}  "
                  f"D near 1+b: {mp.nstr(vals[-1],6)}")


def low_scan():
    """D(kappa) = W(lambda) - W(1) for small kappa: D > 0 on (beta/2, beta], D(beta/2) = 0 up to rounding."""
    old = mp.mp.dps
    mp.mp.dps = 25
    print("=== D(kappa) for kappa = beta * f, f in {0.02, 0.1, 0.25, 0.5, 0.5001, 0.6, 0.75, 0.9, 1} ===")
    for b in [mp.mpf('0.3'), mp.mpf('0.8')]:
        for lam in [mp.mpf('1.25'), mp.mpf(2), mp.mpf(30)]:
            ks = [b * f for f in [mp.mpf(x) for x in ['0.02', '0.1', '0.25', '0.5', '0.5001', '0.6', '0.75', '0.9', '1']]]
            print(mp.nstr(b, 2), mp.nstr(lam, 3), [(mp.nstr(kk / b, 4), mp.nstr(D(kk, lam, b), 6)) for kk in ks])
    mp.mp.dps = old


def limit_scan():
    """kappa*(lambda) for lambda -> 1+ (continuum limit: expected limit 1 + beta/2)."""
    old = mp.mp.dps
    mp.mp.dps = 25
    print("=== kappa*(lambda) for lambda = 1.1, 1.05, 1.02 ===")
    for b in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        out = []
        for lam in ['1.1', '1.05', '1.02']:
            lam = mp.mpf(lam)
            ks = mp.findroot(lambda x: D(x, lam, b), (1 + b / 2 - mp.mpf('0.05'), 1 + b / 2 + mp.mpf('0.05')),
                             solver='anderson')
            out.append((mp.nstr(lam, 4), mp.nstr(ks, 10)))
        print("beta =", mp.nstr(b, 2), " 1+beta/2 =", mp.nstr(1 + b / 2, 4), " kappa*:", out)
    mp.mp.dps = old


if __name__ == "__main__":
    main()
    low_scan()
    limit_scan()
