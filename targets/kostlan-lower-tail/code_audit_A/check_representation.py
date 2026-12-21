"""Hostile audit A, checks of Section 6 and Lemma 7.4 of constructor_A.md.  [numerical] evidence only.

Curated by Paata Ivanisvili.

(R1) Lemma 6.1: <phi_x, phi_y> = Re int phi_x conj(phi_y) dgamma = (x.y)^n (Monte Carlo under the tilted law at x),
     and the real-coefficient multinomial expansion of phi_x in the orthonormal family conj(z)^alpha / sqrt(alpha!).
(R2) Lemma 6.3: chi(kappa_x(z)) chi(kappa_y(z)) = 0 for every sampled z when delta(x,y) > 2 theta_0 (exact zero),
     and sharpness: the product is nonzero for some z when delta(x,y) < 2 theta_0.
(R3) Cov F_r(x,y) = <Psi_x, Psi_y> versus (x.y)^n at distances tau/sqrt(n); zero beyond 2 theta_0.
(R4) Var G_r(x) = E_tilted (1 - chi(kappa))^2 for m = 2, 4 and n down to 12 (uniformity in n).
(R5) Lemma 7.4: |<Phi_x, Phi_y>| <= int |phi_x||phi_y| dgamma <= sum_j a^j b^(n-j) <= 3 exp(-n delta^2/(2 pi^2)).

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 check_representation.py
"""
import itertools
import math
import numpy as np

from common import chi, sample_gamma_std, top_eigvec, sample_tilted, proj_angle, kappa

rng = np.random.default_rng(91021)


def unit(v):
    return v / np.linalg.norm(v)


def rot_pair(d, ang):
    """Two unit vectors in R^d at geodesic angle ang (random orientation)."""
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    x = Q[:, 0]
    y = math.cos(ang) * Q[:, 0] + math.sin(ang) * Q[:, 1]
    return x, y


def R1(N=400000):
    print("(R1) <phi_x,phi_y> = (x.y)^n by Monte Carlo under the tilted law at x")
    worst = 0.0
    for m in (1, 2, 3):
        d = m + 1
        for n in (1, 2, 5, 12, 40):
            for ang in (0.1, 0.7, 1.3, 2.0, 2.9):
                x, y = rot_pair(d, ang)
                z, w, zeta = sample_tilted(rng, n, x, N)
                ratio = ((z @ y) / (z @ x)) ** n  # conj(phi_y)/conj(phi_x)
                est = ratio.real.mean()
                se = ratio.real.std() / math.sqrt(N)
                ex = float(np.dot(x, y)) ** n
                zsc = abs(est - ex) / max(se, 1e-300)
                worst = max(worst, zsc)
        print(f"    m={m}: done")
    print(f"    max |MC - (x.y)^n| / s.e. over all cases = {worst:.2f}  (should be O(1))")
    # multinomial expansion with real coefficients
    errs = []
    for m in (1, 2, 3):
        d = m + 1
        for n in (1, 3, 6):
            x = rng.normal(size=d)
            zz = sample_gamma_std(rng, 5, d)
            lhs = (zz.conj() @ x) ** n / math.sqrt(math.factorial(n))
            rhs = np.zeros(5, complex)
            for alpha in itertools.product(range(n + 1), repeat=d):
                if sum(alpha) != n:
                    continue
                af = np.prod([math.factorial(a) for a in alpha])
                coef = math.sqrt(math.factorial(n) / af) * np.prod(x ** np.array(alpha))
                rhs += coef * np.prod(zz.conj() ** np.array(alpha), axis=1) / math.sqrt(af)
            errs.append(np.max(np.abs(lhs - rhs)) / np.max(np.abs(lhs)))
    print(f"    multinomial expansion: max relative error {max(errs):.2e}")
    # orthonormality of conj(z)^alpha/sqrt(alpha!) in the real inner product Re int f conj(g) dgamma
    d, N2 = 3, 2000000
    zz = sample_gamma_std(rng, N2, d)
    al = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (2, 0, 0), (1, 1, 0), (0, 0, 3)]
    G = np.zeros((len(al), len(al)))
    for p, a in enumerate(al):
        fa = np.prod(zz.conj() ** np.array(a), axis=1) / math.sqrt(np.prod([math.factorial(t) for t in a]))
        for q, b in enumerate(al):
            fb = np.prod(zz.conj() ** np.array(b), axis=1) / math.sqrt(np.prod([math.factorial(t) for t in b]))
            G[p, q] = np.mean(fa * fb.conj()).real
    print(f"    Gram matrix of conj(z)^alpha/sqrt(alpha!) (MC, N={N2}): max |G - I| = {np.max(np.abs(G - np.eye(len(al)))):.3f}")


