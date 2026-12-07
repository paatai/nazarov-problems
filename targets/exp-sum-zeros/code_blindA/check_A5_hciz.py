"""Blind reconstruction A, sanity checks (evidence only) for A5 (HCIZ criterion).

(1) HCIZ with complex arguments, n = 2, 3, 4: Monte Carlo over Haar U(n) vs c_n det[e^{a_j b_k}]/(Delta(a)Delta(b)).
(2) Criterion, distinct case: Lambda random in the unit disc, p in E_n(Lambda) vanishing at x_1..x_{n-1}, x_n another zero
    of p (Newton); then G(x) = det[f_k[x_1..x_j]] ~ 0 and the Monte Carlo value of Phi_Lambda(x) ~ 0 (within MC error),
    while for random x both are clearly nonzero and agree with kappa_Lambda * G(x).
(3) Criterion, confluent case x = (y, y, x_3): p with p(y) = p'(y) = 0, x_3 another zero.
Run: python3 check_A5_hciz.py
"""
import numpy as np
from math import factorial, prod

rng = np.random.default_rng(2026)


def haar_unitary(batch, n):
    Z = (rng.standard_normal((batch, n, n)) + 1j * rng.standard_normal((batch, n, n))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z)
    d = np.diagonal(R, axis1=1, axis2=2)
    return Q * (d / np.abs(d))[:, None, :]


