"""Constructor B, numerical check (N1) of Lemma C.

For F_delta = Re sum_{j=1}^N (e^{i alpha}/j) delta^{-j} E_j-Helmholtz polynomials centred at z*, u = F/phi, and the
NPS coefficient mu = m conj(u_z)/u_z, compute
    Q = |mu(z) - b (conj(zeta)/zeta)^{N-1}| / (delta/r + r),   zeta = z - z*, r = |zeta|, b = m(z*) e^{-2i alpha},
on random points with C delta <= r <= r_max, and report max Q.  Lemma C asserts Q <= A (explicit) on C_1 delta <= r <= r_1,
uniformly in N, alpha, delta.  All quantities are computed after dividing by delta^{-N} r^{N-1} (no overflow).
phi = NPS-normalized radial solution: J0(sqrt(lam)|z|) for lam > 0, I0(sqrt(-lam)|z|)/I0(sqrt(-lam)) for lam < 0.
Also: an independent finite-difference check of the closed formula for 2 d_z F_delta at small N.  Evidence only.
"""
import sys
import numpy as np
from scipy.special import j0, j1, i0, i1

rng = np.random.default_rng(20261210)
ZS = 0.3 + 0.1j
S_RAD = 0.5


def phi_radial(lam):
    if lam > 0:
        k = np.sqrt(lam)
        return (lambda rho: j0(k * rho)), (lambda rho: -k * j1(k * rho))
    k = np.sqrt(-lam)
    c = i0(k)
    return (lambda rho: i0(k * rho) / c), (lambda rho: k * i1(k * rho) / c)


def E_and_Ep(jmax, t, lam, nterms=12):
    """E_j(t), E_j'(t) for j = 0..jmax (rows) at the points t (columns), by the series of [P, (eq:helmholtz)]."""
    j = np.arange(jmax + 1)[:, None].astype(float)
    x = -lam * np.asarray(t)[None, :] / 4.0
    E = np.ones((jmax + 1, x.shape[1]))
    Ep = np.zeros_like(E)
    coef = np.ones((jmax + 1, 1))          # 1/(k! (j+1)_k)
    xk = np.ones_like(x)                    # x^k
    xkm1 = np.ones_like(x)                  # x^{k-1}
    for k in range(1, nterms):
        coef = coef / (k * (j + k))
        xkm1 = xk
        xk = xk * x
        E = E + coef * xk
        Ep = Ep + coef * k * xkm1 * (-lam / 4.0)
    return E, Ep


def mu_and_model(N, alpha, delta, r, th, lam):
    Phi, dPhi = phi_radial(lam)
    zeta = r * np.exp(1j * th)
    z = ZS + zeta
    E, Ep = E_and_Ep(N, r ** 2, lam)
    js = np.arange(1, N + 1)[:, None]
    y = delta / r                                            # (delta/r)
    powy = y[None, :] ** (N - js)                            # (delta/r)^{N-j}
    ph_lo = np.exp(-1j * (N - js) * th[None, :])            # phase of (delta/zeta)^{N-j} relative to (delta/r)^{N-j}
    Ej, Epj = E[1:], Ep[1:]
    br = Ej + (r ** 2)[None, :] * Epj / js + np.exp(-2j * alpha) * (r ** 2)[None, :] * np.exp(-2j * js * th[None, :]) * Epj / js
    onepR = np.sum(powy * ph_lo * br, axis=0)                # 1 + R
    Fz_hat = 0.5 * np.exp(1j * alpha) * np.exp(1j * (N - 1) * th) * onepR
    F_hat = np.real(np.sum((np.exp(1j * alpha) / js) * powy * np.exp(1j * js * th[None, :]) * r[None, :] * Ej, axis=0))
    rho = np.abs(z)
    ph = Phi(rho)
    phz = 0.5 * dPhi(rho) * np.conj(z) / rho
    uz_hat = Fz_hat / ph - F_hat * phz / ph ** 2
    m = (1 - ph ** 2) / (1 + ph ** 2)
    mu = m * np.conj(uz_hat) / uz_hat
    phs = Phi(abs(ZS))
    ms = (1 - phs ** 2) / (1 + phs ** 2)
    b = ms * np.exp(-2j * alpha)
    mu0 = b * np.exp(-2j * (N - 1) * th)
    return mu, mu0, onepR


