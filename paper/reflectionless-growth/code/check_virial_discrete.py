"""Numerical check (evidence only, not proof) for the paper
"Isolated clusters and gaps in reflectionless measures for Riesz transforms".

(A) Lemma 3.1 and Proposition A on finite atomic measures with a gap (diagonal terms set to 0,
    consistent with H(x,x) = 0): the pairing <R(f_k mu),1>_mu computed from definition (1.1)
    (with two different admissible cut-offs psi) must equal -1/2 E_{jk} - N_{jk} for every (j,k),
    see Remark 3.3(a).  For a reflectionless measure the left side is 0, which is (1.3).
    Atomic measures are not nice; this only tests signs and factors.

(B) Cross energy X of Proposition 7.1 for the Lebesgue measure on a 2-plane (s = 2), p on the
    plane, rho = 1: X grows linearly in rho2, i.e. X is of order rho^s rho2, not rho^{s+1}
    (Remark 7.4).  Also printed: both sides of inequality (7.3), with mu(B(p,2rho)) = 4 pi rho^2
    and S(p, rho2/2) = pi.
"""
import numpy as np

rng = np.random.default_rng(1)


def K(w, s):
    r = np.linalg.norm(w, axis=-1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        out = w / r ** (s + 1)
    out[np.isnan(out)] = 0.0
    out[np.isinf(out)] = 0.0
    return out


def radial_cutoff(x, p, r_in, r_out):
    t = np.linalg.norm(x - p, axis=-1)
    return np.clip((r_out - t) / (r_out - r_in), 0.0, 1.0)


def pairing(X, w, f, psi, s):
    """<R(f mu), 1>_mu = <R(f mu), psi>_mu + ∫ R(f mu)(1-psi) dmu   (vector)."""
    D = X[:, None, :] - X[None, :, :]  # x_i - x_j
    Kij = K(D, s)  # K(x_i - x_j), zero on diagonal
    H = 0.5 * (f[None, :] * psi[:, None] - psi[None, :] * f[:, None])  # H(x_i, x_j)
    first = np.einsum("ijd,ij,i,j->d", Kij, H, w, w)
    Rf = np.einsum("ijd,j,j->id", Kij, f, w)  # R(f mu)(x_i)
    second = np.einsum("id,i,i->d", Rf, (1 - psi), w)
    return first + second


def test_A(d=4, s=1.7, n_c=60, n_f=200, rho1=1.0, rho2=3.0):
    p = rng.normal(size=d)
    # cluster in closed ball B(p, rho1), far points in |x-p| >= rho2
    u = rng.normal(size=(n_c, d)); u /= np.linalg.norm(u, axis=1, keepdims=True)
    Xc = p + u * (rho1 * rng.uniform(0, 1, size=(n_c, 1)) ** (1 / d))
    v = rng.normal(size=(n_f, d)); v /= np.linalg.norm(v, axis=1, keepdims=True)
    Xf = p + v * (rho2 * (1 + rng.exponential(2.0, size=(n_f, 1))))
    X = np.vstack([Xc, Xf])
    w = rng.uniform(0.5, 1.5, size=n_c + n_f)
    wc = w[:n_c]
    m = (wc[:, None] * Xc).sum(0) / wc.sum()
    # E tensor and N
    Dc = Xc[:, None, :] - Xc[None, :, :]
    rc = np.linalg.norm(Dc, axis=-1)
    with np.errstate(divide="ignore", invalid="ignore"):
        wt = np.where(rc > 0, rc ** (-s - 1), 0.0)
    E = np.einsum("ija,ijb,ij,i,j->ab", Dc, Dc, wt, wc, wc)
    G = (K(Xc[:, None, :] - Xf[None, :, :], s) * w[n_c:][None, :, None]).sum(1) - (
        K(m[None, :] - Xf, s) * w[n_c:][:, None]).sum(0)[None, :]
    N = np.einsum("ia,ib,i->ab", G, Xc - m, wc)
    eta = (rho2 - rho1) / 3
    theta1 = radial_cutoff(X, p, rho1, rho1 + eta)  # = 1_C on the support
    worst = 0.0
    for psi_choice in range(2):
        if psi_choice == 0:
            psi = radial_cutoff(X, p, rho1 + 2 * eta, rho2)  # theta_2 of the proof
        else:
            # a different admissible cut-off: equal to 1 far into the far region
            psi = radial_cutoff(X, p, 4 * rho2, 9 * rho2)
        for k in range(d):
            f = (X[:, k] - m[k]) * theta1
            assert abs((f * w).sum()) < 1e-10
            P = pairing(X, w, f, psi, s)
            pred = -0.5 * E[:, k] - N[:, k]
            worst = max(worst, np.abs(P - pred).max() / (np.abs(pred).max() + 1e-300))
    return worst


def test_B(rho=1.0, s=2.0, n=1600):
    """Flat plane, p on plane: X = ∬_{Ω², ψx≠ψy} |x−y|^{1−s} by Monte Carlo, for several rho2."""
    out = []
    for rho2 in [8.0, 16.0, 32.0, 64.0]:
        R = rho2 / 2
        # importance: sample x in annulus-ish region where 0<psi<1 OR the pair (inner, outer)
        # Use exact decomposition: pairs with a point in A={rho<|x|<2rho} (2 * ∫_A ∫_Ω),
        # minus double count of A×A, plus 2 * (inner × (Ω∖B(2rho))).
        M = 400000
        def unif_disc(rmin, rmax, M):
            r = np.sqrt(rng.uniform(rmin ** 2, rmax ** 2, M)); th = rng.uniform(0, 2 * np.pi, M)
            return np.stack([r * np.cos(th), r * np.sin(th)], 1), np.pi * (rmax ** 2 - rmin ** 2)
        xa, VA = unif_disc(rho, 2 * rho, M)
        yo, VO = unif_disc(0, R, M)
        t1 = 2 * VA * VO * np.mean(np.linalg.norm(xa - yo, axis=1) ** (1 - s))
        xa2, _ = unif_disc(rho, 2 * rho, M)
        # A×A pairs with psi(x)=psi(y) have measure zero, so A×A counted twice in t1 -> subtract once
        tAA = VA * VA * np.mean(np.linalg.norm(xa - xa2, axis=1) ** (1 - s))
        xi, VI = unif_disc(0, rho, M)
        yout, VOUT = unif_disc(2 * rho, R, M)
        t2 = 2 * VI * VOUT * np.mean(np.linalg.norm(xi - yout, axis=1) ** (1 - s))
        X = t1 - tAA + t2
        lhs = 0.5 * (2 * rho) ** (1 - s) * (np.pi * rho ** 2) ** 2
        last = s * (s + 1) * 2 ** (s + 4) * rho ** 2 * (np.pi * 4 * rho ** 2) * np.pi / rho2
        out.append((rho2, X, X / rho2, lhs, 2.25 * X + last))
    return out


if __name__ == "__main__":
    for (d, s) in [(3, 1.3), (4, 1.7), (5, 2.5), (6, 3.9)]:
        print("A: d=%d s=%.1f  max rel. mismatch pairing vs -E/2-N: %.2e" % (d, s, test_A(d=d, s=s)))
    for rho2, X, Xr, lhs, rhs in test_B():
        print("B: rho2=%5.1f  X=%9.3f  X/rho2=%.3f   (7.3): LHS=%.3f <= RHS=%.1f" % (rho2, X, Xr, lhs, rhs))
