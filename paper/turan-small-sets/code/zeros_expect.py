"""Exact expected zero count of the random combination f_u = sum_j conj(u_j) h_j (Step 4 of Theorem VW).

For a Gaussian analytic function with covariance K(z,z) = ||h(z)||^2 the zero intensity is
(1/4pi) Laplacian log K (Edelman-Kostlan), so by Green's formula
    E N_u(B(c,r)) = (1/4pi) * integral over |z-c|=r of d/dr log ||h(z)||^2 ds,
with d/dr |h_j(z)|^2 = 2 Re(h_j'(z) e^{i phi} conj(h_j(z))).  We evaluate this for c = 1/2, r = 2 and
growing m, and compare with s + Lambda; Step 4 proves E N_u <= 1.443 Gamma + 4.89 with Gamma = O(s+Lambda),
independently of m.
"""
import numpy as np


def expected_zeros(lams, coefs, c=0.5, r=2.0, M=8192):
    phi = 2 * np.pi * np.arange(M) / M
    z = c + r * np.exp(1j * phi)
    K = np.zeros(M)
    dK = np.zeros(M)
    for lam, cf in zip(lams, coefs):
        E = np.exp(1j * np.outer(z, lam))
        h = E @ cf
        hd = E @ (1j * lam * cf)
        K += np.abs(h) ** 2
        dK += 2 * np.real(hd * np.exp(1j * phi) * np.conj(h))
    return float(np.sum(dK / K) * r * (2 * np.pi / M) / (4 * np.pi))


def model(name, m, s, Lam, rng):
    lams, coefs = [], []
    common = np.sort(rng.uniform(0, Lam, s))
    for j in range(m):
        if name == "rand_exp":
            lam = np.sort(rng.uniform(0, Lam, s))
        elif name == "common_exp":
            lam = common
        elif name == "near_common_zeros":
            # h_j = prod_k (e^{i eps z} - e^{i eps a_k} + perturbation) expanded is awkward; use
            # h_j(z) = sum_k c_k e^{i lam_k z} with c = c_common + small noise: near-common zeros
            lam = common
        lams.append(lam)
        if name == "near_common_zeros":
            base = np.exp(1j * np.arange(s)) if j == 0 else None
            cf = np.ones(s, complex) + 1e-3 * (rng.standard_normal(s) + 1j * rng.standard_normal(s))
        else:
            cf = rng.standard_normal(s) + 1j * rng.standard_normal(s)
        coefs.append(cf)
    return lams, coefs


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    print("model              s   Lam     m    E N_u(B(1/2,2))   E N_u/(s+Lam)")
    for name in ["rand_exp", "common_exp", "near_common_zeros"]:
        for s, Lam in [(1, 10.0), (1, 40.0), (4, 4.0), (4, 20.0), (8, 8.0), (8, 40.0)]:
            if name != "rand_exp" and s == 1:
                continue
            for m in [1, 4, 16, 64, 256]:
                vals = [expected_zeros(*model(name, m, s, Lam, rng)) for _ in range(3)]
                v = max(vals)
                print(f"{name:18s} {s:2d} {Lam:5.1f} {m:5d}    {v:10.3f}        {v/(s+Lam):6.3f}", flush=True)
