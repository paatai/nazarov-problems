"""Hostile audit D: numerical stress tests of Lemma R1 (a),(b), the spacing claim, Lemma E, Lemma A (Worpitzky
continuation) and Lemma T, at extreme parameters (n = 2, Lam = theta (n+1) exactly, Lam -> 0, large n).
Ratios q_j by backward recurrence (minimal solution), cross-checked against mp.besselj.  Evidence only."""
import os
import mpmath as mp

mp.mp.dps = 50
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bessel_checks.txt"), "w")


def say(s=""):
    print(s, flush=True)
    out.write(s + "\n")
    out.flush()


th = mp.mpf("0.7254")
r = (1 - mp.sqrt(1 - th ** 2)) / th
be = 2 - th * r
cp = 2 / (be ** 2 - th ** 2)
kap = th ** 2 / be ** 2
cD = cp * th ** 2
cpp = (2 + cD) * (4 + 2 * cD) / (be ** 3 * (1 - kap))
am = cD + r * cpp * th ** 3 + cp ** 2 * th ** 4 - 1
rho = (1 - th) / 3


def qs(Lam, j0, j1, extra=400):
    """q_j = J_{j+1}(Lam)/J_j(Lam) for j0 <= j <= j1 by backward recurrence q_j = Lam/(2(j+1) - Lam q_{j+1})."""
    J = j1 + extra
    q = Lam / (2 * (J + 1))
    res = {}
    for j in range(J, j0 - 1, -1):
        q = Lam / (2 * (j + 1) - Lam * q)
        if j <= j1:
            res[j] = q
    return res


# cross-check of the recurrence against besselj
err = mp.mpf(0)
for (n, Lam) in ((2, th * 3), (10, th * 11 * mp.mpf("0.3")), (50, th * 51)):
    q = qs(Lam, n + 1, n + 30)
    for j in range(n + 1, n + 30):
        err = max(err, abs(q[j] - mp.besselj(j + 1, Lam) / mp.besselj(j, Lam)))
say(f"backward recurrence vs besselj: max error {mp.nstr(err, 3)}")

worst = {"dpos": mp.inf, "dratio": 0, "epos": mp.inf, "eratio": 0, "Dlo": mp.inf, "Dhi": 0, "Elo": mp.inf, "Ehi": -mp.inf}
arg = {}
for n in (2, 3, 4, 5, 6, 8, 12, 16, 32, 64, 128, 256, 1024, 4096):
    for frac in ("1e-6", "0.01", "0.1", "0.3", "0.5", "0.7", "0.9", "0.97", "0.99", "0.999", "1"):
        Lam = th * (n + 1) * mp.mpf(frac)
        q = qs(Lam, n + 1, n + 90)
        d = {j: q[j] - q[j + 1] for j in range(n + 1, n + 89)}
        e = {j: d[j] - d[j + 1] for j in range(n + 1, n + 88)}
        for j in range(n + 1, n + 87):
            for key, val in (("dpos", d[j] / (Lam / ((j + 1) * (j + 2)))), ("epos", e[j] / (Lam / ((j + 1) * (j + 2) * (j + 3))))):
                if val < worst[key]:
                    worst[key], arg[key] = val, (n, frac, j)
            for key, val in (("dratio", d[j] / (cp * Lam / ((j + 1) * (j + 2)))),
                             ("eratio", e[j] / (cpp * Lam / ((j + 1) * (j + 2) * (j + 3))))):
                if val > worst[key]:
                    worst[key], arg[key] = val, (n, frac, j)
        # sigma_k, k >= n: sigma_k = k/Lam - q_{k+1}; Delta_k = sigma_{k+1} - sigma_k
        sig = {k: k / Lam - q[k + 1] for k in range(n, n + 85)}
        epsk = {k: k / Lam ** 2 + q[k + 1] / Lam + q[k + 1] * (q[k + 1] - q[k + 2]) for k in range(n, n + 85)}
        for k in range(n, n + 84):
            D = Lam * (sig[k + 1] - sig[k])
            E = Lam ** 2 * (epsk[k + 1] - epsk[k])
            for key, val in (("Dlo", D), ("Elo", E)):
                if val < worst[key]:
                    worst[key], arg[key] = val, (n, frac, k)
            for key, val in (("Dhi", D), ("Ehi", E)):
                if val > worst[key]:
                    worst[key], arg[key] = val, (n, frac, k)
