"""Constants of the local zero-count bound (Lemma 7.4 of main.tex).

For a strip half-width tau, a ball radius kappa/n, a threshold n0 and an
interval half-length ell, the proof of Lemma 7.4 uses

  q    = 9 e sinh(tau) / (2 kappa)                      (must be < 1)
  R*   = n0 arcsin(kappa/n0) + 3 cosh(tau)              (radius, units 1/n)
  C_M  = exp(kappa + 9 sinh(tau)^2 / (2 n0)) / (1 - q)
  p    = ceil((pi/ell - 1)/2),   K_j = (tau/ell) exp(pi (2|j|+1) ell / tau)
  C_J  = sum_{|j|<=p} (1 + K_j) / log(tau / (2 ell))

and then C_11 = C_J and C_10 = 9/(4 c_FK) + C_J log C_M.
Choice (B) is the one used in the paper; choice (A) only illustrates that a
radius close to 3/n is possible at the price of an enormous C_J.
The script also checks the normalisation of the Poisson kernel of the strip
by quadrature.

Usage:  python3 lemma7_constants.py
"""
import mpmath as mp

mp.mp.dps = 30


def constants(tau, kappa, n0, ell):
    tau, kappa, ell = mp.mpf(tau), mp.mpf(kappa), mp.mpf(ell)
    q = 9 * mp.e * mp.sinh(tau) / (2 * kappa)
    Rstar = n0 * mp.asin(kappa / n0) + 3 * mp.cosh(tau)
    logCM = kappa + 9 * mp.sinh(tau) ** 2 / (2 * n0) - mp.log(1 - q)
    p = int(mp.ceil((mp.pi / ell - 1) / 2))
    K = [tau / ell * mp.exp(mp.pi * (2 * abs(j) + 1) * ell / tau) for j in range(-p, p + 1)]
    CJ = mp.fsum(1 + k for k in K) / mp.log(tau / (2 * ell))
    return q, Rstar, logCM, p, max(K), CJ


def poisson_mass(tau, eta):
    P = lambda x: mp.sin(mp.pi * eta / tau) / (2 * tau * (mp.cosh(mp.pi * x / tau) - mp.cos(mp.pi * eta / tau)))
    return mp.quad(P, [-mp.inf, 0, mp.inf])


def main():
    print("# lemma7_constants.py (30 significant digits)")
    for name, tau, kappa, n0, ell in (("B", 1.5, 28.5, 100, mp.pi / 9),
                                      ("A", 0.02, 1.0, 10, 0.02 / (2 * mp.e))):
        q, Rstar, logCM, p, Kmax, CJ = constants(tau, kappa, n0, ell)
        print(f"choice ({name}): tau={tau}, kappa={kappa}, n0={n0}, ell={mp.nstr(ell, 6)}, p={p}")
        print(f"  q            = {mp.nstr(q, 6)}")
        print(f"  R*           = {mp.nstr(Rstar, 8)}")
        print(f"  log C_M      = {mp.nstr(logCM, 8)}")
        print(f"  max_j K_j    = {mp.nstr(Kmax, 6)}")
        print(f"  C_J = C_11   = {mp.nstr(CJ, 8)}")
        print(f"  C_J log C_M  = {mp.nstr(CJ * logCM, 8)}   (C_10 = 9/(4 c_FK) + this)")
    print("Poisson kernel of the strip {0 < Im < tau}: total mass of the bottom side")
    for tau, eta in ((1.5, 0.3), (1.5, 0.75), (0.5, 0.1)):
        print(f"  tau={tau}, eta={eta}: quadrature {mp.nstr(poisson_mass(tau, eta), 12)},"
              f" 1 - eta/tau = {mp.nstr(1 - mp.mpf(eta) / tau, 12)}")


if __name__ == "__main__":
    main()
