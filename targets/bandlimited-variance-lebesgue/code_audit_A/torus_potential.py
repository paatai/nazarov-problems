"""Audit numerics (evidence only): a non-symmetric example, P = -Delta + V on the flat T^2 = R^2 / 2 pi Z^2 with
V(x) = 3 cos x1 + 2 cos(x1 + 2 x2) + cos 3 x2 (min V < 0, so P has negative eigenvalues; c = 1 - min V).

Galerkin in the Fourier basis e^{ik.x}/(2 pi), |k| <= KMAX; H_{kl} = |k|^2 delta_{kl} + Vhat(k - l) (real symmetric).
For each T and each sample point x (6 x 6 grid plus the minimum point of V), K_T(x, .) is evaluated on an N x N grid by FFT.
Prints  max_x int|K_T(x,.)| / T^(1/2)  (claim (L1)), min_x K_T(x,x) / T^2 against k_2 (1 - alpha^2) = (1 - alpha^2)/(4 pi)
(claim LW), and the upper bound U = T^(3/2) vol(T^2) max_x int|K_T(x,.)| / min_x K_T(x,x) for T^(3/2) iint|K~_T| (claim (L2)).
Bands: alpha = 0 (convention (ii): 0 <= mu_j <= T^2), alpha = 0.5, the same for V = 0 (control), and the unit window
(T-1)^2 < mu_j <= T^2 (negative control: U must grow like T).
Also the tail ratio of Prop. 3.4 for Q = (P + c)^(1/2) at the sample points: max over r in [1/lambda, r0] of
r lambda^-1 int_{d(x,y) > r/2} |chi_lambda(x,y)|^2 dy, with r0 = 1.
"""
import numpy as np

KMAX = 40
N = 256
VTERMS = {(1, 0): 1.5, (-1, 0): 1.5, (1, 2): 1.0, (-1, -2): 1.0, (0, 3): 0.5, (0, -3): 0.5}


def build(with_v):
    ks = [(a, b) for a in range(-KMAX, KMAX + 1) for b in range(-KMAX, KMAX + 1) if a * a + b * b <= KMAX * KMAX]
    idx = {k: i for i, k in enumerate(ks)}
    H = np.diag([float(a * a + b * b) for a, b in ks])
    if with_v:
        for i, (a, b) in enumerate(ks):
            for (qa, qb), v in VTERMS.items():
                j = idx.get((a - qa, b - qb))
                if j is not None:
                    H[i, j] += v
    mu, C = np.linalg.eigh(H)
    return np.array(ks), mu, C


def kernel_on_grid(ks, Csel, x):
    phase = np.exp(1j * (ks @ x)) / (2 * np.pi)
    phix = Csel.T @ phase
    a = Csel @ phix
    A = np.zeros((N, N), complex)
    A[ks[:, 0] % N, ks[:, 1] % N] = a
    Kg = np.fft.fft2(A) / (2 * np.pi)
    return Kg.real, float(np.sum(np.abs(phix) ** 2)), float(np.max(np.abs(Kg.imag)))


def flat_dist(x):
    g = 2 * np.pi * np.arange(N) / N
    d1 = np.abs(g - x[0]); d1 = np.minimum(d1, 2 * np.pi - d1)
    d2 = np.abs(g - x[1]); d2 = np.minimum(d2, 2 * np.pi - d2)
    return np.sqrt(d1[:, None] ** 2 + d2[None, :] ** 2)


def main():
    cell = (2 * np.pi / N) ** 2
    xs = [np.array([2 * np.pi * (i + 0.3) / 6, 2 * np.pi * (j + 0.7) / 6]) for i in range(6) for j in range(6)]
    xs.append(np.array([np.pi, 0.0]))
    data = {"V": build(True), "V=0": build(False)}
    mu_min = data["V"][1][0]
    vgrid = np.linspace(0, 2 * np.pi, 400)
    vmin = min(3 * np.cos(a) + 2 * np.cos(a + 2 * b) + np.cos(3 * b) for a in vgrid[::4] for b in vgrid[::4])
    c = 1 - vmin
    print(f"KMAX={KMAX} N={N}; lowest eigenvalue of P: {mu_min:.4f}; number of negative eigenvalues: "
          f"{int(np.sum(data['V'][1] < 0))}; c = 1 - min V = {c:.4f}")
    print("case      T  alpha   maxLeb/T^0.5   minDiag/T^2 (target)   U=T^1.5*vol*maxLeb/minDiag   max|Im K|")
    for T in [8, 12, 16, 20, 24, 28]:
        for case, alpha in [("V", 0.0), ("V", 0.5), ("V=0", 0.0), ("V", "unit")]:
            ks, mu, C = data[case]
            if alpha == "unit":
                sel = np.where((mu > (T - 1) ** 2) & (mu <= T ** 2))[0]
                target = (T ** 2 - (T - 1) ** 2) / (4 * np.pi * T ** 2)
            else:
                sel = np.where((mu >= alpha ** 2 * T ** 2) & (mu <= T ** 2))[0]
                target = (1 - alpha ** 2) / (4 * np.pi)
            lebs, diags, ims = [], [], []
            Csel = np.ascontiguousarray(C[:, sel])
            for x in xs:
                Kg, dg, im = kernel_on_grid(ks, Csel, x)
                lebs.append(np.sum(np.abs(Kg)) * cell); diags.append(dg); ims.append(im)
            U = T ** 1.5 * 4 * np.pi ** 2 * max(lebs) / min(diags)
            print(f"{case:5s} {T:5d}  {str(alpha):5s}  {max(lebs) / T ** 0.5:10.4f}   {min(diags) / T ** 2:8.4f} ({target:.4f})"
                  f"   {U:14.2f}   {max(ims):.1e}")
    print("tail ratio of Prop. 3.4 for Q = (P + c)^(1/2), V as above:")
    ks, mu, C = data["V"]
    for lam in [8.0, 12.0, 16.0, 20.0, 24.0, 28.0]:
        sel = np.where(mu + c <= lam ** 2)[0]
        Csel = np.ascontiguousarray(C[:, sel])
        best = 0.0
        for x in xs[::6]:
            Kg, _, _ = kernel_on_grid(ks, Csel, x)
            d = flat_dist(x)
            for r in np.geomspace(1.0 / lam, 1.0, 25):
                best = max(best, r * np.sum((Kg ** 2)[d > r / 2]) * cell / lam)
        print(f"   lambda={lam:5.1f}  #modes={len(sel):5d}  tail_ratio={best:.4f}")


if __name__ == "__main__":
    main()
