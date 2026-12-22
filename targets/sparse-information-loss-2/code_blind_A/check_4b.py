# Curated by Paata Ivanisvili
# Section 9 (Statement 4(b)), n = 2, one Riesz transform R_1, e = e_2, w homogeneous of degree 0:
# w = max(|cos t|, delta)^2 for sin t > 0 and max(|cos t|, delta)^(-2) for sin t < 0.
# The Mellin transform in |x| reduces R_1 on L^2(w) to operators on L^2(circle, w); for the frequency tau the kernel is
# k_tau(t, s) = (1/2 pi) int_0^infty (cos t - r cos s) r^{i tau} (1 - 2 r cos(t-s) + r^2)^{-3/2} dr,
# and k_0(t, s) = -(1/2 pi) sin((t+s)/2) / sin((t-s)/2).
import numpy as np

def mesh(delta, ratio=1.25):
    d = [0.0]; h = delta / 4
    while h < np.pi / 2:
        d.append(h); h *= ratio
    d.append(np.pi / 2)
    d = np.array(sorted(set(d)))
    pts = np.concatenate([np.pi / 2 + d, np.pi / 2 - d, -np.pi / 2 + d, -np.pi / 2 - d])
    pts = np.unique(np.round(np.mod(pts, 2 * np.pi), 14)); pts = pts[pts < 2 * np.pi - 1e-12]
    ed = np.append(pts, pts[0] + 2 * np.pi)
    out = []
    for a, b in zip(ed[:-1], ed[1:]):
        m = max(1, int(np.ceil((b - a) / 0.1))); g = np.linspace(a, b, m + 1)
        out += list(zip(g[:-1], g[1:]))
    return np.array(out)

def kernel0(t, s):
    with np.errstate(divide="ignore", invalid="ignore"):
        return -np.sin((t + s) / 2) / np.sin((t - s) / 2) / (2 * np.pi)

def kernel_tau(t, s, tau):
    # r = exp(x); composite rule graded at x = 0 on the scale |t-s|
    u = np.linspace(-1, 1, 4001); al = np.abs(np.angle(np.exp(1j * (t - s))))
    al = np.maximum(al, 1e-12)
    B = np.arcsinh(40.0 / al)
    x = al * np.sinh(B * u); wx = al * np.cosh(B * u) * B * (u[1] - u[0])
    r = np.exp(np.clip(x, -300, 300))
    den = (1 - r) ** 2 + 4 * r * np.sin((t - s) / 2) ** 2
    f = (np.cos(t) - r * np.cos(s)) * np.exp(1j * tau * x) * r / den ** 1.5
    return np.sum(f * wx) / (2 * np.pi)

def matrix(delta, tau):
    E = mesh(delta); c = E.mean(1); L = E[:, 1] - E[:, 0]
    T, S = np.meshgrid(c, c, indexing="ij")
    if tau == 0: K = kernel0(T, S)
    else:
        K = np.zeros((len(c), len(c)), complex)
        for i in range(len(c)):
            for j in range(len(c)):
                if i != j: K[i, j] = kernel_tau(c[i], c[j], tau)
    np.fill_diagonal(K, 0)
    co = np.maximum(np.abs(np.cos(c)), delta)
    w = np.where(np.sin(c) > 0, co ** 2, co ** -2.0)
    A = K * np.sqrt(L[:, None] * L[None, :]) * np.sqrt(w[:, None] / w[None, :])
    return A, w, L

if __name__ == "__main__":
    print("closed form of k_0 against the integral:", kernel0(1.0, 2.5), kernel_tau(1.0, 2.5, 0.0).real)
    print("delta      ||k_0||   ||k_0|| delta^(1/2)   (<w><1/w>)^(1/2) on the unit disc   the same / ||k_0||^2")
    for j in range(2, 13):
        d = 2.0 ** -j; A, w, L = matrix(d, 0)
        n = np.linalg.norm(A, 2); av = np.sqrt((w * L).sum() * (L / w).sum()) / (2 * np.pi)
        print("2^-%-2d   %9.3f %10.4f          %12.2f             %8.4f" % (j, n, n * d ** .5, av, av / n ** 2), flush=True)
    print("other frequencies, delta = 2^-4: tau, ||k_tau|| delta^(1/2)")
    for tau in (0.5, 1.0, 2.0, 4.0):
        A, w, L = matrix(2.0 ** -4, tau); print("   %.1f  %.4f" % (tau, np.linalg.norm(A, 2) * 0.25), flush=True)
