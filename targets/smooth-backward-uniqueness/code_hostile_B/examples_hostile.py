"""Hostile checks of Sections 4-6 of constructor_B.md (evidence only).

(1) Lemma 4.3: d^n/ds^n f(t1 + e^s) = sum_l S(n,l) e^{ls} f^{(l)}(t1 + e^s)  (sympy, n <= 7, generic f);
    l! S(n,l) <= l^n and sum_l l! S(n,l) c^l <= n e^n n! max(1,c)^n  (exact integers, n <= 80).
(2) Example 6.2 (M#): closed-form log M#_k; claims (b), (d), (e), (g) for n = 1..5; derivation-closedness ratio.
(3) Lemma 6.4 illustration: the smallest mu with mu_0 = mu_1 = 1, mu_k >= m_k, mu_a mu_b <= mu_{a+b} (kappa = 1),
    computed for k <= 1200; mu_k^{1/k} against the lower bound (k_n/(4e))^{1/4} for k >= 2 k_n.
(4) Denjoy sequences m^(p)_k = prod_{i<=p} log_i(k + c_i)^k: second differences of log m for k <= 60 (mpmath, 50 digits),
    the ratio bound of (E2)-(E3) item 2 for k <= 3000, Lambda for p = 1; sharpness family beta = 1.5.
(5) Proposition 5.1 on test sequences: log(G_k^k / tilde m_k) <= (1 + 1/log 2) k log D on a finite range.
"""
import math
import random

import mpmath as mp
import sympy as sp


def stirling2(n, l, memo={}):
    if (n, l) in memo:
        return memo[(n, l)]
    if n == 0 and l == 0:
        v = 1
    elif n == 0 or l == 0 or l > n:
        v = 0
    else:
        v = l * stirling2(n - 1, l) + stirling2(n - 1, l - 1)
    memo[(n, l)] = v
    return v


def part1():
    s, t1 = sp.symbols("s t1", positive=True)
    f = sp.Function("f")
    ok = True
    for n in range(1, 8):
        lhs = sp.diff(f(t1 + sp.exp(s)), s, n)
        rhs = sum(stirling2(n, l) * sp.exp(l * s) * sp.diff(f(t1 + sp.exp(s)).func(sp.Symbol("u")), sp.Symbol("u"), l)
                  .subs(sp.Symbol("u"), t1 + sp.exp(s)) for l in range(1, n + 1))
        if sp.simplify(lhs - rhs) != 0:
            ok = False
    print(f"(1a) Stirling formula for derivatives of f(t1+e^s), n <= 7: {'verified' if ok else 'FAILED'}")
    worst1, worst2 = 0.0, 0.0
    for n in range(1, 81):
        for l in range(1, n + 1):
            v = math.factorial(l) * stirling2(n, l)
            worst1 = max(worst1, v / l ** n)
        for c in (0.01, 1.0, 7.0, 1000.0):
            tot = sum(math.factorial(l) * stirling2(n, l) * c ** l for l in range(1, n + 1))
            bound = n * math.e ** n * math.factorial(n) * max(1.0, c) ** n
            worst2 = max(worst2, tot / bound)
    print(f"(1b) max l!S(n,l)/l^n = {worst1:.4f} (<= 1);  max sum_l l!S(n,l)c^l / (n e^n n! max(1,c)^n) = {worst2:.3e} (<= 1), n <= 80")


def kn(n):
    return 2 ** (2 ** n)


def logMsharp(k):
    """log M#_k in closed form: rho_i = 4 (i <= 4), rho_i = k_{n+1} for k_n < i <= k_{n+1}."""
    if k <= 4:
        return k * math.log(4)
    tot = 4 * math.log(4)
    n = 1
    while True:
        lo, hi = kn(n), kn(n + 1)
        if k <= hi:
            return tot + (k - lo) * math.log(hi)
        tot += (hi - lo) * math.log(hi)
        n += 1


def part2():
    print("(2) Example 6.2:")
    # (b): partial sums of 1/rho over full blocks
    s = 1.0
    for n in range(1, 6):
        s += 1 - 1 / kn(n)
        print(f"    (b) sum_(i <= k_{n + 1}) 1/rho_i = {s:.6f}  (= 1 + sum_(q<=n)(1 - 1/k_q); diverges)")
    for n in range(1, 6):
        k2 = 2 * kn(n)
        logm2 = logMsharp(k2) - math.lgamma(k2 + 1)
        lb = kn(n) * math.log(kn(n) / (4 * math.e))
        k3 = kn(n + 1)
        logm3 = logMsharp(k3) - math.lgamma(k3 + 1)
        print(f"    n={n}: log m_(2k_n) = {logm2:.6e} >= k_n log(k_n/(4e)) = {lb:.6e} [(e) {'ok' if logm2 >= lb else 'FAIL'}];"
              f"  m_(k_(n+1))^(1/k_(n+1)) = {math.exp(logm3 / k3):.4f} <= e [(g) {'ok' if logm3 <= k3 else 'FAIL'}];"
              f"  m_(2k_n)^(1/(2k_n)) = {math.exp(logm2 / k2):.4e}")
    # (d) and derivation-closedness on a range, in exact integers (a float difference of log M# loses ~1e-11 at the
    # equality points i = k_n, where rho_i = i)
    def rho(i):
        if i <= 4:
            return 4
        n = 1
        while not (kn(n) < i <= kn(n + 1)):
            n += 1
        return kn(n + 1)

    okd = all(rho(i) >= i for i in range(1, 70000))
    okc = all(rho(i) <= max(4, i * i) for i in range(1, 70000))
    eq = [i for i in range(1, 70000) if rho(i) == i]
    print(f"    (d) rho_i >= i for i < 70000 (integers): {okd} (equality at i = {eq});  (c) rho_i <= max(4, i^2): {okc}")


