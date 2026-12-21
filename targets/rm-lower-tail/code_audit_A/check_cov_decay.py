"""Evidence only (hostile audit A, rm-lower-tail).

Covariance K = q*q of the radial kernel q_beta(x) = (1+|x|^2)^(-beta/2) in R^3, computed by the exact
radial convolution formula
    (f*g)(rho) = (2 pi / rho) * int_0^inf f(r) r [G(r+rho) - G(|r-rho|)] dr,   G'(t) = t g(t),
and compared with the predicted large-|y| behaviour:
    beta < 3 : K(y) ~ C_R |y|^(3-2 beta), C_R the Riesz composition constant
               pi^(3/2) Gamma((3-b)/2)^2 Gamma(b-3/2) / (Gamma(b/2)^2 Gamma(3-b)),
    beta = 3 : K(y) ~ 8 pi |y|^(-3) log|y|  (slow, log corrections),
    beta > 3 : K(y) ~ 2 (int q) |y|^(-beta),  int q = 2 pi B(3/2, (beta-3)/2).
The exponent 3-2beta is the order alpha = 2beta-m of the spectral singularity used when comparing
Proposition D with the persistence bounds of Feldheim-Feldheim-Muirhead.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 check_cov_decay.py
"""
import math

from scipy.integrate import quad
from scipy.special import beta as B, gamma as Gm


def K(rho, b):
    f = lambda r: (1 + r * r) ** (-b / 2)
    if abs(b - 2) < 1e-12:
        G = lambda t: 0.5 * math.log1p(t * t)
    else:
        G = lambda t: (1 + t * t) ** (1 - b / 2) / (2 - b)
    h = lambda r: f(r) * r * (G(r + rho) - G(abs(r - rho)))
    tot = 0.0
    for a, c in ((0, rho), (rho, 2 * rho)):
        tot += quad(h, a, c, limit=400, epsabs=0, epsrel=1e-10)[0]
    tot += quad(h, 2 * rho, math.inf, limit=400, epsabs=0, epsrel=1e-10)[0]
    return 2 * math.pi / rho * tot


def main():
    rhos = [1e1, 1e2, 1e3, 1e4]
    for b in (1.75, 2.25, 2.75):
        CR = math.pi ** 1.5 * Gm((3 - b) / 2) ** 2 * Gm(b - 1.5) / (Gm(b / 2) ** 2 * Gm(3 - b))
        ratios = [K(r, b) * r ** (2 * b - 3) / CR for r in rhos]
        print(f"beta={b}: K(rho) rho^(2beta-3) / C_R at rho=1e1..1e4: " + ", ".join(f"{x:.4f}" for x in ratios))
    b = 3.0
    ratios = [K(r, b) * r ** 3 / (8 * math.pi * math.log(r)) for r in rhos]
    print("beta=3: K(rho) rho^3 / (8 pi log rho) at rho=1e1..1e4: " + ", ".join(f"{x:.4f}" for x in ratios))
    for b in (3.5, 4.0):
        Iq = 2 * math.pi * B(1.5, (b - 3) / 2)
        ratios = [K(r, b) * r ** b / (2 * Iq) for r in rhos]
        print(f"beta={b}: K(rho) rho^beta / (2 int q) at rho=1e1..1e4: " + ", ".join(f"{x:.4f}" for x in ratios))


if __name__ == "__main__":
    main()
