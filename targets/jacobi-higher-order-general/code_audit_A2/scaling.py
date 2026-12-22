# Curated by Paata Ivanisvili
# Slow waves at critical frequencies in GENERAL position with an exact resonance omega_1+omega_4 = omega_2+omega_3.
# alpha_n = sum_k A_k z_k(A_k' n) e^{i omega_k n} + V, V = the cubic correction of Lemma 4.  Prediction of Lemmas 3, 4:
#   H(alpha) ~ sum_{m=2} D_k int |z''|^2+6|z|^2|z'|^2+((|z|^2)')^2+2|z|^6 + sum_{m=1} D_k int |z'|^2+|z|^4,
# no interaction between different critical frequencies in the limit.
import numpy as np
from circle import weight_coeffs, D_const, H_local

rng = np.random.default_rng(7)
TW = 2 * np.pi


def envelope(seed):
    r = np.random.default_rng(seed)
    a, b, c0, d = r.normal(size=4)
    e = r.uniform(-0.5, 0.5)
    return lambda t: (0.8 + 0.4j * a + 0.5 * b * t) * np.exp(-(t - e)**2 / 2 + 1j * (0.7 * c0 * t + 0.2 * d * t**2))


def functional(z, m, scale, amp, T=12.0, npts=200001):
    """z(t) amplitude amp, argument scale*n; exact value of the limit functional in the variable n"""
    s = np.linspace(-T, T, npts)
    h = s[1] - s[0]
    f = amp * z(s)
    d1 = np.gradient(f, h, edge_order=2) * scale
    d2 = np.gradient(d1, h, edge_order=2) * scale
    r2 = np.abs(f)**2
    dr = np.gradient(r2, h, edge_order=2) * scale
    dens = np.abs(d1)**2 + r2**2 if m == 1 else np.abs(d2)**2 + 6 * r2 * np.abs(d1)**2 + dr**2 + 2 * r2**3
    return dens.sum() * h / scale


def run(points, mult, eps_list, seeds, correction=True, waves=None):
    c = weight_coeffs(points, mult)
    K = len(points)
    D = [D_const(c, o, m) for o, m in zip(points, mult)]
    zs = [envelope(s) for s in seeds]
    out = []
    for eps in eps_list:
        amp = [eps if m == 2 else eps**(5 / 3) for m in mult]
        if waves is not None:
            amp = [a * w for a, w in zip(amp, waves)]
        sc = [eps if m == 2 else eps**(5 / 3) for m in mult]
        L = int(9 / min(sc))
        n = np.arange(-L, L + 1)
        Z = [amp[k] * zs[k](sc[k] * n) for k in range(K)]
        al = sum(Z[k] * np.exp(1j * points[k] * n) for k in range(K))
        if correction:
            V = np.zeros(len(n), complex)
            for a in range(K):
                for b in range(K):
                    for d in range(K):
                        s = points[a] - points[b] + points[d]
                        if min(abs(np.sin((s - o) / 2)) for o in points) < 1e-9:
                            continue
                        f = 0.5 * (1 + 1 / np.tan((s - points[a]) / 2) / np.tan((s - points[d]) / 2))
                        V -= 0.5 * f * Z[a] * np.conj(Z[b]) * Z[d] * np.exp(1j * s * n)
            al = al + V
        pred = sum(D[k] * functional(zs[k], mult[k], sc[k], amp[k]) for k in range(K))
        out.append(H_local(al, c) / pred)
    return out


if __name__ == "__main__":
    R = (0.3, 1.1, 2.0, 2.8)                                    # 0.3+2.8 = 1.1+2.0
    R2 = (0.4, 1.3, 2.2, -1.0)                                  # arithmetic progression 0.4, 1.3, 2.2: 2*1.3 = 0.4+2.2
    eps = (0.04, 0.02, 0.01, 0.005)
    print("ratio H/prediction for eps =", eps)
    for pts, mult in ((R, (2, 2, 2, 2)), (R2, (2, 2, 2, 2)), ((0.3, 1.1), (2, 2)), ((0.5,), (2,))):
        for sd in (1, 2):
            print("  points", pts, "m", mult, "seed", sd, np.round(run(pts, mult, eps, [sd * 10 + k for k in range(len(pts))]), 5))
    print("mixed multiplicities (eps smaller lengths for m=1: amplitude and scale eps^(5/3))")
    for pts, mult in ((R, (2, 1, 1, 2)), (R, (1, 2, 2, 1)), (R2, (2, 1, 2, 1))):
        print("  points", pts, "m", mult, np.round(run(pts, mult, (0.08, 0.04, 0.02), [31, 32, 33, 34]), 5))
    print("without the correction V (must be larger, by a fixed factor):", np.round(run(R, (2, 2, 2, 2), eps, [11, 12, 13, 14], correction=False), 4))
