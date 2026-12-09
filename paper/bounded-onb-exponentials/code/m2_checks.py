"""Constructor D: checks for the m = 2 theorem and the structure lemma.

(1) Structure lemma: X_{kl} = <E U_l, U_k>_mu = c_{k-l} - c_{k+l+2} equals the U_k-coefficient of U_l(-i d/dLam) E,
    i.e. [U_l(-i d/dLam) gamma_k](Lam); in particular X_{k1} = -2i sigma_k gamma_k, sigma_k = k/Lam - J_{k+2}/J_{k+1}.
    (mpmath, 50 digits, derivatives by mp.diff.)
(2) Lemma (ratio increments): for n >= 2, Lam <= theta (n+1), j >= n+1: q_j = J_{j+1}/J_j decreasing and
    0 <= d_j = q_j - q_{j+1} <= c' Lam/((j+1)(j+2)), c' = 2/(beta^2 - theta^2), beta = 2 - theta r.
(3) Sonine energy: E_nu(x) = u'^2 + (1 - (nu^2 - 1/4)/x^2) u^2 <= 2/pi, u = sqrt(x) J_nu(x)  (grid check).
(4) Decimal constants of the proof of the m = 2 theorem, in ball arithmetic (python-flint arb).
Evidence for (1)-(3); (4) certifies the decimal inequalities used in the proof."""
import os, sys
import mpmath as mp
from flint import arb, ctx

out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "m2_checks.txt"), "w")


def say(s=""):
    print(s, flush=True)
    out.write(s + "\n")
    out.flush()


# (1) structure lemma
mp.mp.dps = 50
IP = [1, 1j, -1, -1j]
worst = mp.mpf(0)
for Lam in (mp.mpf("0.7"), mp.mpf("3.3"), mp.mpf("11.9"), mp.mpf("27.25")):
    c = lambda s: IP[s % 4] * mp.besselj(s, Lam)
    gam = lambda k, L: 2 * (k + 1) * IP[k % 4] * mp.besselj(k + 1, L) / L
    for k in range(0, 30, 3):
        # l = 1: U_1(t) = 2t, t E = -i dE/dLam
        X1 = c(k - 1) - c(k + 3) if k >= 1 else c(-1) - c(3)
        d1 = -2j * mp.diff(lambda L: gam(k, L), Lam)
        sig = k / Lam - mp.besselj(k + 2, Lam) / mp.besselj(k + 1, Lam)
        e1 = abs(X1 - d1) + abs(X1 - (-2j) * sig * gam(k, Lam))
        # l = 2: U_2 = 4t^2 - 1 -> -4 d^2/dLam^2 - 1
        X2 = c(k - 2) - c(k + 4)
        d2 = -4 * mp.diff(lambda L: gam(k, L), Lam, 2) - gam(k, Lam)
        # l = 3: U_3 = 8t^3 - 4t -> 8 i d^3 + 4 i d
        X3 = c(k - 3) - c(k + 5)
        d3 = 8j * mp.diff(lambda L: gam(k, L), Lam, 3) + 4j * mp.diff(lambda L: gam(k, L), Lam)
        worst = max(worst, e1, abs(X2 - d2), abs(X3 - d3))
say(f"(1) structure lemma, max |X_kl - [U_l(-i d/dLam) gamma_k]| over Lam in {{0.7,3.3,11.9,27.25}}, k<30, l<=3: "
    f"{mp.nstr(worst, 3)}")

# (2) ratio increments
theta = mp.mpf("0.7254")
r = (1 - mp.sqrt(1 - theta ** 2)) / theta
beta = 2 - theta * r
cp = 2 / (beta ** 2 - theta ** 2)
mp.mp.dps = 30
worst_ratio = mp.mpf(0)
mono = True
for n in (2, 3, 5, 10, 40, 200):
    for frac in (0.05, 0.3, 0.6, 0.9, 1.0):
        Lam = theta * (n + 1) * frac
        q = {j: mp.besselj(j + 1, Lam) / mp.besselj(j, Lam) for j in range(n + 1, n + 80)}
        for j in range(n + 1, n + 78):
            dj = q[j] - q[j + 1]
            if dj < 0:
                mono = False
            worst_ratio = max(worst_ratio, dj / (cp * Lam / ((j + 1) * (j + 2))))
say(f"(2) theta={mp.nstr(theta, 6)} r={mp.nstr(r, 10)} beta={mp.nstr(beta, 10)} c'={mp.nstr(cp, 10)}; "
    f"q decreasing on all tested (n, Lam, j): {mono}; max d_j / (c' Lam/((j+1)(j+2))) = {mp.nstr(worst_ratio, 6)}")

