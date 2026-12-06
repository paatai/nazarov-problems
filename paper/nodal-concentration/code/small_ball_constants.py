"""Constants of the small-ball estimate (Lemma 7.6 and Remark 7.7 of main.tex).

Points x_1, ..., x_m on the circle of radius 5/(2n) about z, at angles 2 pi j/m.
Sigma_n = (P_n(cos d(x_j, x_k)))  is the covariance matrix of (f(x_j)); its limit
Sigma_inf = (J_0(|w_j - w_k|)), w_j = (5/2) e^{2 pi i j/m}, is a circulant matrix
with eigenvalues
    lambda_s = m * sum_{l = s mod m} J_l(5/2)^2,   s = 0, ..., m-1.
The script prints det Sigma_inf (as the product of the lambda_s and, as a
check, as a determinant), the constant C_m = 2^m (2 pi)^{-m/2} (det Sigma_inf / 2)^{-1/2},
and det Sigma_n / det Sigma_inf for a few n (evidence for the threshold n_m).

Usage:  python3 small_ball_constants.py
"""
import mpmath as mp

mp.mp.dps = 80
R = mp.mpf(5) / 2
LMAX = 120


def J2(l):
    return mp.besselj(l, R) ** 2


def det_inf_eig(m):
    lam = []
    for s in range(m):
        tot = mp.mpf(0)
        for l in range(-LMAX, LMAX + 1):
            if (l - s) % m == 0:
                tot += J2(l)
        lam.append(m * tot)
    return mp.fprod(lam), min(lam)


def det_inf_direct(m):
    w = [R * mp.expjpi(mp.mpf(2 * j) / m) for j in range(m)]
    A = mp.matrix(m, m)
    for j in range(m):
        for k in range(m):
            A[j, k] = mp.besselj(0, abs(w[j] - w[k]))
    return mp.det(A)


def det_n(m, n):
    r = R / n
    A = mp.matrix(m, m)
    for j in range(m):
        for k in range(m):
            c = mp.cos(r) ** 2 + mp.sin(r) ** 2 * mp.cos(2 * mp.pi * (j - k) / m)
            A[j, k] = mp.legendre(n, c)
    return mp.det(A)


def main():
    print("# small_ball_constants.py (80 significant digits; Bessel sums over |l| <= 120)")
    print(f"# J_l(5/2) for l = 0..4: " + ", ".join(mp.nstr(mp.besselj(l, R), 6) for l in range(5)))
    print("#  m   det Sigma_inf (eigenvalues)   (direct)        min eigenvalue   C_m          log C_m")
    for m in list(range(3, 13)) + [14, 16, 18, 20]:
        d, lmin = det_inf_eig(m)
        dd = det_inf_direct(m)
        Cm = mp.mpf(2) ** m * (2 * mp.pi) ** (-mp.mpf(m) / 2) * (d / 2) ** (-mp.mpf(1) / 2)
        print(f"{m:4d}   {mp.nstr(d, 6):>14}   {mp.nstr(dd, 6):>14}   {mp.nstr(lmin, 6):>12}"
              f"   {mp.nstr(Cm, 6):>10}   {mp.nstr(mp.log(Cm), 6):>8}")
    print("# det Sigma_n / det Sigma_inf")
    ns = [10, 30, 100, 300, 1000]
    print("#  m   " + "   ".join(f"n={n:<5d}" for n in ns))
    for m in (3, 6, 8, 10, 12):
        d, _ = det_inf_eig(m)
        print(f"{m:4d}   " + "   ".join(f"{mp.nstr(det_n(m, n) / d, 5):>7}" for n in ns))


if __name__ == "__main__":
    main()
