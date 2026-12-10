"""Constructor B, numerical evidence (N2): scale factor versus pointwise derivative for the blow-up coefficient.

Periodic spectral Beltrami solver on [-Lb, Lb)^2 (n x n), adapted from code_hostile/fft_beltrami.py, but returning the map
itself:  sigma = mu (1 + S sigma)  (S = Beurling multiplier conj(xi)/xi),  Phi = z + mean(sigma) conj(z) + C sigma,
with (C sigma)^ = 2 sigma^/(i xi) for xi != 0.  Phi is the doubly periodic normalized solution; on the box it differs from the
principal solution by a conformal map that is close to affine near the centre when Lb >> R.

Coefficients (chi = smooth cutoff: 1 on |z| <= R, 0 on |z| >= 1.25 R):
  gap  : mu = b * conj(G_N)/G_N * chi,  G_N = 1 + z + ... + z^{N-1}   (the blow-up coefficient b nu_N of [P])
  zero : mu = b * (conj(z)/z)^{N-1} * chi                               (the model of Proposition E(a))
  pole : mu = b * (z-1)/conj(z-1) * chi                                 (contrast: radial stretch about 1)
By scaling z -> z/R, Lambda(R) := max_{|z|<=1} |Phi(z) - Phi(0)| is the analogue of lambda_delta with delta = 1/R.
Reported: Lambda_rho := max_{|z|<=rho}|Phi(z)-Phi(0)|/rho for rho = 1/4,...,R, |Phi_z(0)|, |Phi_z(1)|.  Evidence only.
Usage: python3 fft_scale.py kind N b R n Lb
"""
import sys
import time
import numpy as np
import scipy.fft as sfft


def solve(kind, N, b, R, n, Lb, tol=1e-11, maxit=400):
    h = 2 * Lb / n
    x = -Lb + h * np.arange(n)
    X, Y = np.meshgrid(x, x, indexing="xy")
    Z = X + 1j * Y
    del X, Y
    rho = np.abs(Z)
    chi = np.where(rho <= R, 1.0, np.where(rho >= 1.25 * R, 0.0, 0.5 * (1 + np.cos(np.pi * (rho - R) / (0.25 * R)))))
    if kind == "gap":
        G = np.zeros_like(Z)
        for _ in range(N):
            G = G * Z + 1.0
        with np.errstate(invalid="ignore", divide="ignore"):
            nu = np.where(np.abs(G) > 1e-300, np.conj(G) / G, 0.0)
        del G
    elif kind == "zero":
        with np.errstate(invalid="ignore", divide="ignore"):
            nu = np.where(rho > 0, (np.conj(Z) / Z) ** (N - 1), 0.0)
    elif kind == "pole":
        W = Z - 1.0
        with np.errstate(invalid="ignore", divide="ignore"):
            nu = np.where(np.abs(W) > 0, W / np.conj(W), 0.0)
        del W
    else:
        raise ValueError(kind)
    mu = b * nu * chi
    del nu, chi
    k = 2 * np.pi * sfft.fftfreq(n, d=h)
    KX, KY = np.meshgrid(k, k, indexing="xy")
    xi = KX + 1j * KY
    del KX, KY
    with np.errstate(invalid="ignore", divide="ignore"):
        mult = np.conj(xi) / xi
        cauchy = 2.0 / (1j * xi)
    mult[0, 0] = 0.0
    cauchy[0, 0] = 0.0
    del xi

    def S(f):
        return sfft.ifft2(mult * sfft.fft2(f, workers=2), workers=2)

    sigma = mu.copy()
    err = np.inf
    it = 0
    for it in range(1, maxit + 1):
        new = mu * (1 + S(sigma))
        err = float(np.max(np.abs(new - sigma)))
        sigma = new
        if err < tol:
            break
    Phiz = 1 + S(sigma)
    s0 = sigma.mean()
    Phi = Z + s0 * np.conj(Z) + sfft.ifft2(cauchy * sfft.fft2(sigma, workers=2), workers=2)
    jac_min = float(np.min(np.abs(Phiz) ** 2 - np.abs(sigma) ** 2))
    i0 = n // 2
    i1 = i0 + int(round(1.0 / h))
    assert abs(Z[i0, i0]) < 1e-12 and abs(Z[i0, i1] - 1.0) < 1e-9
    P0 = Phi[i0, i0]
    D = np.abs(Phi - P0)
    out = {}
    rhos = [0.25, 0.5, 1.0] + [2.0 ** p for p in range(1, 12) if 2.0 ** p <= R]
    for r in rhos:
        out[r] = float(np.max(D[rho <= r + 1e-12])) / r
    return dict(it=it, err=err, s0=abs(s0), jac_min=jac_min, Lam=out, dz0=abs(Phiz[i0, i0]), dz1=abs(Phiz[i0, i1]), h=h)


if __name__ == "__main__":
    kind, N, b, R, n, Lb = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
    t0 = time.time()
    res = solve(kind, N, b, R, n, Lb)
    lam = "  ".join(f"L({r:g})={v:.4f}" for r, v in res["Lam"].items())
    line = (f"{kind:4s} N={N:3d} b={b:+.2f} R={R:g} n={n} Lb={Lb:g} h={res['h']:.5f} it={res['it']} err={res['err']:.1e} "
            f"|mean sigma|={res['s0']:.1e} minJac={res['jac_min']:.3f} |Phi_z(0)|={res['dz0']:.4f} |Phi_z(1)|={res['dz1']:.4f} :: {lam} "
            f"[{time.time() - t0:.0f}s]")
    print(line, flush=True)
    with open(__file__.replace("rerun_fft_scale.py", "out_rerun_fft_scale.txt"), "a") as fh:
        fh.write(line + "\n")
