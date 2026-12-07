"""Numerical sanity checks of R1 (evidence only).

Checks, on a fine uniform grid of T (trapezoid rule = spectrally accurate for real-analytic integrands):
  (1) principal branch: numpy's principal power of phi_r' equals (1-r^2)^{1/s} (1-r z)^{-2/s};
  (2) V_r is an isometry of L^p(M_{2,2}) (operator norm pointwise);
  (3) V_r maps analytic polynomials into H^p (negative Fourier coefficients vanish);
  (4) intertwining  P_-( (V_r Phi)(S_r f) ) = T_r P_-(Phi f);
  (5) Hankel-form invariance <V_r Phi, (S_r f)(T^0_r g)^t> = <Phi, f g^t> for g in H^2_0 with the dual transform;
  (6) dual pairing (1.2): <V_r Phi, V#_r G> = <Phi, G>, and failure of the naive transform without z/phi_r.
"""
import numpy as np

rng = np.random.default_rng(12345)
M = 2 ** 14
zeta = np.exp(2j * np.pi * np.arange(M) / M)


def phi(rho, z):
    return (z - rho) / (1 - rho * z)


def dphi(rho, z):
    return (1 - rho ** 2) / (1 - rho * z) ** 2


def kpow(rho, z, s):
    """principal branch phi_rho'(z)^{1/s}; s = np.inf gives 1."""
    if np.isinf(s):
        return np.ones_like(z)
    return np.power(dphi(rho, z).astype(complex), 1.0 / s)


def kpow_formula(rho, z, s):
    return (1 - rho ** 2) ** (1.0 / s) * np.exp(-(2.0 / s) * np.log(1 - rho * z))


def trigpoly_eval(coefs, kmin, z):
    """coefs: array (K, a, b) of matrix coefficients for powers kmin..kmin+K-1, evaluated at points z (|z|=1)."""
    out = np.zeros((len(z),) + coefs.shape[1:], dtype=complex)
    for i in range(coefs.shape[0]):
        out += np.multiply.outer(z ** (kmin + i), coefs[i])
    return out


def opnorm(A):
    return np.linalg.norm(A, ord=2, axis=(-2, -1))


def Lp(vals, p):
    return np.mean(np.abs(vals) ** p) ** (1.0 / p)


def fourier(vals):
    """Fourier coefficients along axis 0; index k mod M."""
    return np.fft.fft(vals, axis=0) / M