def fd_check(lam):
    """Independent check of 2 d_z F_delta = e^{i alpha} delta^{-N} zeta^{N-1} (1+R) by central differences (small N)."""
    out = []
    for N in [1, 2, 3, 5, 8]:
        alpha, delta = 0.7, 0.3
        def F(z):
            zeta = z - ZS
            t = np.abs(zeta) ** 2
            E, _ = E_and_Ep(N, np.atleast_1d(t), lam)
            s = 0
            for j in range(1, N + 1):
                s = s + (np.exp(1j * alpha) / j) * delta ** (-j) * zeta ** j * E[j, 0]
            return np.real(s)
        r, th = 0.2, 1.1
        z = ZS + r * np.exp(1j * th)
        hh = 1e-5
        Fx = (F(z + hh) - F(z - hh)) / (2 * hh)
        Fy = (F(z + 1j * hh) - F(z - 1j * hh)) / (2 * hh)
        twoFz = Fx - 1j * Fy
        _, _, onepR = mu_and_model(N, alpha, delta, np.array([r]), np.array([th]), lam)
        formula = np.exp(1j * alpha) * delta ** (-N) * (r * np.exp(1j * th)) ** (N - 1) * onepR[0]
        out.append(f"  FD check lam={lam} N={N}: |2F_z(fd) - formula|/|formula| = {abs(twoFz - formula) / abs(formula):.2e}")
    return out


def G_const(lam):
    Phi, dPhi = phi_radial(lam)
    xs = np.linspace(-S_RAD / 2, S_RAD / 2, 401)
    X, Y = np.meshgrid(xs, xs)
    Z = ZS + X + 1j * Y
    msk = np.abs(Z - ZS) <= S_RAD / 2
    rho = np.abs(Z[msk])
    return float(np.max(np.abs(dPhi(rho)) / Phi(rho)))


if __name__ == "__main__":
    lams = [float(a) for a in sys.argv[1].split(",")] if len(sys.argv) > 1 else [0.5, -0.5, 3.0]
    Ns = [1, 2, 3, 5, 10, 30, 100, 300, 1000]
    deltas = [1e-2, 1e-3, 1e-6]
    lines = []
    for lam in lams:
        G = G_const(lam)
        a = 4 + 24 * G
        A = G + 4 * a
        Lam = abs(lam) / 4 * np.exp(abs(lam) / 4)
        Phi, _ = phi_radial(lam)
        phi_vals = Phi(np.linspace(0, 1, 1001))
        m_vals = (1 - phi_vals ** 2) / (1 + phi_vals ** 2)
        kphi = float(np.max(np.abs(m_vals)))
        C1 = max(4 * a, 4 * A / (1 - kphi ** 2))
        r1 = min(S_RAD / 2, 1 / (1 + 3 * Lam), 1 / (4 * a), (1 - kphi ** 2) / (4 * A))
        lines.append(f"lam={lam}: G={G:.4f}, a={a:.3f}, A(theory)={A:.3f}, k_phi={kphi:.4f}, C1={C1:.2f}, r1={r1:.5f}, "
                     f"beta=|m(z*)|={abs((1 - Phi(abs(ZS)) ** 2) / (1 + Phi(abs(ZS)) ** 2)):.5f}")
        lines += fd_check(lam)
        for N in Ns:
            row = []
            for delta in deltas:
                qmax_all, qmax_thr = 0.0, 0.0
                for alpha in rng.uniform(0, 2 * np.pi, 3):
                    nS = 4000
                    lo, hi = 2 * delta, 0.25
                    r = np.exp(rng.uniform(np.log(lo), np.log(hi), nS))
                    th = rng.uniform(0, 2 * np.pi, nS)
                    mu, mu0, _ = mu_and_model(N, alpha, delta, r, th, lam)
                    Q = np.abs(mu - mu0) / (delta / r + r)
                    qmax_all = max(qmax_all, float(np.max(Q)))
                    sel = (r >= C1 * delta) & (r <= r1)
                    if np.any(sel):
                        qmax_thr = max(qmax_thr, float(np.max(Q[sel])))
                row.append(f"d={delta:.0e}: maxQ[2d,0.25]={qmax_all:.3f} maxQ[C1 d,r1]={qmax_thr:.3f}")
            lines.append(f"  N={N:5d}  " + "  |  ".join(row))
    txt = "\n".join(lines)
    print(txt)
    with open(__file__.replace("rerun_check_lemmaC.py", "out_rerun_check_lemmaC.txt"), "w") as fh:
        fh.write(txt + "\n")
