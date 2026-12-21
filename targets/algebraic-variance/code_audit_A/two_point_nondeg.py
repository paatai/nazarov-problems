"""Two-point non-degeneracy of the 1-jet (f, grad f) near the diagonal (evidence for Prop 5.1 / Lemma 5.2).

Curated by Paata Ivanisvili.

Covariances are computed directly from the ambient kernels, in rescaled units
(g_d = d g, derivatives along g_d-unit vectors), with mpmath at 80 digits:

  (K) Kostlan on RP^2: Cov(f(x), f(y)) = (x.y)^n on the unit sphere, x, y in R^3.
  (T) O(d, 2d) on CP^1 x CP^1, real locus RP^1 x RP^1 (a torus): kernel
      cos^{n1}(t1 - s1) cos^{n2}(t2 - s2), n1 = d, n2 = 2d, separation in direction alpha.
  (BF) Bargmann-Fock limit exp(-|u - v|^2 / 2) on R^2.

For a pair (p, q) at rescaled distance rho we print det S_hat / rho^10 (m = 2, so 2m + 6 = 10)
and sigma_2 / rho^2, where S_hat = I - C^T C, C = A_p^{-1/2} Cov(J_p, J_q) A_q^{-1/2}, and
sigma_1 <= sigma_2 <= sigma_3 are its eigenvalues. Lemma 5.2 predicts both ratios bounded below,
uniformly in d >= d_1, as rho -> 0, with limit det S_hat / rho^10 -> det G_BF(0) / 144.
"""

import sys

import mpmath as mp

mp.mp.dps = 80


def schur_quantities(Sig):
    """Sig: 6x6 covariance of (J_p, J_q), J = (f, d_1 f, d_2 f). Returns (det S_hat, sigmas)."""
    A = Sig[0:3, 0:3]
    B = Sig[3:6, 3:6]
    Cpq = Sig[0:3, 3:6]

    def inv_sqrt(M):
        E, Q = mp.eigsy(M)
        D = mp.diag([1 / mp.sqrt(E[i]) for i in range(3)])
        return Q * D * Q.T

    Ai = inv_sqrt(A)
    Bi = inv_sqrt(B)
    C = Ai * Cpq * Bi
    S = mp.eye(3) - C.T * C
    S = (S + S.T) / 2
    E, _ = mp.eigsy(S)
    sig = sorted([E[i] for i in range(3)])
    return mp.det(S), sig


def kostlan_rp2(n, rho):
    """Kostlan degree n on S^2 (RP^2), points at rescaled distance rho (angle rho / sqrt(n))."""
    th = mp.mpf(rho) / mp.sqrt(n)
    x = mp.matrix([1, 0, 0])
    y = mp.matrix([mp.cos(th), mp.sin(th), 0])
    ex = [mp.matrix([0, 1, 0]), mp.matrix([0, 0, 1])]
    ey = [mp.matrix([-mp.sin(th), mp.cos(th), 0]), mp.matrix([0, 0, 1])]

    def dot(a, b):
        return sum(a[i] * b[i] for i in range(3))

    def cov(p, up, q, uq):
        """Cov(D_up f(p), D_uq f(q)); up/uq None means the value f."""
        t = dot(p, q)
        if up is None and uq is None:
            return t ** n
        if up is not None and uq is None:
            return n * t ** (n - 1) * dot(up, q)
        if up is None and uq is not None:
            return n * t ** (n - 1) * dot(p, uq)
        return n * (n - 1) * t ** (n - 2) * dot(up, q) * dot(p, uq) + n * t ** (n - 1) * dot(up, uq)

    pts = [(x, None), (x, ex[0]), (x, ex[1]), (y, None), (y, ey[0]), (y, ey[1])]
    Sig = mp.matrix(6, 6)
    for i, (p, up) in enumerate(pts):
        for j, (q, uq) in enumerate(pts):
            c = cov(p, up, q, uq)
            si = 1 if up is None else 1 / mp.sqrt(n)
            sj = 1 if uq is None else 1 / mp.sqrt(n)
            Sig[i, j] = c * si * sj
    return Sig


def torus_product(n1, n2, rho, alpha):
    """Kernel cos^{n1}(d1) cos^{n2}(d2) in angle coordinates; rescaled u_i = sqrt(n_i) * angle_i.
    q - p = rho * (cos alpha, sin alpha) in rescaled units."""
    ns = [n1, n2]
    dlt = [mp.mpf(rho) * mp.cos(alpha) / mp.sqrt(n1), mp.mpf(rho) * mp.sin(alpha) / mp.sqrt(n2)]

    def g(i, k, t):
        """k-th derivative of cos^{n_i}(t)."""
        n = ns[i]
        c, s = mp.cos(t), mp.sin(t)
        if k == 0:
            return c ** n
        if k == 1:
            return -n * c ** (n - 1) * s
        if k == 2:
            return n * (n - 1) * c ** (n - 2) * s ** 2 - n * c ** n
        raise ValueError

    def kder(a, t):
        """partial derivative of k(delta) = prod_i cos^{n_i}(delta_i), multi-index a, at delta = t."""
        return g(0, a[0], t[0]) * g(1, a[1], t[1])

    # J = (f, d_1 f, d_2 f) with rescaled derivatives (1/sqrt(n_i)) d/dtheta_i.
    # Cov(D^a f(p), D^b f(q)) = (-1)^{|a|} k^{(a+b)}(q - p).
    idx = [(0, 0), (1, 0), (0, 1)]
    scale = [1, 1 / mp.sqrt(n1), 1 / mp.sqrt(n2)]
    Sig = mp.matrix(6, 6)
    for i in range(6):
        for j in range(6):
            a = idx[i % 3]
            b = idx[j % 3]
            if i < 3 and j < 3:
                t = [0, 0]
            elif i >= 3 and j >= 3:
                t = [0, 0]
            elif i < 3:
                t = dlt
            else:
                t = [-dlt[0], -dlt[1]]
            tot = [a[0] + b[0], a[1] + b[1]]
            Sig[i, j] = (-1) ** (a[0] + a[1]) * kder(tot, t) * scale[i % 3] * scale[j % 3]
    return Sig


