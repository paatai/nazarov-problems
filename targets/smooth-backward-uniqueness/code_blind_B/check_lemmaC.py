"""Brute-force sanity check of the counting inequality (Lemma C) used for H1.

mu_1 = 1 <= mu_2 <= mu_3 <= ... (nondecreasing), m_n = mu_1 * ... * mu_n, m_0 = 1.
For a composition a of j into l >= 2 parts, i* = first index of a maximal entry:
  (i)   m_l * prod_i m_{a_i}                                   <= m_j
  (ii)  m_l * prod_i m_{a_i} * prod_{i != i*} mu_{a_i + 1}      <= mu_2^(l-1) * m_j
  (iii) m_l * prod_i m_{a_i} * prod_{i != i*} mu_{a_i + 1}^(1/2) <= mu_2^((l-1)/2) * m_j
Work with logarithms. Evidence only, not proof.
"""
import math
import random


def compositions(j, l):
    if l == 1:
        yield (j,)
        return
    for first in range(1, j - l + 2):
        for rest in compositions(j - first, l - 1):
            yield (first,) + rest


def log_m(logmu, n):
    return sum(logmu[1:n + 1])


def worst_ratios(logmu, jmax):
    worst = [-1e300, -1e300, -1e300]
    arg = [None, None, None]
    for j in range(2, jmax + 1):
        lmj = log_m(logmu, j)
        for l in range(2, j + 1):
            lml = log_m(logmu, l)
            for a in compositions(j, l):
                istar = a.index(max(a))
                base = lml + sum(log_m(logmu, ai) for ai in a)
                extra = sum(logmu[ai + 1] for i, ai in enumerate(a) if i != istar)
                r = [base - lmj,
                     base + extra - (l - 1) * logmu[2] - lmj,
                     base + 0.5 * extra - 0.5 * (l - 1) * logmu[2] - lmj]
                for t in range(3):
                    if r[t] > worst[t]:
                        worst[t], arg[t] = r[t], (j, a)
    return worst, arg


def random_logmu(nmax, kind, rng):
    inc = []
    for n in range(2, nmax + 2):
        if kind == "uniform":
            inc.append(rng.random())
        elif kind == "sparse_jumps":
            inc.append(rng.choice([0.0] * 6 + [rng.random() * 5]))
        elif kind == "big_first":
            inc.append(5.0 if n == 2 else rng.random() * 0.1)
        elif kind == "step_late":
            inc.append(8.0 if n == nmax // 2 else 0.0)
    logmu = [0.0, 0.0]  # index 0 unused, mu_1 = 1
    acc = 0.0
    for d in inc:
        acc += d
        logmu.append(acc)
    return logmu


def main():
    rng = random.Random(12345)
    jmax = 13
    overall = [-1e300] * 3
    for kind in ["uniform", "sparse_jumps", "big_first", "step_late"]:
        for trial in range(25):
            logmu = random_logmu(jmax + 2, kind, rng)
            w, arg = worst_ratios(logmu, jmax)
            overall = [max(overall[t], w[t]) for t in range(3)]
        print(f"{kind:13s}: max log-ratio (i),(ii),(iii) = "
              + ", ".join(f"{overall[t]:+.3e}" for t in range(3)))
    # explicit sequences: Gevrey mu_n = n^p, and the H3 example normalised
    for name, f in [("gevrey p=1", lambda n: math.log(n)),
                    ("gevrey p=3", lambda n: 3 * math.log(n)),
                    ("H3 example", None)]:
        if f is None:
            def lm(n):  # log m~_n, m~_n = (log(n+e)/log(1+e))^n
                return n * (math.log(math.log(n + math.e)) - math.log(math.log(1 + math.e)))
            logmu = [0.0] + [lm(n) - lm(n - 1) for n in range(1, jmax + 3)]
        else:
            logmu = [0.0] + [f(n) for n in range(1, jmax + 3)]
        assert abs(logmu[1]) < 1e-12
        w, arg = worst_ratios(logmu, jmax)
        print(f"{name:13s}: max log-ratio (i),(ii),(iii) = "
              + ", ".join(f"{w[t]:+.3e}" for t in range(3)) + f"   argmax(ii) = {arg[1]}")


if __name__ == "__main__":
    main()
