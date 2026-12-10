"""Hostile audit B: the mechanism of Theorem 1 with the TRUE NPS coefficient (evidence only).

code_B/fft_scale.py uses the blow-up limit b*nu_N.  Here the coefficient is the actual
    mu(zeta) = mu_{F_delta}(z* + delta*zeta) = m(z) conj(u_z)/u_z,   u = F_delta/phi,  z = z* + delta*zeta,
with F_delta = Re sum_{j<=N} (e^{i alpha}/j) delta^{-j} E_j-Helmholtz terms (lambda = 1), phi = 2 J0(|z|) (beta = |m(z*)| ~ 0.58,
k_phi = 0.6), cut off smoothly at |zeta| = R .. 1.25R.  So the O(r) errors of Lemma C (variation of m and phi, Helmholtz terms) are
present, at r = delta|zeta| up to 1.25 R delta.  The principal solution Phi is computed by the periodic FFT Beltrami solver
(sigma = mu(1 + S sigma), Neumann iteration; own implementation).  Reported:
    S(rho) = max_{|zeta|<=rho} |Phi(zeta) - Phi(0)| / rho,   rho = 1, 2, 4, ..., R,
i.e. the analogue of lambda_delta (rho = 1) and of the scale factor at the outer scale (rho = R).  Theorem 1's mechanism predicts
S(1)/S(R) bounded below uniformly in N, alpha and delta.  Usage: python3 scale_true_coeff.py N alpha delta R n
"""
import sys
import time
import numpy as np
import scipy.fft as sfft
from scipy.special import j0, j1

LAM = 1.0
CPHI = 2.0
ZS = 0.3 + 0.1j


def E_and_Ep(N, t):
    """E_j(t), E_j'(t), j = 1..N, by the series (t small here)."""
    js = np.arange(1, N + 1, dtype=float)[:, None]
    y = -LAM * t[None, :] / 4.0
    E = np.ones((N, t.size))
    Ep = np.zeros((N, t.size))
    coef = np.ones_like(js)
    yk = np.ones_like(y)
    for k in range(1, 10):
        coef = coef / (k * (js + k))
        Ep = Ep + coef * k * yk * (-LAM / 4.0)
        yk = yk * y
        E = E + coef * yk
    return E, Ep


def coefficient(N, alpha, delta, Zeta):
    """mu(zeta) on the array Zeta (blow-up coordinates); also b = m(z*) e^{-2 i alpha}."""
    zeta = Zeta.ravel()
    t = (delta * np.abs(zeta)) ** 2
    E, Ep = E_and_Ep(N, t)
    ea = np.exp(1j * alpha)
    # in blow-up coordinates: Sigma(zeta) = sum p_j zeta^j E_j(delta^2|zeta|^2), F = Re Sigma;
    # d_zeta Sigma = sum p_j (j zeta^{j-1} E_j + delta^2 zeta^j conj(zeta) E_j'),  d_conj(zeta) Sigma = sum p_j delta^2 zeta^{j+1} E_j'
    dS = np.zeros(zeta.size, complex)
    dSb = np.zeros(zeta.size, complex)
    S = np.zeros(zeta.size, complex)
    zp = np.ones(zeta.size, complex)              # zeta^{j-1}
    for j in range(1, N + 1):
        pj = ea / j
        Ej, Epj = E[j - 1], Ep[j - 1]
        dS += pj * (j * zp * Ej + delta ** 2 * zp * zeta * np.conj(zeta) * Epj)
        dSb += pj * delta ** 2 * zp * zeta * zeta * Epj
        S += pj * zp * zeta * Ej
        zp = zp * zeta
    Fz = 0.5 * (dS + np.conj(dSb))                  # d_zeta F (blow-up coordinates)
    F = S.real
    z = ZS + delta * zeta
    rho = np.abs(z)
    phi = CPHI * j0(np.sqrt(LAM) * rho)
    dphi_drho = -CPHI * np.sqrt(LAM) * j1(np.sqrt(LAM) * rho)
    phiz = 0.5 * dphi_drho * np.conj(z) / rho * delta   # d_zeta phi(z* + delta zeta)
    uz = Fz / phi - F * phiz / phi ** 2
    m = (1 - phi ** 2) / (1 + phi ** 2)
    with np.errstate(invalid="ignore", divide="ignore"):
        mu = np.where(np.abs(uz) > 0, m * np.conj(uz) / uz, 0.0)
    phis = CPHI * j0(np.sqrt(LAM) * abs(ZS))
    b = (1 - phis ** 2) / (1 + phis ** 2) * np.exp(-2j * alpha)
    return mu.reshape(Zeta.shape), b


