"""Evidence only: the tube covariance bound of Lemma 3.1 for a power-law kernel in class A.

q(z) = (1 + z1^2 + z2^2)^(-beta/2), beta = 3 (principal branch), holomorphic on the tube |Im z| < 1/sqrt(2)
where Re(1 + z.z) = 1 + |x|^2 - |y|^2 > 0.  We take tau = 1/2.

1. A = sup_{x real, |y| <= tau} |q(x+iy)| (1+|x|)^beta  (sampled).
2. For z = a+ib, w = c+id with |b|,|d| <= tau, compare
       I1 = |int q(z-u) q(w-u) du|,   I2 = |int q(z-u) conj(q(w-u)) du|
   with K0 (1+|a-c|)^(-beta), K0 = 2^(beta+1) c_beta A^2, c_beta = 2 pi / ((beta-1)(beta-2)).
Prints the ratios max(I1,I2) / (K0 (1+r)^(-beta)) (Lemma 3.1 says <= 1) and (1+r)^beta max(I1,I2)
(roughly constant for large r: power-law decay, not Gaussian).
"""
import numpy as np

BETA = 3.0
TAU = 0.5


def q(z1, z2):
    return (1.0 + z1 * z1 + z2 * z2) ** (-BETA / 2)


def sup_A():
    rng = np.random.default_rng(1)
    r = np.concatenate([np.linspace(0, 5, 501), np.geomspace(5, 400, 400)])
    best = 0.0
    for _ in range(40):
        th = rng.uniform(0, 2 * np.pi)
        ph = rng.uniform(0, 2 * np.pi)
        s = rng.uniform(0, TAU)
        x1, x2 = r * np.cos(th), r * np.sin(th)
        y1, y2 = s * np.cos(ph), s * np.sin(ph)
        best = max(best, np.max(np.abs(q(x1 + 1j * y1, x2 + 1j * y2)) * (1 + r) ** BETA))
    for s in np.linspace(0, TAU, 11):  # y parallel to x is the worst direction near |x| ~ |y|
        x1 = r
        best = max(best, np.max(np.abs(q(x1 + 1j * s, 0 * r)) * (1 + r) ** BETA))
    return best


def tube_cov(r, b, d, half=70.0, step=0.1):
    g = np.arange(-half, half + step / 2, step)
    u1, u2 = np.meshgrid(g, g, indexing="ij")
    # z = (r/2, 0) + i b, w = (-r/2, 0) + i d, grid centred at the midpoint
    qz = q(r / 2 - u1 + 1j * b[0], -u2 + 1j * b[1])
    qw = q(-r / 2 - u1 + 1j * d[0], -u2 + 1j * d[1])
    w = step * step
    return abs(np.sum(qz * qw) * w), abs(np.sum(qz * np.conj(qw)) * w)


def main():
    A = sup_A()
    c_beta = 2 * np.pi / ((BETA - 1) * (BETA - 2))
    K0 = 2 ** (BETA + 1) * c_beta * A * A
    print(f"A ~ {A:.4f}  c_beta = {c_beta:.4f}  K0 = {K0:.3f}  ||q||_2^2 = {np.pi / (BETA - 1):.4f}")
    shifts = [((0.0, 0.0), (0.0, 0.0)), ((TAU * 0.99, 0.0), (-TAU * 0.99, 0.0)),
              ((0.0, TAU * 0.99), (0.0, TAU * 0.99)), ((0.35, 0.35), (-0.35, 0.35))]
    print(" r     Im z         Im w         |EPsiPsi|   |EPsiconjPsi|  ratio_to_bound  (1+r)^b*max")
    worst = 0.0
    for r in [0, 1, 2, 5, 10, 20, 40]:
        for b, d in shifts:
            i1, i2 = tube_cov(float(r), b, d)
            m = max(i1, i2)
            ratio = m / (K0 * (1 + r) ** (-BETA))
            worst = max(worst, ratio)
            print(f"{r:3d}  {str(b):12s} {str(d):12s} {i1:11.5f} {i2:12.5f}  {ratio:14.4f}  {m * (1 + r) ** BETA:10.4f}")
    print(f"worst ratio to the Lemma 3.1 bound: {worst:.4f} (<= 1 expected)")


if __name__ == "__main__":
    main()
