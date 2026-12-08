"""Saturated checks of Lemma R_M and of the step k >= 3 of Theorem A_M (constructor_B.md, Section 3). Evidence only.

For a normalized log-convex m (m_0 = m_1 = 1) and data (eps, rho, C, gamma), with Q = Q_M of (3.1):
  T_j / b_j := (C/rho) * sum_{l=2}^j sum_{a in Comp(j,l)} rho^{-(l-1)} W(a) * [b_{a*} prod_{i != i*} p_{a_i}] / b_j,
where W(a) = m_l prod m_{a_i} prod_{i != i*} lambda_{a_i}^{1/2} / m_j is the ACTUAL weight ratio (not its Lemma-W bound), and
  [b_{a*} prod p_{a_i}]/b_j = j^2 (sqrt2 eps K / sqrt Q)^{l-1} a*^{-2} prod_{i != i*} a_i^{-1} (a_i + 1)^{-1/2}
is exact.  Lemma R_M asserts T_j <= eta_M b_j.  Sums over compositions are done over partitions with multinomial counts
(the summand depends only on the multiset; i* is a maximal part).
Step k: with r_k, r_{k-1} replaced by their saturated values, the bracket of Section 3.4,
  B_k := (k/(k-1))^{2k-1} (T_k/b_k)^2 + 2 (k/(k-1))^{2k-3} (b_{k-1}/b_k)^2 [ (1+gamma)^2 + (T_{k-1}/b_{k-1})^2 ],
must be <= (1-gamma)^2.  Also Lemma S of the paper is re-checked: S(j,l) <= l^3 zeta^{l-1} j^{-2}.
"""
import math
from collections import Counter

ZETA = 2.612375348685488


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield []
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield [p] + rest


def multinom(p):
    c = Counter(p)
    out = math.factorial(len(p))
    for v in c.values():
        out //= math.factorial(v)
    return out


def logm_from_d(d):
    lm = [0.0]
    for x in d:
        lm.append(lm[-1] + x)
    return lm


def run(name, d, eps, rho, C, gamma, J):
    lm = logm_from_d(d)
    K = (1 + gamma) / (1 - gamma)
    Lam = math.exp(lm[2])
    Q = 40 + 12800 * ZETA ** 2 * K ** 2 * Lam ** 2 * (eps / rho) ** 2 * (1 + C / rho) ** 2
    theta = math.sqrt(2) * ZETA * eps * K * Lam / (rho * math.sqrt(Q))
    eta = 10 * theta * C / rho
    g = math.sqrt(2) * eps * K / math.sqrt(Q)
    T = {}
    worstR = 0.0
    for j in range(2, J + 1):
        tot = 0.0
        for p in partitions(j):
            l = len(p)
            if l < 2:
                continue
            astar = p[0]
            logW = lm[l] + sum(lm[x] for x in p) - lm[j] + 0.5 * sum(d[x] for x in p[1:])
            fac = j ** 2 * g ** (l - 1) * astar ** -2.0
            for x in p[1:]:
                fac *= 1.0 / (x * math.sqrt(x + 1))
            tot += multinom(p) * rho ** (-(l - 1)) * math.exp(logW) * fac
        T[j] = (C / rho) * tot
        if eta > 0:
            worstR = max(worstR, T[j] / eta)
    worstB = 0.0
    for k in range(3, J + 1):
        bratio = (k ** 2 / ((k - 1) ** 2 * Q))
        Bk = (k / (k - 1)) ** (2 * k - 1) * T[k] ** 2 + 2 * (k / (k - 1)) ** (2 * k - 3) * bratio ** 2 * ((1 + gamma) ** 2 + T[k - 1] ** 2)
        worstB = max(worstB, Bk)
    print(f"{name:34s} eps={eps:<4} rho={rho:<4} C={C:<5} Lam={Lam:9.4g} Q={Q:9.3e} eta_M={eta:.4f}  "
          f"max_j T_j/(eta_M b_j)={worstR:.4f}  max_k B_k={worstB:.5f} (<= {(1 - gamma) ** 2:.4f})")
    return worstR, worstB


def lemmaS(J):
    worst = 0.0
    for j in range(2, J + 1):
        S = Counter()
        for p in partitions(j):
            l = len(p)
            if l < 2:
                continue
            val = p[0] ** -2.0
            for x in p[1:]:
                val *= x ** -1.5
            S[l] += multinom(p) * val
        for l, v in S.items():
            worst = max(worst, v / (l ** 3 * ZETA ** (l - 1) * j ** -2.0))
    print(f"Lemma S (paper): max over j <= {J}, l of S(j,l) / (l^3 zeta^(l-1) j^-2) = {worst:.4f} (<= 1)")


def main():
    J = 34
    seqs = {}
    seqs["analytic m=1"] = [0.0] * (J + 2)
    seqs["Denjoy p=1, normalized"] = None
    lg = [k * math.log(math.log(k + math.e)) for k in range(J + 3)]
    seqs["Denjoy p=1, normalized"] = [(lg[k + 1] - lg[k]) - (lg[1] - lg[0]) for k in range(J + 2)]
    for s in (2.0, 5.0):
        lgs = [(s - 1) * math.lgamma(k + 1) for k in range(J + 3)]
        seqs[f"Gevrey s={s}"] = [lgs[k + 1] - lgs[k] for k in range(J + 2)]
    seqs["late kink d=(0,0,30,30,..) Lam=1"] = [0.0, 0.0] + [30.0] * J
    seqs["early kink d=(0,6,6,..) Lam=e^6"] = [0.0] + [6.0] * (J + 1)
    seqs["two-step d=(0,.01,.01,20,..)"] = [0.0, 0.01, 0.01] + [20.0] * (J - 1)
    seqs["steep d_k=k^2/4"] = [k * k / 4 for k in range(J + 2)]
    worst = (0.0, 0.0)
    for name, d in seqs.items():
        for (eps, rho, C, gamma) in ((1.0, 1.0, 1.0, 0.25), (0.05, 1.0, 20.0, 0.25), (5.0, 0.3, 0.01, 0.0), (1.0, 1.0, 1000.0, 0.25)):
            r, b = run(name, d, eps, rho, C, gamma, J)
            worst = (max(worst[0], r), max(worst[1], b))
    print(f"overall: max T_j/(eta_M b_j) = {worst[0]:.4f} (<= 1 required);  max B_k = {worst[1]:.5f} (<= 0.5625 required)")
    lemmaS(J)


if __name__ == "__main__":
    main()