def solve(N, alpha, delta, R, n, tol=1e-10, maxit=400):
    Lb = 2 * R
    h = 2 * Lb / n
    x = -Lb + h * np.arange(n)
    X, Y = np.meshgrid(x, x, indexing="xy")
    Zeta = X + 1j * Y
    del X, Y
    r = np.abs(Zeta)
    chi = np.where(r <= R, 1.0, np.where(r >= 1.25 * R, 0.0, 0.5 * (1 + np.cos(np.pi * (r - R) / (0.25 * R)))))
    inside = r < 1.25 * R
    mu = np.zeros_like(Zeta)
    mu_in, b = coefficient(N, alpha, delta, Zeta[inside])
    mu[inside] = mu_in
    mu *= chi
    k = 2 * np.pi * sfft.fftfreq(n, d=h)
    KX, KY = np.meshgrid(k, k, indexing="xy")
    xi = KX + 1j * KY
    del KX, KY
    with np.errstate(invalid="ignore", divide="ignore"):
        mult = np.conj(xi) / xi
        cauchy = 2.0 / (1j * xi)
    mult[0, 0] = 0
    cauchy[0, 0] = 0
    del xi
    Sop = lambda f: sfft.ifft2(mult * sfft.fft2(f, workers=2), workers=2)
    sigma = mu.copy()
    for it in range(1, maxit + 1):
        new = mu * (1 + Sop(sigma))
        err = float(np.max(np.abs(new - sigma)))
        sigma = new
        if err < tol:
            break
    s0 = sigma.mean()
    Phi = Zeta + s0 * np.conj(Zeta) + sfft.ifft2(cauchy * sfft.fft2(sigma, workers=2), workers=2)
    i0 = n // 2
    assert abs(Zeta[i0, i0]) < 1e-12
    D = np.abs(Phi - Phi[i0, i0])
    S = {}
    rho = 1.0
    while rho <= R + 1e-9:
        S[rho] = float(np.max(D[r <= rho + 1e-12])) / rho
        rho *= 2
    kmax = float(np.max(np.abs(mu)))
    return dict(it=it, err=err, S=S, b=b, kmax=kmax, h=h)


if __name__ == "__main__":
    N, alpha, delta, R, n = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    t0 = time.time()
    res = solve(N, alpha, delta, R, n)
    Ss = "  ".join(f"S({k:g})={v:.4f}" for k, v in res["S"].items())
    ratio = res["S"][1.0] / res["S"][max(res["S"])]
    line = (f"N={N:3d} alpha={alpha:.3f} b={res['b'].real:+.3f}{res['b'].imag:+.3f}i delta={delta:g} R={R:g} (outer r={1.25 * R * delta:.3f}) "
            f"n={n} h={res['h']:.4f} it={res['it']} err={res['err']:.1e} max|mu|={res['kmax']:.3f} :: {Ss}  S(1)/S(R)={ratio:.4f} [{time.time() - t0:.0f}s]")
    print(line, flush=True)
    with open(__file__.replace("scale_true_coeff.py", "out_scale_true_coeff.txt"), "a") as fh:
        fh.write(line + "\n")
