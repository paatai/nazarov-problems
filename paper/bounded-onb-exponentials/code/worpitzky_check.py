"""Constructor D: sanity checks (floating point, mpmath) for the analytic lemma behind HD_m (section 6.4).

(1) The continued fraction Q(mu; Lam) = (Lam/(2(mu+1))) / (1 - a_1/(1 - a_2/(1 - ...))), a_j = Lam^2/(4(mu+j)(mu+j+1)),
    equals J_{mu+1}(Lam)/J_mu(Lam) at real mu >= n+1 (integer and non-integer), Lam <= theta (n+1).
(2) On the polydisc |mu - mu0| <= rho mu0, |Lam' - Lam0| <= rho mu0 (rho = (1-theta)/3), |a_j| <= 1/4 and
    |Q| <= |Lam'|/|mu+1| (Worpitzky); sampled on the boundary.
(3) tau(nu) = nu - Lam Q(nu+1; Lam) has tau' in [1, 1 + 2r^2/(1-r^2)] on real nu >= n (finite differences, fine grid).
(4) Lam^{i+1} d^i/dLam^i Q(nu+1; Lam) / (nu+1) stays bounded (i <= 4), as used for tau_i = O(nu)."""
import os
import mpmath as mp

mp.mp.dps = 30
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "worpitzky_check.txt"), "w")


def say(s):
    print(s, flush=True)
    out.write(s + "\n")


def Qcf(mu, Lam, depth=400):
    w = mp.mpc(0)
    for j in range(depth, 0, -1):
        a = Lam ** 2 / (4 * (mu + j) * (mu + j + 1))
        w = a / (1 - w)
    return (Lam / (2 * (mu + 1))) / (1 - w)


theta = mp.mpf("0.7254")
r = (1 - mp.sqrt(1 - theta ** 2)) / theta
rho = (1 - theta) / 3
# (1)
err = mp.mpf(0)
for n in (2, 5, 20, 100):
    for frac in (0.1, 0.5, 1.0):
        Lam = theta * (n + 1) * frac
        for mu in (n + 1, n + 1.37, n + 2.5, n + 7, 3 * n + 4.2):
            mu = mp.mpf(mu)
            err = max(err, abs(Qcf(mu, Lam) - mp.besselj(mu + 1, Lam) / mp.besselj(mu, Lam)))
say(f"(1) max |Q_cf - J_(mu+1)/J_mu| at real points: {mp.nstr(err, 3)}")
# (2)
worst_a, worst_q = mp.mpf(0), mp.mpf(0)
for n in (2, 5, 20, 100):
    for frac in (0.05, 0.5, 1.0):
        Lam0 = theta * (n + 1) * frac
        for mu0 in (n + 1, n + 3, 2 * n + 1):
            for t1 in range(12):
                for t2 in range(12):
                    mu = mu0 + rho * mu0 * mp.expjpi(2 * mp.mpf(t1) / 12)
                    Lam = Lam0 + rho * mu0 * mp.expjpi(2 * mp.mpf(t2) / 12)
                    worst_a = max(worst_a, max(abs(Lam ** 2 / (4 * (mu + j) * (mu + j + 1))) for j in (1, 2, 3)))
                    worst_q = max(worst_q, abs(Qcf(mu, Lam, 200)) / (abs(Lam) / abs(mu + 1)))
say(f"(2) on polydisc boundaries: max |a_j| = {mp.nstr(worst_a, 5)} (<= 1/4 required); "
    f"max |Q| / (|Lam|/|mu+1|) = {mp.nstr(worst_q, 5)} (<= 1 claimed)")
# (3)
lo, hi = mp.mpf(10), mp.mpf(0)
for n in (2, 5, 20, 100):
    for frac in (0.05, 0.5, 1.0):
        Lam = theta * (n + 1) * frac
        h = mp.mpf("1e-8")
        for t in range(0, 60):
            nu = n + mp.mpf(t) / 4
            tp = 1 - Lam * (Qcf(nu + 1 + h, Lam) - Qcf(nu + 1 - h, Lam)) / (2 * h)
            lo, hi = min(lo, mp.re(tp)), max(hi, mp.re(tp))
say(f"(3) tau' on real grid in [{mp.nstr(lo, 6)}, {mp.nstr(hi, 6)}]; claimed [1, {mp.nstr(1 + 2 * r ** 2 / (1 - r ** 2), 6)}]")
# (4)
worst = [mp.mpf(0)] * 5
for n in (2, 5, 20, 100):
    for frac in (0.05, 0.5, 1.0):
        Lam = theta * (n + 1) * frac
        for nu in (n, n + 3, 2 * n):
            for i in range(5):
                d = mp.diff(lambda L: Qcf(nu + 1, L, 200), Lam, i)
                worst[i] = max(worst[i], abs(Lam ** (i + 1) * d) / (nu + 1))
say("(4) max over grid of |Lam^(i+1) d^i Q/dLam^i| / (nu+1), i=0..4: " + ", ".join(mp.nstr(w, 4) for w in worst))
out.close()
