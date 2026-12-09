"""Hostile audit C: independent implementation of the global twisted MPS dual of Theorem G (constructor_C.md, sec. 3)
and of the segment dual of Theorem H, testing every intermediate bound separately.

Grid: midpoint rule on I with M points; analytic completion psi^natural by the FFT mask (1, 2, ..., 2, 1, 0, ..., 0).
For lambda in Lambda_J (y = rank, 2^J <= y < 2^{J+1}) the error y*(int e_lambda T - u_lambda/y) splits as
  A = y * sum_{j>=J} int e_lambda f_j (g_j phi_j - 1)                 claimed |A| <= 4 sqrt2 beta = 8 kM eta + 4 eps
  B = y * sum_{j>=J} sum_{mu in Lambda_j, mu != lambda} (u_mu/x) s(lambda-mu)  (exact)
  C = y * sum_{j<J} int e_lambda f_j g_j phi_j                          claimed |B| + |C| <= kappa*(7+2log2+12L+4L^2)
Also: ||f_j||_2 <= sqrt2 2^{-j/2}, ||g_j - 1||_2 <= sqrt2 kM eta 2^{-j/2}, ||phi_j - 1||_2 <= (eps/sqrt2) 2^{-j/2}, |T| <= E_eta,
the contour identity (lower pieces) cross-checked against quadrature, and for Theorem H the leakages vs Lup, Ldown'.
"""
import numpy as np, sys, time

