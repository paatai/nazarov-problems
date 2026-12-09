"""Ratios of the relative errors found by ../twisted_sets_indep/dual_indep.py to the bound rho0 of Proposition 7.5(c).

dual_indep.py (independently written) prints, for each test case, the largest relative error
R(gamma)|int_I e_gamma T - u_gamma/R(gamma)| ("max total") and the bound of the audited proof (Remark 7.7),
4 sqrt2 beta' + kappa (7 + 2 log 2 + 12 log(1/eps) + 4 log^2(1/eps)) with beta' = sqrt2 kM eta + eps/sqrt2 ("bd rho0").
This script divides "max total" by rho0 = 4 A beta + kappa S(eps) of Proposition 7.5(c) at the same (kappa, eta, eps).

usage: python3 dual_indep_ratios.py > dual_indep_ratios.txt
"""
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
KM = 2 + math.sqrt(2)


def rho0(kappa, eta, eps):
    A = 2 ** (math.pi * kappa / 2)
    beta = A * KM * eta + eps / math.sqrt(2)
    L = math.log(1 + eps ** -2)
    S = 2 + 3 * math.log(2) + math.pi ** 2 / 12 + (1 + eps ** 2) * (1 + L) + L ** 2 / 2
    return 4 * A * beta + kappa * S


if __name__ == "__main__":
    cases, head = [], None
    for line in open(os.path.join(HERE, "..", "twisted_sets_indep", "dual_indep.txt")):
        m = re.search(r"kap=([0-9.]+)\s+eta=([0-9.]+)\s+eps=([0-9.]+)", line)
        if m:
            head = (line.split("kap=")[0].strip(), float(m.group(1)), float(m.group(2)), float(m.group(3)))
        m = re.search(r"max total=([0-9.]+) \(bd rho0=([0-9.]+)\)", line)
        if m and head:
            total, audited = float(m.group(1)), float(m.group(2))
            name, k, h, e = head
            cases.append((total / rho0(k, h, e), total / audited, total, rho0(k, h, e), audited, name, k, h, e))
    print("%d test cases of Theorem G in dual_indep.txt" % len(cases))
    print("ratio/rho0  ratio/audited   total    rho0  audited  case")
    for c in sorted(cases, reverse=True):
        print("  %.4f      %.4f      %.4f  %.4f  %.4f   %s, kappa=%g eta=%g eps=%g" % c)
    print("max total/rho0 = %.4f ; max total/(audited bound) = %.4f" % (max(c[0] for c in cases), max(c[1] for c in cases)))
    small = [c for c in cases if c[3] < 1]
    print("cases with rho0 < 1: %d, max total/rho0 = %.4f" % (len(small), max(c[0] for c in small)))