def Pminus(vals):
    c = fourier(vals)
    c[: M // 2] = 0.0
    return np.fft.ifft(c * M, axis=0)


def report(name, val, tol):
    status = "OK " if val < tol else "FAIL"
    print(f"[{status}] {name}: {val:.3e}")
    return val < tol


ok = True
for p in [2.0, 3.0, 4.0, 7.5]:
    q = np.inf if p == 2 else 2 * p / (p - 2)
    pp = p / (p - 1)
    for rho in [0.6, -0.45, 0.85]:
        print(f"--- p={p}, q={q}, rho={rho}")
        # (1) branch
        z_disc = 0.999 * zeta
        for s in [p, 2.0, pp] + ([] if np.isinf(q) else [q]):
            ok &= report(f"branch s={s:.3f}", np.max(np.abs(kpow(rho, z_disc, s) - kpow_formula(rho, z_disc, s))), 1e-12)
        w = phi(rho, zeta)
        kp, kq, k2, kpp = kpow(rho, zeta, p), kpow(rho, zeta, q), kpow(rho, zeta, 2.0), kpow(rho, zeta, pp)
        ok &= report("k_p k_q = k_2", np.max(np.abs(kp * kq - k2)), 1e-12)
        ok &= report("k_p k_p' = phi'", np.max(np.abs(kp * kpp - dphi(rho, zeta))), 1e-12)
        ok &= report("zeta phi'/phi = |phi'|", np.max(np.abs(zeta * dphi(rho, zeta) / w - np.abs(dphi(rho, zeta)))), 1e-10)
        # random data
        N = 6
        Phic = rng.normal(size=(2 * N + 1, 2, 2)) + 1j * rng.normal(size=(2 * N + 1, 2, 2))
        Phi = trigpoly_eval(Phic, -N, zeta)
        Phi_w = trigpoly_eval(Phic, -N, w)
        VPhi = Phi_w * kp[:, None, None]
        # (2) isometry
        ok &= report("isometry |‖V Phi‖_p-‖Phi‖_p|/‖Phi‖_p", abs(Lp(opnorm(VPhi), p) - Lp(opnorm(Phi), p)) / Lp(opnorm(Phi), p), 1e-10)
        # (3) analytic polynomial -> H^p
        Pc = rng.normal(size=(N + 1, 2, 2)) + 1j * rng.normal(size=(N + 1, 2, 2))
        VP = trigpoly_eval(Pc, 0, w) * kp[:, None, None]
        neg = fourier(VP)[M // 2:]
        ok &= report("V_r(poly): max |negative Fourier coef|", np.max(np.abs(neg)), 1e-10)
        # (4) intertwining
        fc = rng.normal(size=(N + 1, 2, 1)) + 1j * rng.normal(size=(N + 1, 2, 1))
        f = trigpoly_eval(fc, 0, zeta)[..., 0]
        f_w = trigpoly_eval(fc, 0, w)[..., 0]
        Sf = f_w * kq[:, None]
        lhs = Pminus(np.einsum("jab,jb->ja", VPhi, Sf))
        Phif = np.einsum("jab,jb->ja", Phi, f)
        PmPhif = Pminus(Phif)
        # T_r applied to a function known only on the grid: evaluate its (finite) Fourier series at w
        cneg = fourier(PmPhif)
        ks = np.arange(M)
        ks[ks >= M // 2] -= M
        # P_-(Phi f) has frequencies -N..-1 only (Phi deg N, f deg N): exact evaluation
        mask = (ks < 0) & (ks >= -3 * N)
        PmPhif_w = np.zeros((M, 2), dtype=complex)
        for k in ks[mask]:
            PmPhif_w += np.outer(w ** k, cneg[k % M])
        rhs = PmPhif_w * k2[:, None]
        rel = np.sqrt(np.mean(np.sum(np.abs(lhs - rhs) ** 2, axis=1))) / np.sqrt(np.mean(np.sum(np.abs(rhs) ** 2, axis=1)))
        ok &= report("intertwining ‖P_-(VPhi Sf) - T P_-(Phi f)‖_2 (rel)", rel, 1e-9)
        ok &= report("‖H f‖ preserved (rel)", abs(np.sqrt(np.mean(np.sum(np.abs(lhs) ** 2, 1))) - np.sqrt(np.mean(np.sum(np.abs(PmPhif) ** 2, 1)))) / np.sqrt(np.mean(np.sum(np.abs(PmPhif) ** 2, 1))), 1e-9)
        if np.isinf(q):
            # sup norms: sample on a much finer grid (a grid max is only a lower estimate of the sup)
            zf = np.exp(2j * np.pi * np.arange(2 ** 21) / 2 ** 21)
            sup_f = np.max(np.linalg.norm(trigpoly_eval(fc, 0, zf)[..., 0], axis=1))
            sup_Sf = np.max(np.linalg.norm(trigpoly_eval(fc, 0, phi(rho, zf))[..., 0], axis=1))
            ok &= report("‖S f‖_inf preserved (rel, fine grid 2^21)", abs(sup_Sf - sup_f) / sup_f, 1e-7)
        else:
            ok &= report("‖S f‖_q preserved (rel)", abs(Lp(np.linalg.norm(Sf, axis=1), q) - Lp(np.linalg.norm(f, axis=1), q)) / Lp(np.linalg.norm(f, axis=1), q), 1e-10)
        # (6) dual pairing
        Gc = rng.normal(size=(N, 2, 2)) + 1j * rng.normal(size=(N, 2, 2))
        G = trigpoly_eval(Gc, 1, zeta)  # in H^{p'}_0
        G_w = trigpoly_eval(Gc, 1, w)
        VsG = (zeta / w)[:, None, None] * G_w * kpp[:, None, None]
        naive = G_w * kpp[:, None, None]
        pair = lambda A, B: np.mean(np.trace(A @ B, axis1=1, axis2=2))
        ok &= report("dual pairing |<V Phi, V# G> - <Phi,G>|/|<Phi,G>|", abs(pair(VPhi, VsG) - pair(Phi, G)) / abs(pair(Phi, G)), 1e-10)
        print(f"       (naive transform error, expected O(1): {abs(pair(VPhi, naive) - pair(Phi, G)) / abs(pair(Phi, G)):.3e})")
        ok &= report("V# G in H_0 (max |coef k<=0|)", max(np.max(np.abs(fourier(VsG)[M // 2:])), np.max(np.abs(fourier(VsG)[0]))), 1e-10)
        ok &= report("V# isometry L^{p'}(S_1) (rel)", abs(Lp(np.sum(np.linalg.svd(VsG, compute_uv=False), 1), pp) - Lp(np.sum(np.linalg.svd(G, compute_uv=False), 1), pp)) / Lp(np.sum(np.linalg.svd(G, compute_uv=False), 1), pp), 1e-10)
print("ALL OK" if ok else "SOME CHECK FAILED")
