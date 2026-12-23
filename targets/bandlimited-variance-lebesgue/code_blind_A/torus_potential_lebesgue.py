"""Evidence only (not proof) for P1 with a potential: M = R^2/(2 pi Z^2) flat, V(x) = 2cos(x1) + cos(x1+2x2).

P = -Laplacian + V is diagonalized in the Fourier basis e^{ik.x}/(2 pi), |k|_inf <= KMAX (real symmetric matrix,
since the Fourier coefficients of V are real and even). For a band B_T = {alpha^2 T^2 <= mu_j <= T^2} the kernel
K_T(x0, y) = sum_l w_l e^{-i l.y} with w_l = (2 pi)^{-2} sum_k e^{i k.x0} P_B[k, l], P_B = sum_{j in B} c_j c_j^T, is evaluated on
an NG x NG grid by FFT, and L1(T) = int |K_T(x0, y)| dy is computed for several x0; P1 predicts max_x0 L1 <= C T^{1/2}.
Run: OMP_NUM_THREADS=2 nice -n 10 python3 torus_potential_lebesgue.py
"""
import numpy as np

KMAX, NG = 30, 256
ks = np.arange(-KMAX, KMAX + 1)
K1, K2 = np.meshgrid(ks, ks, indexing="ij")
k1, k2 = K1.ravel(), K2.ravel()
nb = k1.size
idx = {(a, b): i for i, (a, b) in enumerate(zip(k1, k2))}
H = np.diag((k1 ** 2 + k2 ** 2).astype(float))
vhat = {(1, 0): 1.0, (-1, 0): 1.0, (1, 2): 0.5, (-1, -2): 0.5}
for i in range(nb):
    for (d1, d2), v in vhat.items():
        j = idx.get((k1[i] - d1, k2[i] - d2))
        if j is not None:
            H[i, j] += v
assert np.allclose(H, H.T)
mu, C = np.linalg.eigh(H)
print(f"basis {nb}, lowest eigenvalues {mu[:4].round(4)}")

x0s = [(0.0, 0.0), (1.0, 2.0), (np.pi, 0.5), (2.5, 4.0)]


def lebesgue(T, alpha):
    B = (mu >= alpha ** 2 * T ** 2) & (mu <= T ** 2)
    CB = C[:, B]
    PB = CB @ CB.T
    out = []
    for x0 in x0s:
        ph = np.exp(1j * (k1 * x0[0] + k2 * x0[1]))
        w = (ph @ PB) / (4 * np.pi ** 2)
        A = np.zeros((NG, NG), dtype=complex)
        A[(-k1) % NG, (-k2) % NG] += w  # e^{-i l.y} = e^{i(-l).y}
        Kxy = np.fft.ifft2(A) * NG * NG  # sum_l w_l e^{-i l.y} on the grid y = 2 pi n / NG
        assert np.max(np.abs(Kxy.imag)) < 1e-8 * max(1.0, np.max(np.abs(Kxy.real)))
        out.append(np.sum(np.abs(Kxy.real)) * (2 * np.pi / NG) ** 2)
    return B.sum(), max(out), out


for alpha in (0.0, 0.5):
    print(f"alpha={alpha}")
    rows = []
    for T in (4, 6, 8, 10, 12, 14, 16, 18, 20):
        nB, L1max, L1s = lebesgue(T, alpha)
        rows.append((T, L1max))
        print(f"  T={T:3d}  #band={nB:5d}  max_x0 L1={L1max:8.4f}  L1/T^0.5={L1max / T ** 0.5:.4f}  per x0={np.round(L1s, 3)}")
    Ts, Ls = np.array(rows).T
    slope = np.polyfit(np.log(Ts[3:]), np.log(Ls[3:]), 1)[0]
    print(f"  fitted exponent (T>=10): {slope:.3f}   (P1: (m-1)/2 = 0.5)")
