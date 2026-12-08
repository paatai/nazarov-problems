"""Evidence only.
(1) Staggered-cluster example (sharpness of K1(b)): check separation >= 3.8 r1 and coverage of
    [L, 2L - r1] by the radial windows (R_k - r1/4, R_k + r1/4); count clusters per ball to check the
    niceness count used in the proof (<= 5 for r <= r1, <= 5.83 (r/r1)^2 for r >= r1).
(2) Exponent arithmetic of K2/K3: a*(s), b(s) for 1<s<2 and s=2, and the s>2 exponent
    b(s) = sup_{0<a<1/s} a / (1 + (s-a)(1+kappa)),  kappa = (2+a)(s-2)/(1-a s).
"""
import numpy as np


def clusters(L, r1):
    N = int(np.floor(2 * L / r1))
    k = np.arange(N)
    R = L + k * r1 / 2
    phi = (k % 8) * 4 * r1 / L
    C = np.stack([R * np.cos(phi), R * np.sin(phi)], axis=1)
    return R, C


def check_clusters(L=1.0, r1=1 / 200):
    R, C = clusters(L, r1)
    # separation (brute force over neighbours in index, |k-k'| <= 40 suffices since radial gap grows)
    N = len(R); sep = np.inf
    for d in range(1, 41):
        dist = np.linalg.norm(C[d:] - C[:-d], axis=1)
        sep = min(sep, dist.min())
    # coverage
    ts = np.linspace(L, 2 * L - r1, 200001)
    idx = np.clip(np.round((ts - L) / (r1 / 2)).astype(int), 0, N - 1)
    covered = np.abs(ts - R[idx]) < r1 / 4 + 1e-15
    # counts of clusters met by balls B(x, r): centres within r + r1
    rng = np.random.default_rng(0)
    worst_small, worst_large = 0, 0.0
    for _ in range(4000):
        x = C[rng.integers(N)] + rng.normal(size=2) * r1 * 3
        for r in [0.25 * r1, 0.5 * r1, r1]:
            cnt = np.sum(np.linalg.norm(C - x, axis=1) < r + r1)
            worst_small = max(worst_small, cnt)
        for r in [2 * r1, 5 * r1, 20 * r1, 100 * r1]:
            cnt = np.sum(np.linalg.norm(C - x, axis=1) < r + r1)
            worst_large = max(worst_large, cnt / (r / r1) ** 2)
    return sep / r1, covered.mean(), worst_small, worst_large


def b_s_gt2(s, n=200000):
    a = np.linspace(1e-6, 1 / s - 1e-6, n)
    kap = (2 + a) * (s - 2) / (1 - a * s)
    b = a / (1 + (s - a) * (1 + kap))
    i = np.argmax(b)
    return b[i], a[i]


if __name__ == "__main__":
    for r1 in [1 / 100, 1 / 400]:
        sep, cov, ws, wl = check_clusters(1.0, r1)
        print(f"r1 = {r1:.4f}: min separation / r1 = {sep:.3f} (proof: >= 3.83), coverage of [L,2L-r1] = {cov:.6f},"
              f" max #clusters met (r<=r1) = {ws} (proof <= 5), max #/(r/r1)^2 (r>=r1) = {wl:.3f} (proof <= 5.83)")
    print()
    print("  s     a*(s)    b-sup (1<s<2: (s-1)/(s+3); s=2: 1/5)")
    for s in [1.1, 1.3, 1.5, 1.7, 1.9, 1.99]:
        print(f"{s:5.2f}  {min((s-1)/2, 1/s):.4f}   {(s-1)/(s+3):.4f}")
    print(f" 2.00  {0.5:.4f}   {0.2:.4f}")
    print()
    print("  s     a*(s)=1/s   b(s) (sup over a<1/s)   argmax a   b at a=1/(2s)")
    for s in [2.01, 2.1, 2.5, 3.0, 4.0, 6.0, 10.0]:
        b, am = b_s_gt2(s)
        a = 1 / (2 * s); kap = (2 + a) * (s - 2) / (1 - a * s)
        bh = a / (1 + (s - a) * (1 + kap))
        print(f"{s:5.2f}  {1/s:.4f}      {b:.5f}                 {am:.4f}     {bh:.5f}")
