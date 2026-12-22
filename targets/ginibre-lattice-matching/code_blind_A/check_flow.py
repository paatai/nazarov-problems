# Sanity checks (evidence only) for Sections 2-4 of blind_reconstruction_A.md.
# (1) flux of S(z) = sum 1/(z-a) - conj(z) through the sides of the cells of sqrt(pi) Z^2, for the eigenvalues
#     of an N x N Ginibre matrix (window |lambda| <= 0.6 sqrt N): divergence = (number of points) - 1,
#     and sum_{|mu|<=L} w(mu) / L^3 decreases with L.
# (2) Phi(t) - t Phi'(0) <= (t^2/2) (1/4pi) int |grad psi|^2 for all t (Remark 2.3), radial psi.
import numpy as np
from scipy.special import gammaln, gammaincc

rng = np.random.default_rng(12345)
s = np.sqrt(np.pi)

def flux(v1, v2, a):
    # (1/2pi) Im int_{[v1,v2]} S dz ; angle of a segment seen from a point is < pi: principal branch
    ang = np.angle((v2[..., None] - a) / (v1[..., None] - a)).sum(-1)
    # int conj(z) dz over a segment = conj(mid)*(v2-v1) + (|half|^2 terms cancel)
    bg = (np.conj((v1 + v2) / 2) * (v2 - v1)).imag
    return (ang - bg) / (2 * np.pi)

def flow(N):
    g = (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))) / np.sqrt(2)
    a = np.linalg.eigvals(g)
    K = int(0.6 * np.sqrt(N) / s)
    k = np.arange(-K, K + 1)
    X, Y = np.meshgrid(k, k, indexing="ij")
    lam = s * (X + 1j * Y)
    h = s / 2
    c = [lam + h * (-1 - 1j), lam + h * (1 - 1j), lam + h * (1 + 1j), lam + h * (-1 + 1j)]
    f = np.stack([flux(c[i], c[(i + 1) % 4], a) for i in range(4)])
    n = np.zeros(lam.shape, int)
    ix = np.floor(a.real / s + 0.5).astype(int) + K
    iy = np.floor(a.imag / s + 0.5).astype(int) + K
    ok = (ix >= 0) & (ix <= 2 * K) & (iy >= 0) & (iy <= 2 * K)
    np.add.at(n, (ix[ok], iy[ok]), 1)
    err = np.abs(f.sum(0) - (n - 1)).max()
    anti = np.abs(f[1][:-1, :] + f[3][1:, :]).max()
    w = np.abs(f).sum(0)
    return lam, w, err, anti, np.abs(f)

if __name__ == "__main__":
    for N in (400, 900, 1600):
        lam, w, err, anti, af = flow(N)
        print(f"N={N}: max|div-(n-1)|={err:.1e}  antisymmetry={anti:.1e}  mean|f|={af.mean():.3f} max|f|={af.max():.2f}")
        for L in (4, 8, 12, 16, 20):
            if L <= np.abs(lam.real).max():
                print(f"   L={L:3d}: sum w / L^3 = {w[np.abs(lam) <= L].sum() / L**3:.3f}   sum w / L^2 = {w[np.abs(lam) <= L].sum() / L**2:.3f}")
    # (2)
    D = 1 / 480.0  # (1/4pi) int |grad psi|^2 for psi=(1-r^2/l^2)^3/12: (1/2) int_0^1 (6 u (1-u^2)^2/12)^2 u du = 1/480
    u, wt = np.polynomial.legendre.leggauss(2000)
    print("(1/4pi)int|grad psi|^2 =", D, " numerically", 0.5 * (0.5 * wt * (0.5 * (0.5 * (u + 1)) * (1 - (0.5 * (u + 1)) ** 2) ** 2) ** 2 * (0.5 * (u + 1))).sum())
    for l in (1.0, 3.0, 6.0):
        xm = l * l
        x = 0.5 * xm * (u + 1); wx = 0.5 * xm * wt
        psi = (1 - x / xm) ** 3 / 12
        for t in (-200 * xm, -20 * xm, -2 * xm, 2 * xm, 20 * xm, 200 * xm):
            Phi = 0.0; mean = 0.0
            for k in range(int(xm + 60 * l + 400)):
                ld = k * np.log(x) - x - gammaln(k + 1)
                tail = gammaincc(k + 1, xm)
                m = (ld + t * psi).max()
                Phi += np.logaddexp(m + np.log((np.exp(ld + t * psi - m) * wx).sum()), np.log(tail) if tail > 0 else -np.inf)
                mean += (np.exp(ld) * psi * wx).sum()
            assert Phi - t * mean <= t * t / 2 * D * (1 + 1e-6)
            print(f"l={l} t={t:9.1f}  (Phi(t)-t Phi'(0))/(t^2/2) = {2*(Phi - t*mean)/t**2:.6f} <= {D:.6f}")
