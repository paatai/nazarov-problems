"""Constants of the local count of nodal lines (Lemma 7.4 and Remark 7.5 of main.tex).

For a strip half-width beta, a ball radius kappa/n, a threshold n0 and an
interval half-length ell, the proof of Lemma 7.4 uses

  q    = 9 e sinh(beta) / (2 kappa)                     (must be < 1)
  R*   = n0 arcsin(kappa/n0) + 3 cosh(beta)             (radius, units 1/n)
  C_M  = exp(kappa + 9 sinh(beta)^2 / (2 n0)) / (1 - q)
  p    = ceil((pi/ell - 1)/2),   K_j = (beta/ell) exp(pi (2|j|+1) ell / beta)
  C_J  = sum_{|j|<=p} (1 + K_j) / log(beta / (2 ell))

and then C_B = 9/(4 c_FK) + C_J log C_M.
Choice (B) is the one used in the paper (beta = 3/2, kappa = 57/2, n0 = 100,
ell = pi/9, p = 4); choice (A) only illustrates that a radius close to 3/n is
possible at the price of an enormous C_J (Remark 7.5).
The script also checks by quadrature that the Poisson kernel P_y of the strip
{0 < Im < beta} gives the lower boundary line the mass 1 - y/beta.

Usage:  python3 lemma7_constants.py
"""
import mpmath as mp

mp.mp.dps = 30


def constants(beta, kappa, n0, ell):
    beta, kappa, ell = mp.mpf(beta), mp.mpf(kappa), mp.mpf(ell)
    q = 9 * mp.e * mp.sinh(beta) / (2 * kappa)
    Rstar = n0 * mp.asin(kappa / n0) + 3 * mp.cosh(beta)
    logCM = kappa + 9 * mp.sinh(beta) ** 2 / (2 * n0) - mp.log(1 - q)
    p = int(mp.ceil((mp.pi / ell - 1) / 2))
    K = [beta / ell * mp.exp(mp.pi * (2 * abs(j) + 1) * ell / beta) for j in range(-p, p + 1)]
    CJ = mp.fsum(1 + k for k in K) / mp.log(beta / (2 * ell))
    return q, Rstar, logCM, p, max(K), CJ


def poisson_mass(beta, y):
    P = lambda x: mp.sin(mp.pi * y / beta) / (2 * beta * (mp.cosh(mp.pi * x / beta) - mp.cos(mp.pi * y / beta)))
    return mp.quad(P, [-mp.inf, 0, mp.inf])


def main():
    print("# lemma7_constants.py (30 significant digits)")
    for name, beta, kappa, n0, ell in (("B", 1.5, 28.5, 100, mp.pi / 9),
                                       ("A", 0.02, 1.0, 10, 0.02 / (2 * mp.e))):
        q, Rstar, logCM, p, Kmax, CJ = constants(beta, kappa, n0, ell)
        print(f"choice ({name}): beta={beta}, kappa={kappa}, n0={n0}, ell={mp.nstr(ell, 6)}, p={p}")
        print(f"  q            = {mp.nstr(q, 6)}")
        print(f"  R*           = {mp.nstr(Rstar, 8)}")
        print(f"  log C_M      = {mp.nstr(logCM, 8)}")
        print(f"  max_j K_j    = {mp.nstr(Kmax, 6)}")
        print(f"  C_J          = {mp.nstr(CJ, 8)}")
        print(f"  C_J log C_M  = {mp.nstr(CJ * logCM, 8)}   (C_B = 9/(4 c_FK) + this)")
    print("Poisson kernel of the strip {0 < Im < beta}: total mass of the lower boundary line")
    for beta, y in ((1.5, 0.3), (1.5, 0.75), (0.5, 0.1)):
        print(f"  beta={beta}, y={y}: quadrature {mp.nstr(poisson_mass(beta, y), 12)},"
              f" 1 - y/beta = {mp.nstr(1 - mp.mpf(y) / beta, 12)}")


if __name__ == "__main__":
    main()
