"""Finite-n sanity checks of the 1D lemmas of constructor_A.md section 5.2 (evidence only).

pbar(n, mu, theta): L2-normalised Ferrers function (int_0^pi p^2 sin = 1), positive near theta=0,
computed by the standard normalised upward recursion in the degree, in mpmath (no underflow).
Checks:
  A(ii)  |p'/p| <= (n+4)/(2 sin theta) on (0, 0.1]              (mu = n/2)
  A(iii) log p - log[sqrt((2n+1)/(4 sin)) e^{-nS}] <= 0.5493(1+1/(4n)) + log(1/theta)/(2n)  (+ C n^{-1/2})
  P(i)   F(pi/2) >= 1/pi for mu = n/2 and mu = n/28
  P(iii) Q(first zero) >= n^{4/3};  sigma_p >= 0.28 n^{5/3} at the first zero (mu = n/2)
"""
import sys
import mpmath as mp

mp.mp.dps = 40

def pbar_and_deriv(n, mu, th):
    """Return (p, dp/dtheta) for the L2-normalised Ferrers function, sign fixed positive near 0."""
    x, s = mp.cos(th), mp.sin(th)
    # Pbar_mu^mu = sqrt((2mu+1)/2 * (2mu)!) / (2^mu mu!) * s^mu   (normalised, positive)
    lp = 0.5 * mp.log((2 * mu + 1) / mp.mpf(2)) + 0.5 * mp.loggamma(2 * mu + 1) - mu * mp.log(2) - mp.loggamma(mu + 1)
    pmm = mp.exp(lp) * s ** mu
    if n == mu:
        p_n, p_nm1 = pmm, mp.mpf(0)
    else:
        a, b = pmm, mp.sqrt(2 * mu + 3) * x * pmm
        prev = a
        for l in range(mu + 2, n + 1):
            c1 = mp.sqrt(mp.mpf(4 * l * l - 1) / (l * l - mu * mu))
            c2 = mp.sqrt(mp.mpf((l - 1) ** 2 - mu * mu) / (4 * (l - 1) ** 2 - 1))
            a, b = b, c1 * (x * b - c2 * a)
        p_n, p_nm1 = b, a
    # derivative in theta: (1-x^2) dP/dx = -n x P_n + sqrt((2n+1)/(2n-1)) sqrt(n^2-mu^2) P_{n-1}  (normalised)
    if n == mu:
        dp = mu * x / s * p_n
    else:
        dPdx = (-n * x * p_n + mp.sqrt(mp.mpf(2 * n + 1) / (2 * n - 1)) * mp.sqrt(n * n - mu * mu) * p_nm1) / (s * s)
        dp = -s * dPdx
    return p_n, dp

def Ssig(th):
    f = lambda u: mp.sqrt(max(1 / (4 * mp.sin(u) ** 2) - 1, 0))
    return mp.quad(f, [th, mp.pi / 6])

def Q(n, mu, th):
    return (n + mp.mpf(1) / 2) ** 2 - (mu * mu - mp.mpf(1) / 4) / mp.sin(th) ** 2

def first_zero(n, mu):
    thc = mp.asin(mp.sqrt(mu * mu - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2))
    # scan from theta_c with step ~ n^{-2/3}/40
    h = mp.mpf(n) ** (-mp.mpf(2) / 3) / 40
    t0 = thc
    p0, _ = pbar_and_deriv(n, mu, t0)
    while True:
        t1 = t0 + h
        p1, _ = pbar_and_deriv(n, mu, t1)
        if p1 * p0 < 0:
            return mp.findroot(lambda t: pbar_and_deriv(n, mu, t)[0], (t0, t1), solver="anderson"), thc
        t0, p0 = t1, p1

if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [56, 112, 224, 448, 896]
    for n in ns:
        m = n // 2
        print(f"=== n = {n}, m = n/2 = {m}")
        # A(ii)
        worst = mp.mpf(0)
        for th in [mp.mpf(j) / 1000 for j in range(5, 101, 5)]:
            p, dp = pbar_and_deriv(n, m, th)
            r = abs(dp / p) / ((n + 4) / (2 * mp.sin(th)))
            worst = max(worst, r)
        print(f"  A(ii): max_theta |p'/p| / ((n+4)/(2 sin)) on [0.005,0.1] = {mp.nstr(worst, 6)} (claim <= 1)")
        # A(iii)
        out = []
        for th in [mp.mpf("0.03"), mp.mpf("0.06"), mp.mpf("0.0970632485"), mp.mpf("0.2"), mp.mpf("0.4")]:
            p, _ = pbar_and_deriv(n, m, th)
            lhs = mp.log(p) - (0.5 * mp.log((2 * n + 1) / (4 * mp.sin(th))) - n * Ssig(th))
            rhs = mp.log(mp.sqrt(3)) * (1 + mp.mpf(1) / (4 * n)) + mp.log(1 / th) / (2 * n)
            out.append(f"th={mp.nstr(th,4)}: excess={mp.nstr(lhs,5)} vs allowance={mp.nstr(rhs,5)}")
        print("  A(iii): " + "; ".join(out))
        # P(i)
        for mu in [m, max(n // 28, 1)]:
            p, dp = pbar_and_deriv(n, mu, mp.pi / 2)
            F = p ** 2 + dp ** 2 / Q(n, mu, mp.pi / 2)
            print(f"  P(i): mu={mu}: F(pi/2) = {mp.nstr(F, 6)} (claim >= 1/pi = 0.31831)")
        # P(iii) and sigma_p
        z, thc = first_zero(n, m)
        Qz = Q(n, m, z)
        p, dp = pbar_and_deriv(n, m, z)
        sig = m * abs(dp) / mp.sin(z)
        print(f"  P(iii): theta_c={mp.nstr(thc,8)}, first zero={mp.nstr(z,8)}, z-theta_c={mp.nstr(z-thc,5)} "
              f">= pi/(2 sqrt Q(z))={mp.nstr(mp.pi/(2*mp.sqrt(Qz)),5)};  Q(z)/n^(4/3) = {mp.nstr(Qz / mp.mpf(n) ** (mp.mpf(4)/3), 5)}")
        print(f"  sigma_p at first zero / n^(5/3) = {mp.nstr(sig / mp.mpf(n) ** (mp.mpf(5)/3), 5)} (claim >= 0.28)")
