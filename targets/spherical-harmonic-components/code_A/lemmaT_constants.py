"""Explicit constants and inequality checks for Lemma T (constructor_A_lemmaT.md).

All conditions are written as  LHS/RHS <= 1  (or < 1); we print the ratios. Quantities containing 2^-n are handled in
log form (t = 2^-n n^-10 and the cap perturbation both carry 2^-n, which cancels).
Band: chart z = (theta - theta_i, (phi - phi_j)/2);  caps: z = (theta - theta'_i, mu'(phi - phi'_j)), mu' = 1/28.
"""
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

MU = 1.0 / 28

def S(th):
    return quad(lambda u: np.sqrt(max(1 / (4 * np.sin(u) ** 2) - 1, 0.0)), th, np.pi / 6, limit=200)[0]

THETA1 = brentq(lambda t: S(t) - np.log(2), 1e-6, np.pi / 6 - 1e-9, xtol=1e-15)
SIG1 = np.sqrt(1 / (4 * np.sin(THETA1) ** 2) - 1)          # sigma(theta1) = |S'(theta1)|

def band(n):
    eps = n ** -6.0
    lt = -n * np.log(2) - 10 * np.log(n)                     # log t
    beta = np.pi ** -0.5 * ((np.pi / 2) * (n * n - 1)) ** (1 / 3)   # lower bound for |p'(theta_i)|
    sig = n * beta
    M = 2 * np.sqrt(2) * n ** 3 * np.sqrt(n + 0.5)
    r = sig / (20 * M)
    pi1 = eps + np.exp(lt) * np.sqrt(n + 0.5)
    pith = n * pi1
    # Lemma D at band crossings
    Vb = np.exp(n * r / np.tan(np.arcsin(0.49) - r))
    gb = Vb * (1 / 0.49 + 4 * n * r) + 12 * n ** -4.0 * np.sqrt(n + 0.5)   # gamma <= eps n E(p) g_b
    rho = 8 * n * n * pi1
    out = {}
    out["D2 rho/(sig/20)"] = rho / (sig / 20)
    out["D3 gamma/(sig r/20)"] = eps * n * gb / (sig * r / 20)
    out["D4 pi0/(sig r^2/20)"] = (9 / 8) * eps / (sig * r * r / 20)
    out["D5 8gamma^2/(sig pi0)"] = 8 * eps * n * n * gb ** 2 / sig / (7 / 8)
    out["pi0 window t-term"] = np.exp(lt) * np.sqrt(n + 0.5) / (eps * 2.0 ** -min(n, 1000) / 32) if n < 1000 else 32 * np.sqrt(n + .5) * n ** -4.0
    # tube conditions (A = 1, nu/n = 1/2)
    beta2 = np.pi ** -1.5 * (1 - 1 / (2 * np.pi)) * ((np.pi / 2) * (n * n - 1)) ** (1 / 3) * r
    pmax = n * np.sqrt(n + 0.5)
    out["P1 2pith/(beta n r/2pi)"] = 2 * pith / (beta * n * r / (2 * np.pi))
    out["P2 pi1/(0.495 beta r n r/pi)"] = pi1 / (0.495 * beta * r * n * r / np.pi)
    out["P3 slope"] = 4 * np.pi * (np.pi * pi1 / r + 2 * pith) / (beta * n * r)
    out["M1 2piphi/(nu beta2/2)"] = 2 * pith / ((n / 2) * beta2 / 2)
    out["M2 pi1/(beta2 n r/pi)"] = pi1 / (beta2 * n * r / np.pi)
    out["M3 slope"] = 4 * (pmax * pi1 / beta2 + pith) / (n * beta2)
    out["H0 r/(pi/(4(n+1)))"] = r / (np.pi / (4 * (n + 1)))
    out["H1 r n^2 sqrt(n+.5)/beta"] = r * n * n * np.sqrt(n + 0.5) / beta
    return r, beta, beta2, out

def cap(n, eta):
    eps = n ** -6.0
    la = np.arcsin(MU) + eta
    q = 1 - MU ** 2 / np.sin(la) ** 2
    q2 = 1 - MU ** 2 / np.sin(np.arcsin(MU) + eta / 2) ** 2
    beta = np.pi ** -0.5 * n * np.sqrt(q)                     # lower bound |p_h'(theta')| at zeros in I_n
    r = beta / (40 * np.sqrt(2) * n * n * np.sqrt(n + 0.5))
    kappa = 14 / (n * q2 ** 1.5)
    # log of (quantity / 2^-n)
    Delta = (np.log(np.sqrt(3)) * (1 + 1 / (4 * n)) + np.arccosh(np.sqrt(1 - MU ** 2) / MU / np.sqrt(3)) / (2 * n)
             + n * np.sqrt(4 * n + 5) / (2 * np.sqrt(3) * np.sqrt(n * n - 1) * (2 * n - 1)))
    lpi1 = (np.log1p(eps) + 0.5 * np.log((2 * n + 1) / (4 * MU)) + Delta - SIG1 * (np.sqrt(n) - n * r))
    lsig = -10 * np.log(n) + np.log(n * beta)                 # sigma'_* / (2^-n)
    lt = -10 * np.log(n)                                      # t / 2^-n
    sc = np.sin(la - r)
    Vc = np.exp(r * (n + 4) / sc)
    G1 = Vc * (n / sc + 784 * n * n * r)
    beta2 = np.pi ** -1.5 * (1 - kappa) * n * np.sqrt(q2) * r
    pmax = n * np.sqrt(n + 0.5)
    lpith = lpi1 + np.log((n + 5) / (2 * MU))
    lpiphi = lpi1 + np.log(n)
    E = np.exp
    out = {}
    out["kappa_h (<=1/2)"] = kappa / 0.5
    out["D2c"] = 1568 * (n + 2) ** 2 * Vc * E(lpi1 - lsig) * 20
    out["D3c"] = G1 * E(lpi1 - lsig) * 20 / r
    out["D4c"] = E(lpi1 - lsig) * 20 / r ** 2
    out["D5c"] = 8 * G1 ** 2 * E(lpi1 - lsig)
    out["P1c"] = 2 * E(lpith - lt) / (beta * n * r / (2 * np.pi))
    out["P2c"] = E(lpi1 - lt) / (0.495 * beta * r * n * r / np.pi)
    out["P3c"] = 4 * np.pi * (np.pi * E(lpi1 - lt) / r + 28 * E(lpiphi - lt)) / (beta * n * r)
    out["M1c"] = 2 * E(lpiphi - lt) / (n * MU * beta2 / 2)
    out["M2c"] = E(lpi1 - lt) / (beta2 * n * r / np.pi)
    out["M3c"] = 4 * (pmax * E(lpi1 - lt) / beta2 + E(lpith - lt)) / (n * beta2)
    out["H0c"] = r / (np.pi / (4 * (n + 1)))
    out["H1c"] = r * n * n * np.sqrt(n + 0.5) / beta
    out["C0 r_c/(eta/2)"] = r / (eta / 2)
    out["region: theta_top<0.1, I_n nonempty"] = max((THETA1 - n ** -0.5 + r) / 0.1, la / (THETA1 - n ** -0.5))
    return r, q, q2, kappa, Delta, out

