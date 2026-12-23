# Curated by Paata Ivanisvili
"""Linearisation of the maximal section functional (Lemma 5 of the report) against finite differences of the exact functional.
K1: h=1+a (odd polynomial, exact double zero of T_+-T_-).  Unknown odd psi on t>t0, W2=W1+psi (so P_{K2}=P_{K1} exactly).
   d/ds max_p J = 2 nu z int Gam^{nu-1} w m g dt,  g - t g' = eta/((d-1) w^{d-2})."""
import numpy as np
from numpy.polynomial import polynomial as Po, chebyshev as Ch, legendre as Le
from bodies import Body, poly_a
from t2_double_zero import tune


def basis(t0, Cp, N):
    def ev(t):
        s = 2 * (t - t0) / (1 - t0) - 1
        E = np.exp(-Cp * (1 / (t - t0) - 1 / (1 - t0))); dE = E * Cp / (t - t0) ** 2
        T = Ch.chebvander(s, N - 1); dT = np.stack([Ch.chebval(s, Ch.chebder(np.eye(N)[j])) if j else 0 * s for j in range(N)], -1) * 2 / (1 - t0)
        return E[..., None] * T, dE[..., None] * T + E[..., None] * dT
    return ev


def linear_matrix(K, z, p, ev, N, nq=48, Nc=90):
    """columns: derivative of max_p J in the direction eta_j"""
    d, nu, t0 = K.d, K.nu, K.t0
    s = np.cos(np.pi * (np.arange(Nc) + .5) / Nc); t = t0 + (1 - t0) * (s + 1) / 2
    eta = ev(t)[0]; I = {}
    for sg in (1, -1):
        w = K.fun(sg * t)[0]
        I[sg] = Ch.chebint(Ch.chebfit(s, eta / (t ** 2 * w ** (d - 2))[:, None], Nc - 1), lbnd=-1, axis=0) * (1 - t0) / 2
    tp, tm = K.ends(z, p); c, R = (tp + tm) / 2, (tp - tm) / 2; g0, wg = Le.leggauss(nq); A = np.zeros((len(z), N))
    lo = np.arcsin(np.clip((-t0 - c) / R, -1, 1)); hi = np.arcsin(np.clip((t0 - c) / R, -1, 1))
    for sg, a, b in ((1, hi, np.full_like(z, np.pi / 2)), (-1, np.full_like(z, -np.pi / 2), lo)):
        th = (a + b)[:, None] / 2 + (b - a)[:, None] / 2 * g0; W = (b - a)[:, None] / 2 * wg
        tt = c[:, None] + R[:, None] * np.sin(th); w, dw, x, m = K.fun(tt)
        G = z[:, None] * (1 - tt * tt) * w * w - (1 - z[:, None]) * (x - p[:, None]) ** 2; co = np.maximum(R[:, None] * np.cos(th), 1e-9)
        f = W * (np.where(G > 0, G, co ** 2) / co ** 2) ** (nu - 1) * co ** (2 * nu - 1) * w * m
        ss = 2 * (np.abs(tt) - t0) / (1 - t0) - 1
        V = np.moveaxis(Ch.chebval(ss, I[sg]), 0, -1)                       # (nz,nq,N)
        g = -sg * np.abs(tt)[..., None] * V / (d - 1)                       # g(+-sigma) = -+ sigma/(d-1) int eta tau^-2 w^-(d-2)
        A += (f[..., None] * g).sum(1)
    return 2 * nu * z[:, None] * A


def setup(d, z0, P, Q, amp):
    th, zs = tune(d, z0, P, Q, amp); a, al, ab, dl = poly_a(d, z0, P, Q, amp, th); K = Body(d, a, t0=.5)
    J, p = K.maxJ(np.array([zs])); t0 = float(K.ends(np.array([zs]), p)[0][0]); K = Body(d, a, t0=t0)
    a1 = Po.polyval(zs, Po.polyder(ab)); d2 = Po.polyval(zs, Po.polyder(dl, 2)); return K, a, zs, t0, 2 * K.nu * a1 / d2 / (2 * t0)


if __name__ == "__main__":
    for d, z0, P, Q, amp in ((3, .7, 1, -1.05, 1.0), (5, .85, -1.0, .82, 1.0), (6, .85, -1.0, 0., .5)):
        K1, a, zs, t0, Ct = setup(d, z0, P, Q, amp); N = 6; ev = basis(t0, Ct, N); M = 40
        zz = zs + (1 - zs) * (1 + np.cos(np.pi * (np.arange(M) + .5) / M)) / 2; J1, p1 = K1.maxJ(zz, nq=120); A = linear_matrix(K1, zz, p1, ev, N, nq=120, Nc=200)
        for e in (1e-4, 3e-5):
            err = []
            for j in range(N):
                Jp, Jm = [Body(d, a, t0, (lambda t, s=s: tuple(s * e * q[..., j] for q in ev(t))), Nc=200).maxJ(zz, p1, nq=120)[0] for s in (1, -1)]
                err.append(np.abs((Jp - Jm) / (2 * e) - A[:, j]).max() / np.abs(A[:, j]).max())
            print("d=%d t0=%.4f step %.0e: relative difference for psi=exp(-C/(t-t0)) T_j, j=0..%d: %s" % (d, t0, e, N - 1, " ".join("%.1e" % q for q in err)), flush=True)
