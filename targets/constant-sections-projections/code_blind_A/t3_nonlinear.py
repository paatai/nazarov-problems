# Curated by Paata Ivanisvili
"""Full nonlinear test.  K1: h=1+a (odd polynomial, exact double zero of T_+-T_-).  Unknown odd psi on t>t0, W2=W1+psi (so P_{K2}=P_{K1} exactly).
Linearisation used:  d/ds J = 2 nu z int Gam^{nu-1} w m g dt,  g - t g' = eta/((d-1) w^{d-2}).   Chord-Newton for max_p J_2 = max_p J_1 with u(1)=c."""
import numpy as np, sys
from numpy.polynomial import polynomial as Po, chebyshev as Ch, legendre as Le
from bodies import Body, poly_a
from t2_double_zero import tune, gap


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


def solve(d, z0, P, Q, amp, c, N=26, M=70, frac=.6, reg=.25, rcond=1e-9, verbose=True):
    K1, a, zs, t0, Ct = setup(d, z0, P, Q, amp); ev = basis(t0, frac * Ct, N)
    zz = zs + (1 - zs) * (1 + np.cos(np.pi * (np.arange(M) + .5) / M)) / 2
    J1, p1 = K1.maxJ(zz); A = linear_matrix(K1, zz, p1, ev, N) / (1 - zz)[:, None]
    # finite difference check of the linearisation
    j = 3; e = 1e-5
    dJ = [Body(d, a, t0, (lambda t, s=s: tuple(s * e * q[..., j] for q in ev(t)))).maxJ(zz, p1)[0] for s in (1, -1)]
    fd = (dJ[0] - dJ[1]) / (2 * e) / (1 - zz)
    if verbose:
        print("d=%d amp=%g: z0=%.6f t0=%.6f C_t=%.4f; linearisation against finite differences: max|diff|=%.1e of %.1e" % (d, amp, zs, t0, Ct, np.max(np.abs(fd - A[:, j])), np.max(np.abs(fd))))
    # regularisation: psi=E(t) sum c_j T_j(s); penalise high degree so that only smooth psi are used
    x, w = Le.leggauss(200); t = t0 + (1 - t0) * (x + 1) / 2; nrm = (ev(t)[0] * (w * (1 - t0) / 2 / t ** 2)[:, None]).sum(0)
    D = np.exp(-reg * np.arange(N)); An = np.max(np.abs(A)); S = np.linalg.svd(A * D / An, compute_uv=False)
    if verbose:
        print("   singular values (weighted basis):", " ".join("%.1e" % q for q in S[:3]), "...", " ".join("%.1e" % q for q in S[-5:]))
    B = np.vstack([A * D / An, 10 * (nrm * D)[None, :] / np.max(np.abs(nrm))]); co = np.zeros(N); hist = []; best = None
    for it in range(9):
        K2 = Body(d, a, t0, (lambda t: tuple(q @ co for q in ev(t)))); J2, p2 = K2.maxJ(zz, p1)
        r = (J2 - J1) / (1 - zz); hist.append(np.max(np.abs(r)))
        if it and (best is None or hist[-1] < best[0]):
            best = (hist[-1], co.copy())
        rhs = -np.append(r / An, 10 * (nrm @ co - c) / np.max(np.abs(nrm)))
        co = co + D * np.linalg.lstsq(B, rhs, rcond=rcond)[0]
        if it > 3 and hist[-1] > .5 * hist[-2]:
            break
    co = best[1]
    K2 = Body(d, a, t0, (lambda t: tuple(q @ co for q in ev(t))))
    return K1, K2, a, zs, t0, ev, co, hist, zz


if __name__ == "__main__":
    for args in ((3, .7, 1, -1.05, 1.0, 3e-4), (3, .7, 1, -1.05, 1.0, 1e-3), (5, .85, -1.0, .82, 3.0, 1e-4)):
        K1, K2, a, zs, t0, ev, co, hist, zz = solve(*args)
        print("   residuals max|J2-J1|/(1-z) along the iteration:", " ".join("%.1e" % h for h in hist), flush=True)
        zt = zs + (1 - zs) * np.linspace(.03, .999, 23); J1, p1 = K1.maxJ(zt, nq=80); J2, p2 = K2.maxJ(zt, p1, nq=80)
        t = np.linspace(t0, 1, 9); psi = ev(t[1:])[0] @ co
        print("   independent grid: max|J2-J1|=%.1e; size of J1 %.2f; max|p2-p1|=%.1e" % (np.max(np.abs(J2 - J1)), J1[0], np.max(np.abs(p2 - p1))))
        # comparison: the same psi for a wrong (random smooth) profile of the same size
        bad = Body(args[0], a, t0, (lambda t: tuple(q @ np.eye(len(co))[0] * np.max(np.abs(psi)) for q in ev(t)))); Jb, _ = bad.maxJ(zt, p1, nq=80)
        print("   for comparison, psi=const*exp(-C/(t-t0)) of the same size: max|J-J1|=%.1e" % np.max(np.abs(Jb - J1)))
        print("   psi at t0+k(1-t0)/8:", " ".join("%.2e" % q for q in psi))
        tt = np.linspace(-1, 1, 4001); w, dw, x, m = K2.fun(tt.copy()); print("   K2: min w=%.3f min m=%.3f (convex)" % (w.min(), m.min()), flush=True)
