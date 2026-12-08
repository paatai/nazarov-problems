"""Arithmetic checks for Theorem A_M (constructor_B.md), evidence only.

1. The numerical constants inherited from the analytic proof.
2. A 'saturated' check of Lemma R_M: with every bound used in its proof replaced by equality, compute
       T_j := (C/b_j) * sum_{l=2}^j rho^{-l} * sum_{a in Comp(j,l)} W(a) * b_{a*} * prod_{i != i*} p_{a_i}
   where W(a) = m_l prod_i m_{a_i} prod_{i != i*} lambda_{a_i}^{1/2} / m_j  (normalized m_0 = m_1 = 1),
   b_k = eps K Q^{k-1} k^{-2},  p_a = sqrt(2 (a+1) b_a b_{a+1}),  Q = Q_M of the theorem,
   and check T_j <= eta_M = 10 theta_M C / rho <= 1/8.
"""
import itertools
import math

ZETA = sum(n ** -1.5 for n in range(1, 2_000_000)) + 2 / math.sqrt(2_000_000)  # zeta(3/2) up to ~1e-9


def part1():
    s = sum(l ** 3 * (1 / 16) ** (l - 2) for l in range(2, 400))
    x = 1 / 16
    closed = ((1 + 4 * x + x * x) * (1 - x) ** -4 - 1) / x
    print(f"zeta(3/2) = {ZETA:.6f}")
    print(f"sum_(l>=2) l^3 16^-(l-2) = {s:.6f} (closed form {closed:.6f}) <= 10")
    gamma, eta, Q = 0.25, 1 / 8, 40.0
    val = math.e ** 2 * (2 * eta ** 2 + 32 * ((1 + gamma) ** 2 + eta ** 2) / Q ** 2)
    print(f"step-k constant e^2[2 eta^2 + 32((1+gamma)^2+eta^2)/Q^2] = {val:.5f} < (1-gamma)^2 = {(1 - gamma) ** 2:.4f}")
    K = (1 + gamma) / (1 - gamma)
    print(f"8 sqrt2 K = {8 * math.sqrt(2) * K:.3f} <= 40")
    print(f"12800 zeta^2 = {12800 * ZETA ** 2:.1f} >= 256*16/9 = {256 * 16 / 9:.1f}")
    mx = max((k / (k - 1)) ** (2 * k - 1) for k in range(2, 10 ** 5))
    sup2 = max((k / (k - 1)) ** (2 * k - 3) for k in range(2, 10 ** 5))
    print(f"max_k (k/(k-1))^(2k-1) = {mx:.4f} <= 2e^2 = {2 * math.e ** 2:.4f};  sup (k/(k-1))^(2k-3) ~ {sup2:.5f} < e^2 = {math.e ** 2:.5f}")


def compositions(j, l):
    # all l-tuples of positive integers with sum j
    for cuts in itertools.combinations(range(1, j), l - 1):
        prev = 0
        out = []
        for c in cuts + (j,):
            out.append(c - prev)
            prev = c
        yield out


def part2(logm, name, eps, rho, C, gamma=0.25, J=17):
    K = (1 + gamma) / (1 - gamma)
    Lam = math.exp(logm[2])
    Q = 40 + 12800 * ZETA ** 2 * K ** 2 * Lam ** 2 * (eps / rho) ** 2 * (1 + C / rho) ** 2
    theta = math.sqrt(2) * ZETA * eps * K * Lam / (rho * math.sqrt(Q))
    eta = 10 * theta * C / rho
    lam = [math.exp(logm[k + 1] - logm[k]) for k in range(J + 2)]

    def b(k):
        return eps * K * Q ** (k - 1) / k ** 2

    def p(a):
        return math.sqrt(2 * (a + 1) * b(a) * b(a + 1))

    worst = 0.0
    for j in range(2, J + 1):
        tot = 0.0
        for l in range(2, j + 1):
            inner = 0.0
            for a in compositions(j, l):
                istar = a.index(max(a))
                logW = logm[l] + sum(logm[x] for x in a) - logm[j]
                logW += 0.5 * sum(math.log(lam[x]) for i, x in enumerate(a) if i != istar)
                prod = b(a[istar])
                for i, x in enumerate(a):
                    if i != istar:
                        prod *= p(x)
                inner += math.exp(logW) * prod
            tot += rho ** (-l) * inner
        T = C * tot / b(j)
        worst = max(worst, T / eta if eta > 0 else 0.0)
    print(f"{name:28s} eps={eps:<5} rho={rho:<5} C={C:<5} Lambda={Lam:8.4f} Q={Q:12.4g} eta_M={eta:.4f}  "
          f"max_j<= {J} T_j/eta_M = {worst:.4f} (<= 1 required)")


def main():
    part1()
    J = 17
    seqs = {}
    raw = [k * math.log(math.log(k + math.e)) for k in range(J + 3)]
    c = raw[1]
    seqs["(log(k+e))^k"] = [raw[k] - c * k for k in range(J + 3)]
    seqs["Gevrey s=2"] = [math.lgamma(k + 1) for k in range(J + 3)]
    seqs["analytic (m=1)"] = [0.0] * (J + 3)
    d = [0.0, 3.0] + [3.0] * (J + 2)
    lm = [0.0]
    for k in range(J + 2):
        lm.append(lm[-1] + d[k])
    seqs["kink d1=3"] = lm
    for name, logm in seqs.items():
        for (eps, rho, C) in ((1.0, 1.0, 1.0), (0.1, 1.0, 5.0), (3.0, 0.5, 0.2)):
            part2(logm, name, eps, rho, C, J=J)


if __name__ == "__main__":
    main()
