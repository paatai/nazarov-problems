# Curated by Paata Ivanisvili
"""Numerical test (evidence only) of statement (M)_{N,k} of constructor_A.md, Section 8, for N = 2 and real k in (0,2):

    || R_chi ||_{L^{N/k}(S^{N-1})} <= D ||chi||_p^2 ,   R_chi(e) = int_0^infty r^{k-1} |\\hat chi(r e)|^2 dr ,  p = 2N/(2N-k).

Log-polar coordinates: chi(e^u w) = e^{-uN/p} psi(u,w), \\hat chi(e^{-v} e) = e^{vN/p'} Psi(v,e).  On the angular harmonic e^{ij phi}
Psi_j = m_j * psi_j with  \\hat m_j(tau) = (-i)^{|j|} pi^{N/p-N/2-i tau} Gamma((|j|+N/p'+i tau)/2) / Gamma((|j|+N/p-i tau)/2).
Then R_chi(e) = int |Psi(v,e)|^2 dv and ||chi||_p^p = int |psi|^p.  A power iteration increases the quotient
    || Psi ||_{L^{p'}(de; L^2(dv))} / || psi ||_{L^p},  p' = 2N/k.
Printed: quotient divided by its value for chi_0 = (1+|w|^2)^{-(2N-k)/2}.
"""
import numpy as np
from scipy.special import loggamma

N = 2


def setup(k, Lu=60.0, nu=1024, nphi=32):
    p = 2 * N / (2 * N - k)
    pp = 2 * N / k
    du = Lu / nu
    u = (np.arange(nu) - nu // 2) * du
    phi = 2 * np.pi * np.arange(nphi) / nphi
    tau = 2 * np.pi * np.fft.fftfreq(nu, du)
    j = np.abs(np.fft.fftfreq(nphi, 1 / nphi))[None, :]
    t = tau[:, None]
    m = (-1j) ** j * np.exp((N / p - N / 2 - 1j * t) * np.log(np.pi)
                            + loggamma((j + N / pp + 1j * t) / 2) - loggamma((j + N / p - 1j * t) / 2))
    return dict(k=k, p=p, pp=pp, du=du, dphi=2 * np.pi / nphi, u=u, phi=phi, m=m)


def A(psi, s):
    # psi(u) = sum_tau c e^{i tau u}  ->  chi has radial part r^{-N/p + i tau}; transform has |xi|^{-N/p' - i tau} = e^{v(N/p'+i tau)}
    c = np.fft.fft2(np.fft.ifftshift(psi, axes=0))
    return np.fft.fftshift(np.fft.ifft2(c * s["m"]), axes=0)


def At(Ups, s):
    c = np.fft.fft2(np.fft.ifftshift(Ups, axes=0))
    return np.fft.fftshift(np.fft.ifft2(c * np.conj(s["m"])), axes=0)


def quotient(psi, s):
    Psi = A(psi, s)
    R = (np.abs(Psi) ** 2).sum(axis=0) * s["du"]
    a = ((R ** (s["pp"] / 2)).sum() * s["dphi"]) ** (1 / s["pp"])
    b = ((np.abs(psi) ** s["p"]).sum() * s["du"] * s["dphi"]) ** (1 / s["p"])
    return a / b


def step(psi, s):
    Psi = A(psi, s)
    R = (np.abs(Psi) ** 2).sum(axis=0) * s["du"]
    Ups = Psi * R[None, :] ** (s["pp"] / 2 - 1)
    g = At(Ups, s)
    out = np.abs(g) ** (s["pp"] - 2) * g
    return out / np.abs(out).max()


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    for k in (0.8, 1.0, 1.2, 1.5, 1.8):
        s = setup(k)
        U, PH = np.meshgrid(s["u"], s["phi"], indexing="ij")
        r = np.exp(U)
        w1, w2 = r * np.cos(PH), r * np.sin(PH)
        chi0 = lambda x, y: (1 + x * x + y * y) ** (-(2 * N - k) / 2)
        env = r ** (N / s["p"])
        q0 = quotient(env * chi0(w1, w2), s)
        ell = quotient(env * chi0(w1 + 0.3 * w2, 1.4 * w2), s) / q0
        sh = quotient(env * chi0(w1 - 0.4, w2), s) / q0
        res = []
        for t in range(6):
            f = 0
            for _ in range(rng.integers(2, 5)):
                B = np.eye(2) + 0.6 * rng.normal(size=(2, 2))
                c = rng.normal(size=2) * rng.uniform(0, 1.5)
                f = f + rng.uniform(0.2, 1) * chi0(B[0, 0] * w1 + B[0, 1] * w2 - c[0], B[1, 0] * w1 + B[1, 1] * w2 - c[1])
            f = env * f
            a = quotient(f, s) / q0
            for _ in range(60):
                f = step(f, s)
            res.append((round(a, 5), round(quotient(f, s) / q0, 6)))
        print("k=%.1f  affine images of chi_0: %.6f %.6f   (random start, after 60 steps):" % (k, ell, sh), res)