kM = 2 + np.sqrt(2)
M = 2 ** 19
t = -0.5 + (np.arange(M) + 0.5) / M
z = np.exp(2j * np.pi * t)
mask = np.zeros(M)
mask[0] = 1.0
mask[1:M // 2] = 2.0
mask[M // 2] = 1.0


def natural(psi):
    return np.fft.ifft(np.fft.fft(psi) * mask)


def pair(lams, V, chunk=16):
    """int_I e_lambda V for each lambda (midpoint rule)."""
    out = np.empty(len(lams), complex)
    for s in range(0, len(lams), chunk):
        E = np.exp(2j * np.pi * np.outer(lams[s:s + chunk], t))
        out[s:s + chunk] = E @ V / M
    return out


def sfun(x):
    return np.sinc(x)  # sin(pi x)/(pi x)


def build_dual(lam, R, u, eta, eps):
    """dyadic pieces by rank R (ranks in the big set), f_j, h_j, g_j, phi_j on the grid"""
    J = np.floor(np.log2(R)).astype(int)
    js = np.unique(J)
    f = {}
    for j in js:
        sel = J == j
        f[j] = np.zeros(M, complex)
        for s in range(0, sel.sum(), 16):
            idx = np.where(sel)[0][s:s + 16]
            f[j] += np.exp(-2j * np.pi * np.outer(t, lam[idx])) @ (u[idx] / R[idx])
    h = {j: natural(np.abs(f[j])) for j in js}
    g, phi = {}, {}
    for j in js:
        acc = np.zeros(M, complex)
        for r in js:
            if r > j:
                acc += h[r]
        g[j] = np.exp(-eta * acc)
        d = eps ** 2 * 2.0 ** (-j)
        phi[j] = (1 + z) / (1 + z + d) if eps > 0 else np.ones(M)
    return J, js, f, h, g, phi


def l2(F):
    return np.sqrt(np.mean(np.abs(F) ** 2))


def theorem_G_test(name, lam, u, kap, eta, eps, out):
    N = len(lam)
    R = np.arange(1, N + 1)
    J, js, f, h, g, phi = build_dual(lam, R, u, eta, eps)
    E = 1 / (1 - np.exp(-eta))
    beta = np.sqrt(2) * kM * eta + eps / np.sqrt(2)
    L = np.log(1 / eps)
    Sbound = 7 + 2 * np.log(2) + 12 * L + 4 * L * L
    T = sum(f[j] * g[j] * phi[j] for j in js)
    # intermediate norm bounds (worst ratio over j)
    rf = max(l2(f[j]) / (np.sqrt(2) * 2.0 ** (-j / 2)) for j in js)
    rg = max(l2(g[j] - 1) / (np.sqrt(2) * kM * eta * 2.0 ** (-j / 2)) for j in js)
    rp = max(l2(phi[j] - 1) / ((eps / np.sqrt(2)) * 2.0 ** (-j / 2)) for j in js) if eps > 0 else 0
    rgp = max(l2(g[j] * phi[j] - 1) / (beta * 2.0 ** (-j / 2)) for j in js)
    # A, B, C per lambda
    A = np.zeros(N, complex)
    C = np.zeros(N, complex)
    B = np.zeros(N, complex)
    for Jb in js:
        sel = np.where(J == Jb)[0]
        DJ = sum(f[j] * (g[j] * phi[j] - 1) for j in js if j >= Jb)
        A[sel] = R[sel] * pair(lam[sel], DJ)
        lower = [j for j in js if j < Jb]
        if lower:
            UJ = sum(f[j] * g[j] * phi[j] for j in lower)
            C[sel] = R[sel] * pair(lam[sel], UJ)
        up = np.where(J >= Jb)[0]
        for i in sel:
            mus = up[up != i]
            B[i] = R[i] * np.sum(u[mus] / R[mus] * sfun(lam[i] - lam[mus]))
    tot = R * pair(lam, T) - u
    resid = np.max(np.abs(tot - (A + B + C)))
    out.write("%-34s kap=%-6g eta=%-6g eps=%-6g | sup|T|=%6.3f (E=%7.2f) | ||f_j||/bd<=%.3f ||g_j-1||/bd<=%.3f "
              "||phi_j-1||/bd<=%.3f ||g phi-1||/bd<=%.3f\n" % (name, kap, eta, eps, np.abs(T).max(), E, rf, rg, rp, rgp))
    out.write("%-34s   max|A|=%.4f (bd %.4f)  max(|B|+|C|)=%.4f (bd kappa*S=%.4f, ratio %.3f)  max total=%.4f (bd rho0=%.4f)"
              "  [decomposition residual %.1e]\n" % ("", np.abs(A).max(), 4 * np.sqrt(2) * beta, np.max(np.abs(B) + np.abs(C)),
                                                     kap * Sbound, np.max(np.abs(B) + np.abs(C)) / max(kap * Sbound, 1e-300),
                                                     np.abs(tot).max(), 4 * np.sqrt(2) * beta + kap * Sbound, resid))
    out.flush()
    return J, js, f, g, phi, T


def contour_check(lam, u, eta, eps, out, nr=20001):
    """lower-piece pairing int_I e_{s} g_j phi_j for one pair, by quadrature and by the contour identity"""
    N = len(lam)
    R = np.arange(1, N + 1)
    J, js, f, h, g, phi = build_dual(lam, R, u, eta, eps)
    j = js[2]
    lamb, mu = lam[-1], lam[2 ** j]  # mu in Lambda_j, lamb in the top block
    s = lamb - mu
    V = g[j] * phi[j]
    q = pair(np.array([s]), V)[0]
    # analytic extension at z = -r: psi^natural(z) = sum_{n>=0} m_n psihat(n) z^n
    acc = np.zeros(M, complex)
    for r in js:
        if r > j:
            acc += np.abs(f[r])
    co = np.fft.fft(acc) / M * np.exp(-2j * np.pi * np.arange(M) * t[0])  # psihat(n) for n = 0..M-1 (n < M/2 used)
    nmax = 4096
    cn = co[:nmax] * mask[:nmax]
    r = np.linspace(0, 1, nr)[:-1]
    r = 0.5 * (r + r + 1.0 / (nr - 1))
    pw = np.polynomial.polynomial.polyval(-r, cn)
    d = eps ** 2 * 2.0 ** (-j)
    Vr = np.exp(-eta * pw) * (1 - r) / (1 - r + d)
    cint = np.sin(np.pi * s) / np.pi * np.sum(r ** (s - 1) * Vr) / (nr - 1)
    out.write("contour identity check (piece j=%d, s=%.6f): quadrature %.6e%+.6ej, contour %.6e%+.6ej\n" %
              (j, s, q.real, q.imag, cint.real, cint.imag))


def theorem_H_test(name, lam_minus, gam, lam_plus_theta, nplus, u, kap, eta, eps, out, extra_plus=None):
    ell = len(lam_minus)
    m = len(gam)
    R = ell + np.arange(1, m + 1)
    J, js, f, h, g, phi = build_dual(gam, R, u, eta, eps)
    T = sum(f[j] * g[j] * phi[j] for j in js)
    E = 1 / (1 - np.exp(-eta))
    beta = np.sqrt(2) * kM * eta + eps / np.sqrt(2)
    L = np.log(1 / eps)
    rho0 = 4 * np.sqrt(2) * beta + kap * (7 + 2 * np.log(2) + 12 * L + 4 * L * L)
    Lup = (1 / eps ** 2 + 2 * np.log(1 / eps) + 2.47) / np.pi
    Ldn = 0.8420 + 2 * kM * beta
    rel = np.abs(R * pair(gam, T) - u).max()
    # upward leakage onto theta + {n0, ..., n0 + nplus - 1}, n0 >= gamma_m + 1, via one FFT
    th = lam_plus_theta
    n0 = int(np.ceil(gam[-1] + 1 - th))
    F = T * np.exp(2j * np.pi * th * t)
    co = np.fft.fft(F) / M  # sum_k F(t_k) e^{-2 pi i n k/M}/M
    n = np.arange(n0, n0 + nplus)
    # int_I e_{n} F = (1/M) sum_k F(t_k) e(n t_k) = e(n t_0) * conj-index of fft
    vals = co[(-n) % M] * np.exp(2j * np.pi * n * t[0])
    up = np.cumsum(np.abs(vals))
    up_extra = 0.0
    if extra_plus is not None:
        up_extra = np.sum(np.abs(pair(extra_plus, T)))
    dn = np.sum(np.abs(pair(lam_minus, T))) if ell > 0 else 0.0
    T0 = sum(f[j] for j in js)
    dn0 = np.sum(np.abs(pair(lam_minus, T0))) if ell > 0 else 0.0
    out.write("%-30s ell=%d m=%d kap=%g eta=%g eps=%g | sup|T|=%.3f (E=%.1f) | max rel err=%.4f (rho0=%.4f) | "
              "up-leak(theta=%.3f, %d pts)=%.4f [partial at 2^8,2^11: %.4f %.4f]%s (Lup=%.3f) | down-leak=%.4f "
              "(T0 part %.4f) (Ldown'=%.4f)\n" % (name, ell, m, kap, eta, eps, np.abs(T).max(), E, rel, rho0, th, nplus,
                                                 up[-1], up[min(255, nplus - 1)], up[min(2047, nplus - 1)],
                                                 "" if extra_plus is None else " + random-above %.4f" % up_extra, Lup, dn,
                                                 dn0, Ldn))
    out.flush()


if __name__ == "__main__":
    rng = np.random.default_rng(2026)
    out = open(sys.argv[1] if len(sys.argv) > 1 else "dual_indep.txt", "w")
    N = 256
    j = np.arange(1, N + 1)
    gaps = rng.integers(1, 4, N - 1)
    nsp = np.concatenate([[0], np.cumsum(gaps)])
    phases = {"random": np.exp(2j * np.pi * rng.random(N)), "alternating": (-1.0) ** j, "ones": np.ones(N)}
    t0 = time.time()
    out.write("== Theorem G: component bounds (any eta, eps; the inequalities must hold even when rho0 > 1) ==\n")
    for kap in [1e-3, 1e-2, 5e-2]:
        sets = {"j-1+k log j": (j - 1) + kap * np.log(j),
                "sparse n_j + k log j": nsp + kap * np.log(j),
                "2(j-1) - k log j (decreasing)": 2 * (j - 1) - kap * np.log(j)}
        for sname, lam in sets.items():
            assert np.all(np.diff(lam) >= 1 - 1e-12)
            for pname, u in phases.items():
                for (eta, eps) in [(0.03, 0.1), (0.0148, 0.0119) if kap == 1e-3 else (0.03, 0.3)]:
                    theorem_G_test("%s / %s" % (sname, pname), lam, u, kap, eta, eps, out)
        # adversarial phases for one lambda: align the B-part signs for the median rank
        lam = (j - 1) + kap * np.log(j)
        i0 = 180
        uadv = np.sign(sfun(lam[i0] - lam)).astype(complex)
        uadv[uadv == 0] = 1
        theorem_G_test("j-1+k log j / adversarial(rank 181)", lam, uadv, kap, 0.03, 0.1, out)
    out.write("time %.0fs\n" % (time.time() - t0))
    lam = (j - 1) + 0.01 * np.log(j)
    contour_check(lam, phases["alternating"], 0.03, 0.1, out)
    out.write("== Theorem H: segment dual, leakages ==\n")
    ell, m = 64, 192
    lam_minus = 0.5 + np.arange(ell)  # ell points in 1/2 + Z below
    for kap in [1e-3, 1e-2]:
        rk = ell + np.arange(1, m + 1)
        gam = ell + 1.0 + np.arange(m) + kap * np.log(rk)  # starts >= lam_minus[-1] + 1
        assert gam[0] >= lam_minus[-1] + 1
        for pname, u in [("alternating", (-1.0) ** np.arange(m)), ("random", np.exp(2j * np.pi * rng.random(m)))]:
            for (eta, eps) in [(0.03, 0.25), (0.0079, 0.0845)]:
                extra = gam[-1] + 1 + np.cumsum(rng.uniform(1, 2.5, 300))
                theorem_H_test("seg / %s" % pname, lam_minus, gam, 0.5, 4096, u, kap, eta, eps, out, extra_plus=extra)
    # ell = 0 and a bottom-heavy segment with sparse twisted frequencies
    gam = nsp[:m] + 1e-3 * np.log(np.arange(1, m + 1))
    theorem_H_test("bottom seg / alternating", np.array([]), gam, 0.5, 4096, (-1.0) ** np.arange(m), 1e-3, 0.03, 0.25, out)
    out.write("total time %.0fs\n" % (time.time() - t0))
    out.close()