say("Lemma R1/E stress test over n in {2..4096}, Lam/(theta(n+1)) in [1e-6, 1], 86 indices each:")
say(f"  min d_j (j+1)(j+2)/Lam = {mp.nstr(worst['dpos'], 6)} at {arg['dpos']} (must be > 0)")
say(f"  max d_j / (c' Lam/((j+1)(j+2))) = {mp.nstr(worst['dratio'], 6)} at {arg['dratio']} (must be <= 1)")
say(f"  min e_j (j+1)(j+2)(j+3)/Lam = {mp.nstr(worst['epos'], 6)} at {arg['epos']} (must be > 0)")
say(f"  max e_j / (c'' Lam/((j+1)(j+2)(j+3))) = {mp.nstr(worst['eratio'], 6)} at {arg['eratio']} (must be <= 1)")
say(f"  Lam*Delta_k in [{mp.nstr(worst['Dlo'], 8)}, {mp.nstr(worst['Dhi'], 8)}] at {arg['Dlo']}, {arg['Dhi']}; claimed [1, {mp.nstr(1 + cD, 6)}]")
say(f"  Lam^2 (eps_(k+1)-eps_k) in [{mp.nstr(worst['Elo'], 6)}, {mp.nstr(worst['Ehi'], 8)}] at {arg['Elo']}, {arg['Ehi']}; "
    f"claimed [-{mp.nstr(am, 6)}, 1]")

# eps_k = - d sigma_k / d Lam (Lemma S(d)) at a few points, by numerical differentiation of besselj
mx = mp.mpf(0)
for (k, Lam) in ((2, mp.mpf("1.9")), (7, mp.mpf("4.4")), (30, mp.mpf("20.1")), (5, mp.mpf("0.01"))):
    f = lambda L: k / L - mp.besselj(k + 2, L) / mp.besselj(k + 1, L)
    qk1 = mp.besselj(k + 2, Lam) / mp.besselj(k + 1, Lam)
    qk2 = mp.besselj(k + 3, Lam) / mp.besselj(k + 2, Lam)
    ek = k / Lam ** 2 + qk1 / Lam + qk1 * (qk1 - qk2)
    mx = max(mx, abs(ek + mp.diff(f, Lam)) / abs(ek))
say(f"Lemma S(d): max relative |eps_k + d sigma_k/dLam| = {mp.nstr(mx, 3)}")


# Lemma A: Worpitzky continuation
def Qcf(mu, Lp, depth=80):
    w = mp.mpc(0)
    for j in range(depth, 0, -1):
        a = Lp ** 2 / (4 * (mu + j) * (mu + j + 1))
        w = a / (1 - w)
    return (Lp / (2 * (mu + 1))) / (1 - w), w


mp.mp.dps = 20
wa, wq, ww = mp.mpf(0), mp.mpf(0), mp.mpf(0)
for n in (2, 3, 8, 40, 300):
    for frac in ("0.001", "0.5", "1"):
        Lam = th * (n + 1) * mp.mpf(frac)
        for mu0 in (n + 1, 2 * n + 5):
            R = rho * mu0
            for t1 in range(8):
                for t2 in range(8):
                    for s1, s2 in ((1, 1), (1, 0.5), (0.5, 1), (0.3, 0.7)):
                        mu = mu0 + s1 * R * mp.expjpi(mp.mpf(2 * t1) / 16)
                        Lp = Lam + s2 * R * mp.expjpi(mp.mpf(2 * t2) / 16)
                        a1 = abs(Lp ** 2 / (4 * (mu + 1) * (mu + 2)))
                        Qv, w = Qcf(mu, Lp, 80)
                        wa = max(wa, a1)
                        ww = max(ww, abs(w))
                        if abs(Lp) > 0:
                            wq = max(wq, abs(Qv) / (abs(Lp) / abs(mu + 1)))
say(f"Lemma A on D(mu0) (boundary and interior samples): max|a_1| = {mp.nstr(wa, 5)} (<= 1/4), max|w| = {mp.nstr(ww, 5)} "
    f"(<= 1/2), max |Q|/(|Lam'|/|mu+1|) = {mp.nstr(wq, 5)} (<= 1)")
say(f"  (theta+rho)/(1-rho) = {mp.nstr((th + rho) / (1 - rho), 6)} (sup of |Lam'|/|mu+1| on D, must be < 1)")

# Lemma T: tau'(nu) in [1, 1 + c_Delta], |tau''| <= 2 theta rho^-2 (nu+1)^-1, real nu >= n
lo, hi, w2 = mp.mpf(10), mp.mpf(0), mp.mpf(0)
for n in (2, 3, 10, 50, 400):
    for frac in ("0.001", "0.5", "0.9", "1"):
        Lam = th * (n + 1) * mp.mpf(frac)
        for t in range(0, 17):
            nu = n + mp.mpf(t) / 4
            f = lambda x: x - Lam * Qcf(x + 1, Lam, 80)[0].real
            d1 = mp.diff(f, nu)
            d2 = mp.diff(f, nu, 2)
            lo, hi = min(lo, d1), max(hi, d1)
            w2 = max(w2, abs(d2) / (2 * th * rho ** -2 / (nu + 1)))
say(f"Lemma T: tau' in [{mp.nstr(lo, 8)}, {mp.nstr(hi, 8)}] (claimed [1, {mp.nstr(1 + cD, 6)}]); "
    f"max |tau''| / (2 theta rho^-2 (nu+1)^-1) = {mp.nstr(w2, 4)} (<= 1)")
out.close()