def part3(KM=1200):
    logm = [logMsharp(k) - math.lgamma(k + 1) for k in range(KM + 1)]
    mu = [0.0, 0.0]  # log mu_0 = log mu_1 = 0
    for k in range(2, KM + 1):
        best = logm[k]
        for a in range(1, k // 2 + 1):
            best = max(best, mu[a] + mu[k - a])
        mu.append(best)
    print("(3) Lemma 6.4 illustration (kappa = 1, mu_1 = 1, so beta = min(1, mu_1/kappa) = 1):")
    for n in (1, 2, 3):
        lo = 2 * kn(n)
        if lo > KM:
            break
        worst = min(math.exp(mu[k] / k) for k in range(lo, KM + 1))
        print(f"    n={n}: min_(2k_n <= k <= {KM}) mu_k^(1/k) = {worst:.4f} >= (k_n/(4e))^(1/4) = {(kn(n) / (4 * math.e)) ** 0.25:.4f}")
    part = sum(1 / (k * math.exp(mu[k] / k)) for k in range(1, KM + 1))
    print(f"    partial sum_(k <= {KM}) 1/(k mu_k^(1/k)) = {part:.4f}  (Lemma 6.4: the full series converges)")


def iterlog(x, i):
    for _ in range(i):
        x = mp.log(x)
    return x


def part4():
    mp.mp.dps = 50
    print("(4) Denjoy sequences:")
    for p in (1, 2, 3):
        cs = [mp.mpf(1)]
        for _ in range(p):
            cs.append(mp.e ** cs[-1])
        cs = cs[1:]

        def F(k):
            k = mp.mpf(k)
            return k * sum(mp.log(iterlog(k + cs[i - 1], i)) for i in range(1, p + 1))

        sd = min(F(k + 1) - 2 * F(k) + F(k - 1) for k in range(1, 61))
        ok2 = True
        for k in range(1, 3001, 7):
            ratio = F(k) - F(k - 1)
            bound = p + sum(mp.log(iterlog(k + cs[i - 1], i)) for i in range(1, p + 1))
            if ratio > bound:
                ok2 = False
        print(f"    p={p}: F(0) = {mp.nstr(F(0), 3)}, min second difference of log m_k, 1 <= k <= 60: {mp.nstr(sd, 6)} (> 0);"
              f"  item-2 ratio bound log(m_k/m_(k-1)) <= p + sum log psi_i(k) for sampled k <= 3000: {ok2}")
    lam = (mp.log(2 + mp.e) / mp.log(1 + mp.e)) ** 2
    print(f"    p=1: Lambda = (log(2+e)/log(1+e))^2 = {mp.nstr(lam, 8)}")
    beta = 1.5
    worst = -math.inf
    for k in range(2, 5000):
        lr = (math.lgamma(k) + beta * (k - 1) * math.log(math.log(k - 1 + math.e))) - (math.lgamma(k + 1) + beta * k * math.log(math.log(k + math.e)))
        bound = -math.log(k) - beta * math.log(math.log(k - 1 + math.e))
        worst = max(worst, lr - bound)
    print(f"    sharpness beta=1.5: max_k [log(M_(k-1)/M_k) - log(1/(k psi_1(k-1)^beta))] = {worst:.3e} (<= 0)")


def part5(KM=4000):
    rng = random.Random(5)
    print("(5) Proposition 5.1 on test sequences (finite range, D measured on the range):")
    tests = {}
    tests["(log(k+e))^k * random[1,2]^k"] = [k * (math.log(math.log(k + math.e)) + math.log(rng.uniform(1, 2))) for k in range(KM + 1)]
    tests["k^{k/2} jagged"] = [0.5 * k * math.log(k + 1) * (1 if k % 3 else 0.6) for k in range(KM + 1)]
    tests["piecewise-constant m^(1/k)"] = [k * math.log(1 + int(math.log2(k + 1))) for k in range(KM + 1)]
    for name, logm in tests.items():
        G = [1.0]
        for k in range(1, KM + 1):
            G.append(max(G[-1], math.exp(logm[k] / k)))
        D = max(G[2 * k] / G[k] for k in range(1, KM // 2 + 1))
        lt = 0.0
        worst = -1e9
        for k in range(1, KM // 2 + 1):
            lt += math.log(G[k])
            worst = max(worst, (k * math.log(G[k]) - lt) - (1 + 1 / math.log(2)) * k * math.log(D))
            worst = max(worst, logm[k] - 3 * k * math.log(D) - lt) if D > 1 else worst
        print(f"    {name:32s} D = {D:.4f}; max_k [log(G_k^k/tilde m_k) - (1+1/log2) k log D, log(m_k/(D^3k tilde m_k))] = {worst:.4f} (<= 0)")


def main():
    part1()
    part2()
    part3()
    part4()
    part5()


if __name__ == "__main__":
    main()
