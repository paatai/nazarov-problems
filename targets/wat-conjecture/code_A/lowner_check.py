"""Sanity checks for constructor_A.md (evidence only, not proof).

(1) Lacunary Blaschke products B_K(z) = prod_{k=2}^K M_{s_k}(z^{2^k}), M_s(w) = (s - w)/(1 - s w), s_k = 1 - 1/k^2.
    The infinite product has angular derivative = infinity at every point of T (Prop 5.1 example).
    Theorem 3 / Lemma 3.2 predict that psi_*(m) has a density bounded uniformly in K.
    Prop 5.1 predicts |c_n(B_K)| <= prod_{j<k<=K} s_k^n for 2^j <= n < 2^{j+1}.
(2) Blaschke products with 2^k zeros at random angles on the circle |z| = 1 - 2^{-k}/k^2 (no lacunary structure).
Output: max / min of the histogram density of arg(psi) (uniform = 1) and the size of c_n = int psi^n dm.
Run: OMP_NUM_THREADS=1 python3 lowner_check.py
"""
import numpy as np

TWO_PI = 2 * np.pi


def density_and_coeffs(psi, bins=512, nmax=4096):
    ang = np.mod(np.angle(psi), TWO_PI)
    h, _ = np.histogram(ang, bins=bins, range=(0, TWO_PI))
    dens = h / h.mean()
    # Fourier coefficients int psi^n dm via exact powers on the sample grid (trapezoid rule = mean)
    ns = np.unique(np.concatenate([np.arange(1, 65), np.round(np.geomspace(64, nmax, 40)).astype(int)]))
    cn = {}
    for n in ns:
        cn[int(n)] = abs(np.mean(psi ** int(n)))
    return dens, cn


def lacunary(K, N):
    t = np.arange(N) * (TWO_PI / N)
    B = np.ones(N, dtype=complex)
    for k in range(2, K + 1):
        s = 1.0 - 1.0 / k ** 2
        w = np.exp(1j * (2 ** k) * t)
        B *= (s - w) / (1 - s * w)
    return np.exp(-1j * t) * B


def random_zeros(K, N, seed=0, chunk=1 << 16):
    rng = np.random.default_rng(seed)
    zs = []
    for k in range(2, K + 1):
        r = 1.0 - 2.0 ** (-k) / k ** 2
        zs.append(r * np.exp(1j * TWO_PI * rng.random(2 ** k)))
    zs = np.concatenate(zs)
    t = np.arange(N) * (TWO_PI / N)
    z = np.exp(1j * t)
    B = np.empty(N, dtype=complex)
    for a in range(0, N, chunk):
        zz = z[a:a + chunk, None]
        f = (zz - zs[None, :]) / (1 - np.conj(zs)[None, :] * zz) * (-np.conj(zs) / np.abs(zs))[None, :]
        B[a:a + chunk] = np.prod(f, axis=1)
    b0 = np.prod(np.abs(zs))
    return np.exp(-1j * t) * B, b0, len(zs)


if __name__ == "__main__":
    print("== (1) lacunary B_K, s_k = 1 - 1/k^2 ==")
    for K in (6, 8, 10, 12):
        N = 1 << 22
        psi = lacunary(K, N)
        dens, cn = density_and_coeffs(psi)
        b0 = np.prod([1 - 1 / k ** 2 for k in range(2, K + 1)])
        big = [(n, v) for n, v in cn.items() if n >= 8]
        worst = max(big, key=lambda x: x[1])
        # Prop 5.1 bound check for 2^j <= n < 2^{j+1}, j < K
        viol = 0
        for n, v in cn.items():
            j = int(np.floor(np.log2(n)))
            if j < 2 or j >= K:
                continue
            bound = np.prod([(1 - 1 / k ** 2) ** n for k in range(j + 1, K + 1)])
            if v > bound + 1e-9:
                viol += 1
        print(f"K={K:2d} |B(0)|={b0:.4f} density max={dens.max():.3f} min={dens.min():.3f} "
              f"max_{{n>=8}}|c_n|={worst[1]:.2e} at n={worst[0]} |c_n| for n=8,64,512,4096: "
              f"{cn.get(8, 0):.2e} {cn.get(64, 0):.2e} {cn.get(512, 0):.2e} {cn.get(4096, 0):.2e} "
              f"Prop5.1-violations={viol}")
    print("== (2) random-angle zeros, 2^k zeros at radius 1 - 2^-k/k^2 ==")
    for K, N in ((6, 1 << 19), (8, 1 << 20)):
        for seed in (0, 1):
            psi, b0, nz = random_zeros(K, N, seed=seed)
            dens, cn = density_and_coeffs(psi, nmax=2048)
            big = [(n, v) for n, v in cn.items() if n >= 8]
            worst = max(big, key=lambda x: x[1])
            print(f"K={K} seed={seed} zeros={nz} |B(0)|={b0:.4f} density max={dens.max():.3f} min={dens.min():.3f} "
                  f"max_{{n>=8}}|c_n|={worst[1]:.2e} at n={worst[0]} |c_n| n=8,64,512,2048: "
                  f"{cn.get(8, 0):.2e} {cn.get(64, 0):.2e} {cn.get(512, 0):.2e} {cn.get(2048, 0):.2e}")