def R2(N=200000):
    print("(R2) finite range of the truncation: product chi(kappa_x) chi(kappa_y)")
    for m in (2, 3):
        d = m + 1
        for n, r in ((100, 1.0), (1000, 2.0), (10000, 3.0)):
            th0 = math.asin(2 * r / math.sqrt(n))
            for fac in (0.9, 0.99, 1.01, 1.2):
                ang = fac * 2 * th0
                x, y = rot_pair(d, ang)
                mid = unit(x + y)
                zs = []
                for c in (x, y, mid):
                    z, _, _ = sample_tilted(rng, n, c, N)
                    zs.append(z)
                z = np.concatenate(zs)
                ell, _ = top_eigvec(z)
                p = chi(kappa(x, ell, n, r)) * chi(kappa(y, ell, n, r))
                nz = np.count_nonzero(p)
                print(f"    m={m} n={n:5d} r={r}: delta/(2theta0)={fac:4.2f}  #z with product != 0: {nz:7d}  max product {p.max():.3e}")


def R3(N=400000):
    print("(R3) Cov F_r(x,y) = <Psi_x,Psi_y> versus (x.y)^n, x.y = cos(tau/sqrt n)")
    m, d = 2, 3
    for n in (100, 10000):
        for r in (1.0, 2.0, 3.0):
            th0 = math.asin(2 * r / math.sqrt(n))
            row = []
            for tau in (0.0, 0.5, 1.0, 2.0, 2 * math.sqrt(n) * th0 * 0.999, 2 * math.sqrt(n) * th0 * 1.001):
                x, y = rot_pair(d, tau / math.sqrt(n))
                z, w, zeta = sample_tilted(rng, n, x, N)
                ell, _ = top_eigvec(z)
                ratio = ((z @ y) / (z @ x)) ** n
                val = (ratio * chi(kappa(x, ell, n, r)) * chi(kappa(y, ell, n, r))).real
                row.append((tau, val.mean(), float(np.dot(x, y)) ** n))
            print(f"    n={n:5d} r={r}: " + "  ".join(f"tau={t:5.2f}: {a:+.4f} vs {b:.4f}" for t, a, b in row))


def R4(N=400000):
    print("(R4) Var G_r(x) = E_tilted (1-chi(kappa_x))^2")
    for m in (2, 4):
        d = m + 1
        c = np.zeros(d)
        c[0] = 1.0
        for n in (12, 50, 1000, 100000):
            out = []
            for r in (1.0, 1.5, 2.0, 2.5, 3.0):
                if r * r >= n:
                    out.append("     ---  ")
                    continue
                z, w, zeta = sample_tilted(rng, n, c, N)
                ell, _ = top_eigvec(z)
                k = kappa(c, ell, n, r)
                out.append(f"{np.mean((1 - chi(k)) ** 2):.2e}")
            print(f"    m={m} n={n:6d}: r=1,1.5,2,2.5,3 -> " + "  ".join(out))


def R5(N=400000):
    print("(R5) Lemma 7.4: |<Phi_x,Phi_y>| <= int|phi_x||phi_y| <= S(n,delta) = sum a^j b^(n-j) <= 3 exp(-n delta^2/(2pi^2))")
    worst1 = worst2 = 0.0
    for m in (2, 3):
        d = m + 1
        for n in (12, 40, 200, 1000):
            for delta in (0.05, 0.2, 0.5, 1.0, math.pi / 3, 1.3, math.pi / 2):
                x, y = rot_pair(d, delta)
                z, w, zeta = sample_tilted(rng, n, x, N)
                ratio = ((z @ y) / (z @ x)) ** n
                absint = np.abs(ratio).mean()  # int |phi_x||phi_y| dgamma
                a, b = math.cos(delta / 2) ** 2, math.sin(delta / 2) ** 2
                S = sum(a ** j * b ** (n - j) for j in range(n + 1))
                bound = 3 * math.exp(-n * delta ** 2 / (2 * math.pi ** 2))
                for r in (1.0, 2.0):
                    ell, _ = top_eigvec(z)
                    cov = (ratio * (1 - chi(kappa(x, ell, n, r))) * (1 - chi(kappa(y, ell, n, r)))).real.mean()
                    worst1 = max(worst1, abs(cov) / bound)
                worst2 = max(worst2, absint / S)
                if S > bound * (1 + 1e-12):
                    print("    VIOLATION of S <= bound", m, n, delta)
    print(f"    max |Cov G_r(x,y)| / (3 e^(-n delta^2/(2pi^2))) = {worst1:.3f};  max int|phi_x||phi_y| / S = {worst2:.3f}")


if __name__ == "__main__":
    R1()
    R2()
    R3()
    R4()
    R5()
