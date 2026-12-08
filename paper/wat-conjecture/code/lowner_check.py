"""Sanity checks for constructor_A.md (evidence only, not proof).

(1) Lacunary Blaschke products B_K(z) = prod_{k=2}^K M_{s_k}(z^{2^k}), M_s(w) = (s - w)/(1 - s w), s_k = 1 - 1/k^2.
    The infinite product has angular derivative = infinity at every point of T (Prop 5.1 example).
    Theorem 3 / Lemma 3.2 predict that psi_*(m) has a locally bounded density; we check that the
    histogram density of arg(psi), psi(zeta) = conj(zeta) B_K(zeta), stays bounded as K grows.
    Prop 5.1 predicts |c_n(B_K)| <= prod_{j<k<=K} s_k^n for 2^j <= n < 2^{j+1}.
(2) Blaschke products with 2^k zeros at random angles on the circle |z| = 1 - 2^{-k}/k^2 (no lacunary structure).

Coefficients c_n = [z^n] phi^n are computed as r^{-n} * mean_t phi(r e^{it})^n e^{-int}, r = 1 - 30/N.
Since every Fourier coefficient of phi^n has modulus <= 1, the aliasing error is <= r^N/(1 - r^N) ~ e^{-30},
independently of the smoothness of phi (sampling on the unit circle itself would be badly aliased for large n).
Run: OMP_NUM_THREADS=1 python3 lowner_check.py
"""
import numpy as np

TWO_PI = 2 * np.pi


def hist_density(psi, bins=512):
    ang = np.mod(np.angle(psi), TWO_PI)
    h, _ = np.histogram(ang, bins=bins, range=(0, TWO_PI))
    return h / h.mean()


def coeffs(phi_fun, ns, N=1 << 18, slack=30.0):
    r = 1.0 - slack / N
    t = np.arange(N) * (TWO_PI / N)
    z = r * np.exp(1j * t)
    f = phi_fun(z)
    e = np.exp(-1j * t)
    out = {}
    for n in ns:
        n = int(n)
        out[n] = abs(np.mean((f * e) ** n)) * r ** (-n)
    return out


def lac_phi(K):
    def f(z):
        B = np.ones(z.shape, dtype=complex)
        for k in range(2, K + 1):
            s = 1.0 - 1.0 / k ** 2
            w = z ** (2 ** k)
            B *= (s - w) / (1 - s * w)
        return B
    return f


def rand_zeros(K, seed):
    rng = np.random.default_rng(seed)
    zs = []
    for k in range(2, K + 1):
        r = 1.0 - 2.0 ** (-k) / k ** 2
        zs.append(r * np.exp(1j * TWO_PI * rng.random(2 ** k)))
    return np.concatenate(zs)


def blaschke_fun(zs, chunk=1 << 14):
    phase = -np.conj(zs) / np.abs(zs)

    def f(z):
        out = np.empty(z.shape, dtype=complex)
        for a in range(0, z.size, chunk):
            zz = z[a:a + chunk, None]
            out[a:a + chunk] = np.prod((zz - zs[None, :]) / (1 - np.conj(zs)[None, :] * zz) * phase[None, :], axis=1)
        return out
    return f


def n_grid(nmax):
    ns = set(range(1, 65))
    j = 6
    while 2 ** j <= nmax:
        for n in (2 ** j, 2 ** j + 2 ** (j - 1), 2 ** (j + 1) - 1):
            if n <= nmax:
                ns.add(n)
        j += 1
    return sorted(ns)


def band_max(cn, K):
    rows = []
    for j in range(3, K + 1):
        vals = [v for n, v in cn.items() if 2 ** j <= n < 2 ** (j + 1)]
        if vals:
            rows.append((j, max(vals)))
    return rows


if __name__ == "__main__":
    print("== (1) lacunary B_K, s_k = 1 - 1/k^2 ==")
    for K in (6, 8, 10, 12):
        N = 1 << 23
        t = np.arange(N) * (TWO_PI / N)
        psi = np.exp(-1j * t) * lac_phi(K)(np.exp(1j * t))
        dens = hist_density(psi)
        del psi, t
        ns = n_grid(2 ** K)
        cn = coeffs(lac_phi(K), ns)
        viol, worst_ratio = 0, 0.0
        for n, v in cn.items():
            j = int(np.floor(np.log2(n)))
            if j < 2 or j >= K:
                continue
            bound = np.prod([(1 - 1 / k ** 2) ** n for k in range(j + 1, K + 1)])
            worst_ratio = max(worst_ratio, v / bound)
            if v > bound + 1e-10:
                viol += 1
        b0 = np.prod([1 - 1 / k ** 2 for k in range(2, K + 1)])
        bm = " ".join(f"j={j}:{v:.1e}" for j, v in band_max(cn, K))
        print(f"K={K:2d} |B(0)|={b0:.4f} density max={dens.max():.3f} min={dens.min():.3f} "
              f"Prop5.1 violations={viol} max|c_n|/bound={worst_ratio:.3f} | max|c_n| on [2^j,2^(j+1)): {bm}")
    print("== (2) random-angle zeros, 2^k zeros at radius 1 - 2^-k/k^2 ==")
    for K in (6, 8):
        for seed in (0, 1):
            zs = rand_zeros(K, seed)
            f = blaschke_fun(zs)
            N = 1 << 20
            t = np.arange(N) * (TWO_PI / N)
            psi = np.exp(-1j * t) * f(np.exp(1j * t))
            dens = hist_density(psi)
            cn = coeffs(f, n_grid(2 ** K), N=1 << 16)
            bm = " ".join(f"j={j}:{v:.1e}" for j, v in band_max(cn, K))
            print(f"K={K} seed={seed} zeros={len(zs)} |B(0)|={np.prod(np.abs(zs)):.4f} density max={dens.max():.3f} "
                  f"min={dens.min():.3f} |c_8|={cn[8]:.2e} | max|c_n| on [2^j,2^(j+1)): {bm}")
