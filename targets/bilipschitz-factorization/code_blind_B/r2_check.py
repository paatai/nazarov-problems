"""R2 check: Beltrami coefficient of the NPS map of F_delta vs the model coefficient b (wbar/w)^(N-1).

Setting: lambda = -4, phi = c * I_0(2|z|) (a positive solution of Lap phi + lambda phi = 0), z* = 0.5, s = 0.45.
F_delta = Re sum_{j=1}^N (e^{i alpha}/j) delta^{-j} E_j,  E_j(z) = (z-z*)^j E_j(|z-z*|^2)  ([P], (helmholtz)).
We compute X := 2 phi u_z / (e^{i alpha} delta^{-1} zeta^{N-1}) = 1 + eps  (zeta = (z-z*)/delta) in scaled form (no overflow),
then |mu_F - b (wbar/w)^{N-1}| = |m(z) conj(X)/X - m(z*)|, b = m(z*) e^{-2 i alpha}, and report
    Q = max over the annulus 2 delta <= |w| <= r1 of |mu_F - mu_model| / (delta/|w| + |w|).
Evidence only.
"""
import sys
import numpy as np
from scipy.special import i0, i1

LAM = -4.0
C_PHI = 1.2
ZS = 0.5
S = 0.45
R1 = min(S / 2, 2 / np.sqrt(abs(LAM)))


def phi(z):
    return C_PHI * i0(2 * np.abs(z))


def psi_z(z):
    r = np.abs(z)
    rs = np.where(r > 0, r, 1)
    return np.where(r > 0, i1(2 * r) / i0(2 * r) * np.conj(z) / rs, 0)


def mfun(z):
    p = phi(z)
    return (1 - p**2) / (1 + p**2)


def Ej_table(Nmax, t, kmax=40):
    """E_j(t), E_j'(t) for j = 0..Nmax by the series of [P] (helmholtz); t is a 1-d array."""
    E = np.zeros((Nmax + 1, t.size))
    Ed = np.zeros((Nmax + 1, t.size))
    x = -LAM * t / 4
    for j in range(Nmax + 1):
        term = np.ones_like(t)
        e = np.ones_like(t)
        ed = np.zeros_like(t)
        for k in range(kmax):
            term = term * x / ((k + 1) * (j + k + 1))
            e += term
            ed += (k + 1) * term / t
        E[j], Ed[j] = e, ed
    return E, Ed


def X_scaled(rr, th, N, alpha, delta, E, Ed):
    """X on the polar grid rr (radii of w) x th (angles), using precomputed E_j(rr^2), E_j'(rr^2)."""
    R = rr[:, None]
    w = R * np.exp(1j * th[None, :])
    zeta = w / delta
    t = R**2
    e2 = np.exp(-2j * alpha)
    inv = 1 / zeta
    ph_conj = np.exp(2j * th)[None, :]  # conj(ph), ph = zetabar/zeta = e^{-2 i theta}
    zp = np.ones_like(w)  # zeta^{j-N}, j = N
    phj = np.exp(-2j * N * th)[None, :] * np.ones_like(w)  # ph^j, j = N
    X = np.zeros_like(w)
    Fpart = np.zeros_like(w)
    wb2 = np.conj(w) ** 2
    for j in range(N, 0, -1):
        Ej = E[j][:, None]
        Edj = Ed[j][:, None]
        phjm1 = phj * ph_conj  # ph^{j-1}
        X += zp * (Ej + (t / j) * Edj)
        X += e2 * (1.0 / j) * phjm1 * zp * wb2 * Edj
        Fpart += (1.0 / j) * zp * zeta * Ej * (1 + e2 * phj)
        zp = zp * inv
        phj = phjm1
    z = ZS + w
    X -= psi_z(z) * delta * Fpart
    return X


def u_direct(z, N, alpha, delta):
    w = z - ZS
    t = np.array([abs(w) ** 2])
    E, _ = Ej_table(N, t)
    Ssum = sum(np.exp(1j * alpha) / j * delta ** (-j) * w**j * E[j][0] for j in range(1, N + 1))
    return float(np.real(Ssum)) / float(phi(np.array(z)))


def fd_check():
    rng = np.random.default_rng(1)
    N, alpha, delta = 5, 0.7, 0.1
    h = 1e-6
    errs = []
    for _ in range(20):
        r = 0.2 + 0.025 * rng.random()
        th = 2 * np.pi * rng.random()
        z = ZS + r * np.exp(1j * th)
        ux = (u_direct(z + h, N, alpha, delta) - u_direct(z - h, N, alpha, delta)) / (2 * h)
        uy = (u_direct(z + 1j * h, N, alpha, delta) - u_direct(z - 1j * h, N, alpha, delta)) / (2 * h)
        uz_fd = (ux - 1j * uy) / 2
        E, Ed = Ej_table(N, np.array([r**2]))
        X = X_scaled(np.array([r]), np.array([th]), N, alpha, delta, E, Ed)[0, 0]
        w = z - ZS
        uz_sc = X * np.exp(1j * alpha) / delta * (w / delta) ** (N - 1) / (2 * phi(np.array(z)))
        errs.append(abs(uz_fd - uz_sc) / abs(uz_sc))
    print("validation: max rel err (finite differences of u = F/phi vs scaled formula for u_z) = %.2e" % max(errs), flush=True)


def main():
    fd_check()
    th = np.linspace(0, 2 * np.pi, 2048, endpoint=False)
    Lam_phi = 2 * i1(2 * (ZS + S / 2)) / i0(2 * (ZS + S / 2))
    C2 = max(8.0, 36 * np.sqrt(abs(LAM)) + 33 * Lam_phi)
    mzs = float(mfun(np.array(ZS)))
    print("lambda=%g, phi=%g*I0(2|z|), z*=%g, s=%g, r1=%.4f, m(z*)=%.4f, Lambda_phi=%.4f, C2(proof)=%.1f"
          % (LAM, C_PHI, ZS, S, R1, mzs, Lam_phi, C2), flush=True)
    print("%5s %6s %7s %10s %10s %12s" % ("N", "alpha", "delta", "Q=max", "max|eps|", "argmax|w|/dl"), flush=True)
    Nlist = [1, 2, 3, 4, 8, 16, 32, 64, 128]
    Qall = []
    for delta in [0.05, 0.02, 0.005, 0.001]:
        rr = np.geomspace(2 * delta, R1, 200)
        E, Ed = Ej_table(max(Nlist), rr**2)
        mz = mfun(ZS + rr[:, None] * np.exp(1j * th[None, :]))
        for N in Nlist:
            for alpha in [0.0, 0.4, 1.1, 2.5]:
                X = X_scaled(rr, th, N, alpha, delta, E, Ed)
                diff = np.abs(mz * np.conj(X) / X - mzs)
                Q = diff / (delta / rr[:, None] + rr[:, None])
                i = np.unravel_index(np.argmax(Q), Q.shape)
                Qall.append(Q.max())
                print("%5d %6.2f %7.3f %10.4f %10.4f %12.2f" % (N, alpha, delta, Q.max(), np.abs(X - 1).max(), rr[i[0]] / delta), flush=True)
    print("overall max Q = %.4f (proof constant C2 = %.1f)" % (max(Qall), C2), flush=True)


if __name__ == "__main__":
    main()
