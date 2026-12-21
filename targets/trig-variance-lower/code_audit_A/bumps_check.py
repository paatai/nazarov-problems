"""Audit numerics (evidence only): the bumps of Lemma 4.3 and (H5), m = 2, with a cutoff different from the constructor's.

chi(lam) = psi(lam_1) psi(lam_2), psi(s) = exp(-1/(1-(8s)^2)) on |s| < 1/8 (support in the square [-1/8,1/8]^2, inside
{|lam| <= 1/4} as Lemma 4.3 requires).  Everything factorises: Phi_c(u) = phi1(u_1 - c_1) phi1(u_2 - c_2).

Reports, for sites on the lattice rho' Z^2 / 2 pi L Z^2:
- the exact operator norm of the Gram matrix G (G is a 2-D circulant, so its spectrum is a product of 1-D DFTs) and the
  Schur row-sum bound;
- the C^3 tail sum of (H5)(iv) and the C^2 site sum of (H5)(iii) (sup over a grid), and int |Phi_c| over the torus;
- min of Phi_c(c+v) on |v| <= 4;
- the exactness of Poisson summation (Lemma 4.3(a)): max |finite trigonometric sum - periodised Fourier transform|.
"""
import numpy as np

QS = np.linspace(-1 / 8, 1 / 8, 40001)[1:-1]
DQ = QS[1] - QS[0]


def psi(s):
    s = np.asarray(s, dtype=float)
    out = np.zeros_like(s)
    inside = np.abs(8 * s) < 1
    out[inside] = np.exp(-1.0 / (1.0 - (8 * s[inside]) ** 2))
    return out


def psi_hat(y, power=1):
    """int psi(l)^power e^{i l y} dl (real, even), by the trapezoid rule (psi is flat at the ends)."""
    w = psi(QS) ** power
    return np.cos(np.outer(np.atleast_1d(y), QS)) @ w * DQ


def setup(L):
    k = np.arange(-L, L + 1)
    w = psi(k / L)
    keep = w > 0
    return k[keep].astype(float), w[keep]


def phi1(t, L, deriv=0):
    """1-D factor of Phi_0 and its derivatives: s_L^{-1} sum_k psi(k/L) (ik/L)^deriv e^{ikt/L} (real part)."""
    k, w = setup(L)
    sL = w.sum()
    z = (np.exp(1j * np.outer(np.atleast_1d(t), k) / L) * (w * (1j * k / L) ** deriv)).sum(1) / sL
    return z.real


def run(L, rho, cutoff):
    k, w = setup(L)
    sL = w.sum()
    if cutoff == "cube":
        D = (2 * L + 1) ** 2
    else:
        r = np.arange(-L, L + 1)
        D = int(((r[:, None] ** 2 + r[None, :] ** 2) <= L * L).sum())
    nL = int(np.floor(2 * np.pi * L / rho))
    rp = 2 * np.pi * L / nL
    a = np.arange(nL)
    amin = (a + nL // 2) % nL - nL // 2
    g1 = (np.exp(1j * np.outer(rp * a, k) / L) * w ** 2).sum(1).real  # g1(rho' a)
    pref = D / sL ** 4  # S_L = sL^2
    spec = np.abs(np.fft.fft(g1))
    G_norm = pref * spec.max() ** 2
    row = pref * (np.abs(g1).sum()) ** 2
    G_diag = pref * g1[0] ** 2
    # C^3 tail (iv), bounded above by using the square [-3,3]^2 instead of the disc: for each 1-D offset rho' p and
    # derivative order d, S_d(p) = sup_{|v|<=3} |phi1^{(d)}(v - rho' p)|; tail <= sum_{(p,q)!=0} max_{d1+d2<=3} S_d1(p) S_d2(q)
    t = np.linspace(-3, 3, 121)
    S = np.array([[np.abs(phi1(t - rp * p, L, d)).max() for p in amin] for d in range(4)])  # (4, nL)
    tail3 = 0.0
    tail0 = 0.0
    for ip in range(nL):
        for iq in range(nL):
            if amin[ip] == 0 and amin[iq] == 0:
                continue
            tail3 += max(S[d1, ip] * S[d2, iq] for d1 in range(4) for d2 in range(4 - d1))
            tail0 += S[0, ip] * S[0, iq]
    # (iii): sup_x sum_j max_{|alpha|<=2} |d^alpha Phi_{c_j}(x)|, x on a grid of the cell around c_0 (factorised)
    xs = np.linspace(-rp / 2, rp / 2, 9)
    site_sum = 0.0
    for x in xs:
        F1 = np.array([np.abs(phi1(x - rp * amin, L, d)) for d in range(3)])  # (3, nL)
        for y in xs:
            F2 = np.array([np.abs(phi1(y - rp * amin, L, d)) for d in range(3)])
            tot = np.zeros((nL, nL))
            for d1 in range(3):
                for d2 in range(3 - d1):
                    tot = np.maximum(tot, np.outer(F1[d1], F2[d2]))
            site_sum = max(site_sum, tot.sum())
    # int |Phi_c| over the torus (product of 1-D integrals over a period 2 pi L)
    tt = np.linspace(-np.pi * L, np.pi * L, 40 * L + 1)
    l1 = (np.abs(phi1(tt, L)).sum() * (tt[1] - tt[0])) ** 2
    # min on |v| <= 4
    t4 = np.linspace(-4, 4, 41)
    V4 = np.array([[x, y] for x in t4 for y in t4 if x * x + y * y <= 16])
    pmin = (phi1(V4[:, 0], L) * phi1(V4[:, 1], L)).min()
    return dict(J=nL ** 2, G_norm=G_norm, row=row, G_diag=G_diag, tail3=tail3, tail0=tail0, site=site_sum, l1=l1,
                pmin=pmin)


def poisson_check(L):
    k, w = setup(L)
    sL = w.sum()
    t = np.linspace(-np.pi * L, np.pi * L, 801)
    direct = phi1(t, L)
    per = sum(psi_hat(t - 2 * np.pi * L * n) for n in range(-3, 4)) * L / sL
    sL_formula = L * sum(psi_hat(np.array([2 * np.pi * L * n]))[0] for n in range(-3, 4))
    return np.abs(direct - per).max(), abs(sL - sL_formula) / sL


if __name__ == "__main__":
    for L in [16, 64, 256]:
        e1, e2 = poisson_check(L)
        print(f"Poisson summation L={L}: max|sum - periodised FT| = {e1:.1e}, rel. error of S_L formula = {e2:.1e}", flush=True)
    for cutoff in ["cube", "ball"]:
        for L, rho in [(32, 16), (64, 16), (64, 32), (128, 32), (128, 64), (256, 64)]:
            r = run(L, rho, cutoff)
            print(f"{cutoff} L={L} rho={rho} J={r['J']}: ||G||={r['G_norm']:.3f} (Schur row sum {r['row']:.3f}, G_ii={r['G_diag']:.3f}); "
                  f"C3-tail={r['tail3']:.3e} (C0 part {r['tail0']:.3e}); site sum C2={r['site']:.3f}; int|Phi|={r['l1']:.2f}; "
                  f"min_B4 Phi={r['pmin']:.3f}", flush=True)
