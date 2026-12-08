"""Certified one-sided bounds (monotone Riemann sums, 40-digit arithmetic) for
  Phi(theta) = int_theta^{pi/6} sqrt(1/(4 sin^2 t) - 1) dt   (integrand decreasing  -> right sums are lower bounds)
  I_kappa(a,b) = int_a^b sqrt(1 - kappa^2/sin^2 t) dt        (integrand increasing -> left sums are lower bounds)
Rounding errors at 40 digits are far below the margins printed."""
import mpmath as mp

mp.mp.dps = 40
h = lambda t: mp.sqrt(1 / (4 * mp.sin(t) ** 2) - 1)


def Phi_lower(theta, N):
    a, b = mp.mpf(theta), mp.pi / 6
    st = (b - a) / N
    return st * mp.fsum(h(a + (i + 1) * st) for i in range(N))


def Phi_upper(theta, N):
    a, b = mp.mpf(theta), mp.pi / 6
    st = (b - a) / N
    return st * mp.fsum(h(a + i * st) for i in range(N))


def I_lower(kappa, a, b, N):
    j = lambda t: mp.sqrt(max(1 - kappa ** 2 / mp.sin(t) ** 2, 0))
    a, b = mp.mpf(a), mp.mpf(b)
    st = (b - a) / N
    return st * mp.fsum(j(a + i * st) for i in range(N))


if __name__ == "__main__":
    L2 = mp.log(2)
    tb = mp.mpf('0.0970')
    lo = Phi_lower(tb, 20000)
    print("Phi(0.0970) >=", mp.nstr(lo, 12), " log2 =", mp.nstr(L2, 12), " margin =", mp.nstr(lo - L2, 6))
    up = Phi_upper(mp.mpf('0.0972'), 20000)
    print("Phi(0.0972) <=", mp.nstr(up, 12), " (< log2:", up < L2, ") => 0.0970 < theta_* < 0.0972")
    kap = mp.mpf(1) / 28
    Ilo = I_lower(kap, mp.asin(kap), tb, 20000)
    c_lo = Ilo / (14 * mp.pi)
    print("I_{1/28}(arcsin(1/28), 0.0970) >=", mp.nstr(Ilo, 12))
    print("certified: c_0(7) >= I/(14 pi) >=", mp.nstr(c_lo, 10))