def c0(eta):
    a = np.arcsin(MU) + eta
    return 2 * MU / np.pi * quad(lambda t: np.sqrt(max(1 - MU ** 2 / np.sin(t) ** 2, 0)), a, THETA1, limit=200)[0]

def count_lower(n, eta):
    a = np.arcsin(MU) + eta
    q = 1 - MU ** 2 / np.sin(a) ** 2
    I = quad(lambda t: np.sqrt(max(1 - MU ** 2 / np.sin(t) ** 2, 0)), a, THETA1, limit=200)[0]
    rho = n / np.pi * (I - n ** -0.5) - 1 - np.log((1 + 1 / n) ** 2 / q) / (4 * np.pi)
    m, mp = n // 2, n // 28
    return m * (m - 1) + 2 * mp * (np.floor(rho) - 1), rho

if __name__ == "__main__":
    print(f"theta1 = {THETA1:.10f}, sin theta1 = {np.sin(THETA1):.10f}, sigma1 = |S'(theta1)| = {SIG1:.6f}")
    print(f"arcsin(1/28) = {np.arcsin(MU):.8f}, c0(1/28) = {c0(0.0):.7f}")
    al = np.arcsin(0.6)
    for n in (40, 41, 1008):
        K = (n + 0.5) ** 2 - (n * n - 1) / 1.44
        print(f"Lemma P*.1 (Sturm on [arcsin 0.6, pi/4]): n={n}: sqrt(K)(pi/4-arcsin 0.6) = {np.sqrt(K) * (np.pi / 4 - al):.4f}  (> pi = 3.1416 needed)")
    for n in [1008, 2016, 10080]:
        r, beta, beta2, out = band(n)
        worst = max(out.values())
        print(f"\nBAND n={n}: r_b={r:.4e} beta_*={beta:.4f} beta2={beta2:.4e}  worst ratio={worst:.3e}")
        for k, v in out.items():
            print(f"   {k:32s} {v:.3e}")
    for eta in [0.01, 0.005, 0.002, 0.001]:
        N0 = None
        for n in range(28, 200000, 28):
            if n < 1008:
                continue
            ok_b = max(band(n)[3].values()) <= 1
            ok_c = max(cap(n, eta)[5].values()) <= 1
            if ok_b and ok_c:
                N0 = n
                break
        r, q, q2, kappa, Delta, out = cap(N0, eta)
        print(f"\nCAP eta={eta}: c0(1/28,eta)={c0(eta):.7f}  q={q:.4f} q2={q2:.4f}  N0={N0}  (r_c={r:.3e}, kappa={kappa:.3e}, Delta={Delta:.4f})")
        for k, v in out.items():
            print(f"   {k:40s} {v:.3e}")
        for n in [N0, 2 * N0, 10 * N0]:
            cnt, rho = count_lower(n, eta)
            print(f"   n={n}: rho_n >= {rho:.2f};  N(g) >= {int(cnt)}  ->  N/n^2 >= {cnt / n**2:.6f}  (1/4 + c0(eta) = {0.25 + c0(eta):.6f})")
    # monotonicity of the cap ratios beyond N0 (sanity: ratios at N0..50 N0 decrease)
    ns = [1008 * k for k in (1, 2, 4, 8, 16, 32, 64)]
    skip = ("region", "H0", "H1", "kappa")
    for eta in [0.01, 0.005, 0.002]:
        print(f"\nmonotonicity check (eta={eta}): max over analytic cap inequalities (D2c..M3c) at n =", ns)
        print("  ", ["%.2e" % max(v for k, v in cap(n, eta)[5].items() if not k.startswith(skip)) for n in ns])
        print("   region ratio (theta_top/0.1, theta_a/(theta1-n^-1/2)):",
              ["%.3f" % cap(n, eta)[5]["region: theta_top<0.1, I_n nonempty"] for n in ns])
    print("\nband: max over analytic band inequalities at n =", ns)
    print("  ", ["%.2e" % max(v for k, v in band(n)[3].items() if not k.startswith(skip)) for n in ns])
