"""Hostile audit A, script h6: the Ingham step of Remark 4.3 in constructor_A.md.

q(xi) = sum_j c_j e^{-2 pi i s_j xi}, frequencies {0} u {s_j} L-separated, J an interval of length l.
Gram matrix S_mn = int_J e^{-2 pi i (s_m - s_n) xi} dxi is unitarily equivalent to sin(pi l D)/(pi D), D = s_m - s_n.
Cosine-weight form of Ingham's inequality (weight cos(pi (xi - center)/l) <= 1 on J, angular gap 2 pi L, T = l/2):
    lambda_min(S) >= (1/L) cot(pi / (2 L l))     whenever L l > 1.
So the constant is l * c~(L l) with c~(u) = cot(pi/(2u))/u, not a function of L l alone (finding F3, minor).
Checks: the bound on random and adversarial L-separated sets including 0; failure (lambda_min -> 0) for L l < 1.
"""
import numpy as np

PI = np.pi
rng = np.random.default_rng(20261210)


def lam_min(s, l):
    D = s[:, None] - s[None, :]
    with np.errstate(invalid="ignore", divide="ignore"):
        S = np.where(D == 0, l, np.sin(PI * l * D) / (PI * D))
    return np.linalg.eigvalsh(S)[0]


def bound(L, l):
    return np.cot(PI / (2 * L * l)) / L if hasattr(np, "cot") else 1 / (L * np.tan(PI / (2 * L * l)))


worst = np.inf
rows = []
for L in [1.0, 2.5]:
    for Ll in [1.05, 1.5, 3.0]:
        l = Ll / L
        b = bound(L, l)
        mins = []
        for trial in range(120):
            M = int(rng.integers(2, 200))
            kind = trial % 4
            if kind == 0:
                gaps = L + rng.exponential(0.3 * L, M)
            elif kind == 1:
                gaps = np.full(M, L)
            elif kind == 2:
                gaps = np.where(rng.uniform(size=M) < 0.5, L, L + rng.exponential(3 * L, M))
            else:
                gaps = L * (1 + 1e-9 + rng.uniform(0, 0.05, M))
            s = np.concatenate([[0.0], np.cumsum(gaps)])
            s = s - rng.uniform(0, 1) * s[-1] * (trial % 3 == 0)
            mins.append(lam_min(s, l) / b)
        r = min(mins)
        worst = min(worst, r)
        rows.append((L, Ll, b, r))
        print(f"L={L}, L*l={Ll}: bound (1/L)cot(pi/(2Ll)) = {b:.5f}; min over 120 configurations of lambda_min/bound = {r:.4f}")
print(f"worst ratio lambda_min / bound = {worst:.4f} (>= 1 confirms the cosine-weight Ingham bound)")
print("homogeneity: L lambda_min(L, l) / lambda_min(1, L l) =",
      round(float(lam_min(2.5 * np.arange(40.0), 1.5 / 2.5) * 2.5 / lam_min(np.arange(40.0), 1.5)), 12))
print("below the threshold (L l < 1, equally spaced frequencies 0, L, ..., M L): lambda_min -> 0")
for Ll in [0.5, 0.9]:
    print(f"   L*l={Ll}: " + ", ".join(f"M={M}: {lam_min(np.arange(M + 1.0), Ll):.2e}" for M in [5, 20, 80, 320]))