def bargmann_fock(rho):
    v = [mp.mpf(rho), mp.mpf(0)]
    E = mp.e ** (-mp.mpf(rho) ** 2 / 2)
    Sig = mp.matrix(6, 6)
    for i in range(3):
        Sig[i, i] = 1
        Sig[i + 3, i + 3] = 1
    # Cov(F(0), F(v)) = E; Cov(d_i F(0), F(v)) = v_i E; Cov(F(0), d_j F(v)) = -v_j E;
    # Cov(d_i F(0), d_j F(v)) = (delta_ij - v_i v_j) E.
    Sig[0, 3] = E
    for i in range(2):
        Sig[1 + i, 3] = v[i] * E
        Sig[0, 4 + i] = -v[i] * E
        for j in range(2):
            Sig[1 + i, 4 + j] = ((1 if i == j else 0) - v[i] * v[j]) * E
    for i in range(3):
        for j in range(3):
            Sig[3 + j, i] = Sig[i, 3 + j]
    return Sig


def det_G_bf():
    """det of Cov(F, d_e F, d_e' F, d_e d_e' F, d_e^2 F, d_e^3 F)(0) for BF: moments of N(0, I_2)."""
    # Cov(D^a F(0), D^b F(0)) = i^{|a|} (-i)^{|b|} E[lam^{a+b}], lam ~ N(0, I_2).
    al = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (3, 0)]

    def mom(k):
        if k % 2:
            return 0
        r = 1
        for t in range(k - 1, 0, -2):
            r *= t
        return r

    G = mp.matrix(6, 6)
    for i, a in enumerate(al):
        for j, b in enumerate(al):
            val = mp.mpc(0, 1) ** (a[0] + a[1]) * mp.mpc(0, -1) ** (b[0] + b[1]) * mom(a[0] + b[0]) * mom(a[1] + b[1])
            G[i, j] = mp.re(val)
    return mp.det(G)


def main():
    out = []
    dG = det_G_bf()
    out.append("det G_BF(0) = %s ; predicted lim det S_hat / rho^10 = det G_BF(0) / 144 = %s"
               % (mp.nstr(dG, 12), mp.nstr(dG / 144, 12)))
    rhos = ["0.001", "0.01", "0.1", "0.3", "1", "2", "3"]
    out.append("")
    out.append("(BF) Bargmann-Fock")
    out.append("rho        detS/rho^10      sig1/rho^6      sig2/rho^2      sig3/rho^2")
    for r in rhos:
        dS, s = schur_quantities(bargmann_fock(r))
        rr = mp.mpf(r)
        out.append("%-8s %15s %15s %15s %15s" % (r, mp.nstr(dS / rr ** 10, 8), mp.nstr(s[0] / rr ** 6, 8),
                                                 mp.nstr(s[1] / rr ** 2, 8), mp.nstr(s[2] / rr ** 2, 8)))
    out.append("")
    out.append("(K) Kostlan on RP^2, degree n")
    out.append("n        rho        detS/rho^10      sig1/rho^6      sig2/rho^2")
    for n in [3, 4, 6, 10, 30, 100, 1000, 10 ** 5]:
        for r in rhos:
            if mp.mpf(r) / mp.sqrt(n) >= mp.pi / 2:
                continue
            dS, s = schur_quantities(kostlan_rp2(n, r))
            rr = mp.mpf(r)
            out.append("%-8d %-8s %15s %15s %15s" % (n, r, mp.nstr(dS / rr ** 10, 8), mp.nstr(s[0] / rr ** 6, 8),
                                                     mp.nstr(s[1] / rr ** 2, 8)))
    out.append("")
    out.append("(T) O(d,2d) on CP^1 x CP^1, real torus; direction alpha of q - p in rescaled units")
    out.append("d        alpha     rho        detS/rho^10      sig1/rho^6      sig2/rho^2")
    for d in [2, 5, 20, 100, 1000]:
        for al_deg in [0, 30, 45, 60, 90]:
            al = mp.pi * al_deg / 180
            for r in ["0.001", "0.01", "0.1", "1"]:
                dS, s = schur_quantities(torus_product(d, 2 * d, r, al))
                rr = mp.mpf(r)
                out.append("%-8d %-8d %-8s %15s %15s %15s" % (d, al_deg, r, mp.nstr(dS / rr ** 10, 8),
                                                              mp.nstr(s[0] / rr ** 6, 8), mp.nstr(s[1] / rr ** 2, 8)))
    text = "\n".join(out)
    print(text)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
