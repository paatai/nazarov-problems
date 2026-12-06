"""Independent high-precision recomputation of the explicit constants in constructor_A.md (audit).

Uses monotone majorants (no reliance on 'decreasing in n' claims):
  k/n <= 0.22 + 1/n,  K2 = ceil(sqrt n) <= sqrt n + 1,  j2 <= 8 ln n + 1,  N/T <= 1/(theta sqrt n - 1/N),
  exp(-L^2 N/(4T)) <= exp(-sqrt n/(4 theta)),  2T/(N sqrt n) <= 2 theta.
"""
import mpmath as mp

mp.mp.dps = 40


def thmB_bounds(n):
    n = mp.mpf(n)
    L = mp.ceil(mp.sqrt(n))
    N = n + L + 1
    k = mp.ceil(mp.mpf('0.22') * n)
    # p=2 side
    g2 = mp.mpf('0.02')
    K2 = mp.ceil(mp.sqrt(n))
    j2 = mp.ceil(8 * mp.log(n))
    B_exact = k / n + g2 + j2 * K2 / (n + 1)
    B_major = mp.mpf('0.22') + 1 / n + g2 + (8 * mp.log(n) + 1) * (mp.sqrt(n) + 1) / (n + 1)
    PR = mp.e ** (-2 * g2**2 * K2) / (1 - mp.e ** (-2 * g2**2))
    PJ = mp.mpf('2.85') * K2 ** mp.mpf('0.97') * mp.e ** (-j2 / 2)
    Ccr = N * (n + L) * (L + 1) * (mp.log(16 * (L + 1) * (n + L)) + 1) + 1
    C2b = (PR + PJ) * Ccr / N
    # p=3 side
    rho0, g3, K3, j3 = mp.mpf('0.187'), mp.mpf('0.02'), mp.mpf(15540), 32
    theta, eta = mp.mpf('0.05'), mp.mpf('0.01')
    a = 1 / (1 + mp.sqrt((1 - rho0 + 2 * g3) / (rho0 - 2 * g3)))
    phi_a = (rho0 - g3) * (1 - a)**2 - (1 - rho0 + g3) * a**2
    T = mp.floor(theta * N * mp.sqrt(n))
    aT_exact = a * mp.e ** (-(j3 * mp.sqrt(K3 / (n - K3)) + 2 * T / (N * mp.sqrt(n))))
    aT_major = a * mp.e ** (-(j3 * mp.sqrt(K3 / (n - K3)) + 2 * theta))
    PR3 = mp.e ** (-2 * g3**2 * K3) / (1 - mp.e ** (-2 * g3**2))
    PJ3 = mp.mpf('2.85') * K3 ** mp.mpf('0.97') * mp.e ** (-mp.mpf(j3) / 2)
    NT = N / T
    NT_major = 1 / (theta * mp.sqrt(n) - 1 / N)
    hand = (NT + 4 * mp.e ** (-L**2 * N / (4 * T))) / eta
    hand_major = (NT_major + 4 * mp.e ** (-mp.sqrt(n) / (4 * theta))) / eta
    PA = 1 - mp.e ** (-mp.mpf('0.1') + 1 / N) - 40 / k
    P3 = PA - PR3 - PJ3 - NT - hand
    P3_major = (1 - mp.e ** (-mp.mpf('0.1'))) - 40 / (mp.mpf('0.22') * n) - PR3 - PJ3 - NT_major - hand_major
    LB3 = T * P3 / (N * mp.sqrt(n))
    return dict(B=B_exact, B_major=B_major, C2b=C2b, a=a, phi_a=phi_a, phi_a_over_g=phi_a / g3, aT=aT_exact,
                aT_major=aT_major, PR3=PR3, PJ3=PJ3, P3=P3, P3_major=P3_major, LB3_over_NsqrtN=LB3,
                ratio=T * P3 / (N * (mp.log(n) + 3)))


def star_bounds(n):
    n = mp.mpf(n)
    N = n + 1
    q = 1 - 1 / N
    alpha = mp.log(mp.mpf(5) / 4)
    beta = mp.log(5)
    k1 = mp.ceil(alpha * N)
    k2 = mp.floor(beta * N)
    Pi = q**k1 - q**(k2 + 1) - 4 / ((n - 1) * q**k2) - 4 * q**k1 / ((n - 1) * (1 - q**k1)**2)
    h = 1 + (n - 1) / 2 * (1 - q**k1)
    z = (n - 1) / 2 * q**k2
    LB = Pi / 2 * (n * mp.log(min(h, z) / 2) - n - 2)
    simp = (mp.mpf('0.6') - 102 / (n - 1)) / 2 * (n * (mp.log(n - 1) - mp.log(20) - 1) - 4)
    UBi = N + mp.mpf(2) ** (-n / 4) * (N * mp.log(64) + N + 1)
    UBii = N + mp.mpf(2) ** (-mp.sqrt(n) / 2) * (N * mp.log(16 * n) + N + 1)
    return dict(LB_over_NlnN=LB / (N * mp.log(n)), simp_over_NlnN=simp / (N * mp.log(n)), Pi=Pi,
                simp_le_LB=simp <= LB, UBi_over_N=UBi / N, UBii_over_N=UBii / N)


if __name__ == "__main__":
    print("B.5: E e^{G_1/2} =", mp.nstr(1 / (2 - mp.e ** mp.mpf('0.5')), 8),
          "; g(2) =", mp.nstr(-2 * mp.log(1 - (mp.e ** mp.mpf('0.5') - 1) / 2), 8))
    for n in [1000, 1001, 1500, 3000, 10**4, 10**6, 10**9]:
        s = star_bounds(n)
        print("star n=%d:" % n, {kk: (mp.nstr(v, 8) if not isinstance(v, bool) else v) for kk, v in s.items()})
    for n in [4 * 10**10, 4 * 10**10 + 1, 5 * 10**10, 10**11, 10**13, 10**16, 10**20]:
        b = thmB_bounds(n)
        print("broom n=%.3g:" % n, {kk: mp.nstr(v, 8) for kk, v in b.items()})
    # dense grid with the monotone majorants
    worst = None
    n = mp.mpf(4 * 10**10)
    ok = True
    while n < mp.mpf(10) ** 24:
        b = thmB_bounds(n)
        if not (b['B_major'] <= mp.mpf(1) / 4 and b['C2b'] <= 1 and b['aT_major'] > mp.mpf('0.26')
                and b['P3_major'] >= mp.mpf('0.0763')):
            ok = False
            print("FAIL at", n)
        n *= mp.mpf('1.05')
    print("monotone-majorant conditions hold on grid 4e10..1e24 (ratio 1.05):", ok)
