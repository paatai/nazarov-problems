"""Uniformity of Theorem A2 as p -> 2: at fixed eta the margins of (i), (ii) are analytic in delta = 2-p, vanish at delta = 0,
and have the right-signed derivative at delta = 0, so they hold for all delta in (0, delta_eta)."""
from mpmath import mp, mpf, diff, log
mp.dps = 30
def margins(delta, eta):
    p = 2 - delta
    tau = eta / (1 - eta)
    phi = ((1 + tau)**p + (1 - tau)**p) / 2
    Lam = (phi - 1) / tau**2 * (1 - eta)**(p - 2)
    psi = ((1 + eta)**2 + eta**2)**(p / 2) - (1 + eta)**p
    return psi / eta**2 - Lam, 1 - eta**(2 - p) * Lam          # (i) and (ii) margins, both must be > 0
for eta in [mpf('0.1'), mpf('0.2'), mpf('0.3'), mpf('0.4'), mpf('0.43'), mpf('0.44')]:
    m0 = margins(mpf(0), eta)
    d1 = diff(lambda d: margins(d, eta)[0], 0); d2 = diff(lambda d: margins(d, eta)[1], 0)
    print(f'eta={float(eta)}: margins at delta=0: {float(m0[0]):.2e},{float(m0[1]):.2e};  d/ddelta at 0: (i) {float(d1):+.5f}  (ii) {float(d2):+.5f}')