# (3) Sonine energy
worstE = mp.mpf(0)
for nu in (1, 2, 5, 20, 100):
    for x in [mp.mpf(nu) * f for f in (0.2, 0.5, 0.9, 1.0, 1.1, 1.5, 2, 3, 5, 10)]:
        u = mp.sqrt(x) * mp.besselj(nu, x)
        up = mp.besselj(nu, x) / (2 * mp.sqrt(x)) + mp.sqrt(x) * mp.besselj(nu, x, derivative=1)
        E = up ** 2 + (1 - (nu ** 2 - mp.mpf(1) / 4) / x ** 2) * u ** 2
        worstE = max(worstE, E * mp.pi / 2)
say(f"(3) max (pi/2) E_nu(x) over the grid = {mp.nstr(worstE, 10)} (must be <= 1)")

# (4) constants, ball arithmetic
ctx.prec = 200
th = arb("0.7254")
rr = (1 - (1 - th ** 2).sqrt()) / th
bb = 2 - th * rr
cpa = 2 / (bb ** 2 - th ** 2)
cD = cpa * th ** 2
say(f"(4) r = {rr.str(12)}, beta = {bb.str(12)}, c' = {cpa.str(12)}, c_Delta = c' theta^2 = {cD.str(12)}")
S1 = rr / (1 - rr) ** 2
S2 = rr * (1 + rr) / (1 - rr) ** 3
G0 = rr / (1 - rr)
T0 = (1 + cD) * rr * (arb(4) / 3 * S1 + arb(1) / 3 * S2)
T1 = G0 + (arb(1) + cD + arb(1) / 4) * S1 + (1 + cD) / 4 * S2
L1 = arb("1.24")
bL = 1 / (1 - 1 / L1 ** 2).sqrt()
mML = 2 / (arb.pi() * L1).sqrt() * (1 - 1 / L1 ** 2) ** (arb(1) / 8)
B2 = bL * ((1 + T0) ** 2 + (1 + T1) ** 2).sqrt()
say(f"    below: T0 = {T0.str(10)}, T1 = {T1.str(10)}, b_1.24 = {bL.str(10)}, (mM)^(1/4) = {mML.str(10)}")
say(f"    below: B2 = b_L sqrt((1+T0)^2+(1+T1)^2) = {B2.str(10)};  C_below = max(b_L^(1/2), B2 (mM)^(1/4)) = "
    f"{(B2 * mML).str(10)}  (b_L^(1/2) = {bL.sqrt().str(8)})")
# above regime
phi0 = (arb(1) / 3).acos()
v = 1 / arb("1.755")
Q = 1 - v ** 2
eps = 3 / (arb("1.755") * 3)
a11 = 1 / Q
a12 = eps / Q
a22 = eps ** 2 / Q + 4
lam = (a11 + a22) / 2 + (((a22 - a11) / 2) ** 2 + a12 ** 2).sqrt()
X2 = 8 / (3 * arb.pi()) * v ** 3 * lam
lmin = 1 - X2
dl = arb("0.36")
need = arb(4) / (3 * arb("1.755"))
sinb = (phi0 - dl).sin()
adl = 2 / arb.pi() * ((1 / (dl / 4).tan()).log() + dl + (2 * dl / (dl / 2).sin()).sqrt())
b3 = (arb(9) / 8).sqrt()
rem = b3 * (1 + adl)
Bab = 2 ** arb("0.5") * rem / lmin.sqrt()
m3M3 = 2 / (3 * arb.pi()).sqrt() * (1 - arb(1) / 9) ** (arb(1) / 8)
say(f"    above: v <= {v.str(8)}, Q >= {Q.str(8)}, eps <= {eps.str(8)}, lambda_max(M) <= {lam.str(8)}, "
    f"||X||^2 <= {X2.str(8)}, lambda_min(G) >= {lmin.str(8)}")
say(f"    above: sin(phi0 - 0.36) = {sinb.str(8)} vs needed (n+2)/Lam < {need.str(8)}; a(0.36) = {adl.str(8)}; "
    f"sup|r_l| <= {rem.str(8)}")
say(f"    above: block-2 bound sqrt(2) sup|r| / lambda_min^(1/2) = {Bab.str(8)}; (m3 M3)^(1/4) = {m3M3.str(8)}; "
    f"C_above = {(Bab * m3M3).str(8)}")
out.close()