def mc_Phi(x, lam, samples=400000, batch=50000):
    """E exp(sum_{j,k} (i x_j) lam_k |U_jk|^2), with standard error."""
    n = len(lam)
    vals = []
    for _ in range(samples // batch):
        U = haar_unitary(batch, n)
        W = np.abs(U) ** 2
        d = W @ lam  # d_j = sum_k |U_jk|^2 lam_k
        vals.append(np.exp(1j * (d @ x)))
    v = np.concatenate(vals)
    return v.mean(), v.std() / np.sqrt(v.size)


def mc_H(a, b, samples=400000, batch=50000):
    n = len(a)
    vals = []
    for _ in range(samples // batch):
        U = haar_unitary(batch, n)
        W = np.abs(U) ** 2
        vals.append(np.exp(np.einsum("j,bjk,k->b", a, W, b)))
    v = np.concatenate(vals)
    return v.mean(), v.std() / np.sqrt(v.size)


def vdm(a):
    n = len(a)
    return prod(a[j] - a[i] for i in range(n) for j in range(i + 1, n))


def c_n(n):
    return prod(factorial(p) for p in range(1, n))


def hciz_formula(a, b):
    n = len(a)
    M = np.exp(np.outer(a, b))
    return c_n(n) * np.linalg.det(M) / (vdm(a) * vdm(b))


def divdiff_matrix(x, lam):
    """N_{jk} = f_k[x_1..x_j], f_k(z) = exp(i lam_k z); handles repeated nodes via derivatives (Hermite-Genocchi limit)
    by a generic recursive formula with derivative fallback for equal end nodes."""
    n = len(x)

    def dd(nodes, k):
        # divided difference of f(z) = exp(i lam_k z) on nodes (tuple), recursive with confluent fallback
        nodes = list(nodes)
        if len(nodes) == 1:
            return np.exp(1j * lam[k] * nodes[0])
        if all(abs(nd - nodes[0]) < 1e-14 for nd in nodes):
            m = len(nodes) - 1
            return (1j * lam[k]) ** m * np.exp(1j * lam[k] * nodes[0]) / factorial(m)
        # choose two distinct nodes to recurse on
        i0 = 0
        j0 = next(j for j in range(len(nodes)) if abs(nodes[j] - nodes[i0]) >= 1e-14)
        rest = [nodes[t] for t in range(len(nodes)) if t not in (i0, j0)]
        return (dd(rest + [nodes[j0]], k) - dd(rest + [nodes[i0]], k)) / (nodes[j0] - nodes[i0])

    return np.array([[dd(tuple(x[: j + 1]), k) for k in range(n)] for j in range(n)])


def G(x, lam):
    return np.linalg.det(divdiff_matrix(x, lam))


def kappa(lam):
    n = len(lam)
    return c_n(n) * (1j) ** (-(n * (n - 1) // 2)) / vdm(lam)


def newton_zero(c, lam, z, steps=100):
    for _ in range(steps):
        e = np.exp(1j * lam * z)
        f = np.sum(c * e)
        fp = np.sum(c * 1j * lam * e)
        z = z - f / fp
    return z


def p_eval(c, lam, z):
    return np.sum(c * np.exp(1j * lam * z))


def main():
    print("(1) HCIZ, complex arguments: Monte Carlo vs formula")
    for n in (2, 3, 4):
        a = 0.8 * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
        b = 0.8 * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
        mc, se = mc_H(a, b)
        fo = hciz_formula(a, b)
        print(f"   n={n}: MC={mc:.5f} (s.e. {se:.1e}), formula={fo:.5f}, |diff|/s.e.={abs(mc-fo)/se:.2f}")

    print("(2) A5 criterion, distinct x")
    for n in (2, 3, 4):
        lam = np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
        xs = list(1.5 * (rng.standard_normal(n - 1) + 1j * rng.standard_normal(n - 1)))
        A = np.array([[np.exp(1j * l * x) for l in lam] for x in xs])
        c = np.linalg.svd(A)[2].conj()[-1]  # kernel vector of the (n-1) x n system
        # find another zero of p, away from the prescribed ones
        best = None
        for _ in range(200):
            z0 = 4 * (rng.standard_normal() + 1j * rng.standard_normal())
            z = newton_zero(c, lam, z0)
            if abs(p_eval(c, lam, z)) < 1e-12 and min(abs(z - x) for x in xs) > 0.3 and abs(z) < 12:
                best = z
                break
        x = np.array(xs + [best])
        g0 = G(x, lam)
        Fz = kappa(lam) * g0
        mc, se = mc_Phi(x, lam)
        xr = 1.5 * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
        mcr, ser = mc_Phi(xr, lam)
        print(f"   n={n}: zero multiset x: kappa*G={abs(Fz):.2e}, MC Phi={abs(mc):.2e} (s.e. {se:.1e});"
              f"  random x: kappa*G={kappa(lam)*G(xr, lam):.4f}, MC={mcr:.4f} (s.e. {ser:.1e})")

    print("(3) A5 criterion, confluent x = (y, y, x3), n = 3")
    n = 3
    lam = np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    y = 0.7 + 0.2j
    A = np.array([[np.exp(1j * l * y) for l in lam], [1j * l * np.exp(1j * l * y) for l in lam]])
    c = np.linalg.svd(A)[2].conj()[-1]
    x3 = None
    for _ in range(400):
        z = newton_zero(c, lam, 5 * (rng.standard_normal() + 1j * rng.standard_normal()))
        if abs(p_eval(c, lam, z)) < 1e-12 and abs(z - y) > 0.3 and abs(z) < 15:
            x3 = z
            break
    x = np.array([y, y, x3])
    mc, se = mc_Phi(x, lam)
    print(f"   p(y)={abs(p_eval(c, lam, y)):.1e}, x3={x3:.4f}; kappa*G(y,y,x3)={abs(kappa(lam)*G(x, lam)):.2e}, "
          f"MC Phi={abs(mc):.2e} (s.e. {se:.1e})")
    for shift in (0.5, 0.5j, -1.0):
        xb = np.array([y, y, x3 + shift])
        mc, se = mc_Phi(xb, lam)
        fo = kappa(lam) * G(xb, lam)
        print(f"   perturbed (y,y,x3+{shift}): kappa*G={fo:.3e}, MC={mc:.3e} (s.e. {se:.1e}), |diff|/s.e.={abs(mc-fo)/se:.2f}")
    xb = np.array([y, y, 0.3 - 0.4j])
    mc, se = mc_Phi(xb, lam)
    fo = kappa(lam) * G(xb, lam)
    print(f"   generic confluent (y,y,0.3-0.4i): kappa*G={fo:.4f}, MC={mc:.4f} (s.e. {se:.1e}), |diff|/s.e.={abs(mc-fo)/se:.2f}")


if __name__ == "__main__":
    main()
