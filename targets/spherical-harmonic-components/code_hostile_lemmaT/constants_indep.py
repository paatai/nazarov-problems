"""Independent recomputation of every constant and every inequality of Lemma T (constructor_A_lemmaT.md, commit 4380792).

Written from the statements of Lemma T0 (hypotheses T0.1-T0.5, Lemma D (D1)-(D5)) and the data of Sections 4-5,
not from the constructor's script.  Every condition is evaluated as log(LHS/RHS) (must be < 0) for EVERY n in 28N with
1008 <= n <= NMAX, and at a few huge n.  The cap quantities carry 2^-n, which cancels; we work with logs throughout.
"""
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 40
MU = mp.mpf(1) / 28


def sigma_mp(u):
    v = 1 / (4 * mp.sin(u) ** 2) - 1
    return mp.sqrt(v) if v > 0 else mp.mpf(0)


def S_mp(th):
    return mp.quad(sigma_mp, [th, mp.pi / 6])


THETA1 = mp.findroot(lambda x: S_mp(x) - mp.log(2), (mp.mpf("0.05"), mp.mpf("0.2")), solver="illinois")
SIG1 = sigma_mp(THETA1)
ASMU = mp.asin(MU)


def ssqrt(v):
    return mp.sqrt(v) if v > 0 else mp.mpf(0)


def I_mp(eta):
    a = ASMU + eta
    return mp.quad(lambda x: ssqrt(1 - MU ** 2 / mp.sin(x) ** 2), [a, THETA1])


C0 = I_mp(0) / (14 * mp.pi)
th1, sig1, asmu = float(THETA1), float(SIG1), float(ASMU)
mu = 1.0 / 28
LN2 = np.log(2.0)


def band_logratios(n):
    """All band conditions as log(LHS/RHS); n may be a numpy array."""
    n = np.asarray(n, dtype=float)
    om = np.sqrt(n + 0.5)
    eps = n ** -6.0
    log_t = -n * LN2 - 10 * np.log(n)
    bstar = np.pi ** -0.5 * (np.pi / 2 * (n * n - 1)) ** (1 / 3)
    rb = bstar / (40 * np.sqrt(2) * n * n * om)
    beta2 = (1 - 1 / (2 * np.pi)) / np.pi * bstar * rb
    pi1 = eps + np.exp(log_t) * om                      # = eps (1 + 2^-n n^-4 om)
    pith = piph = n * pi1
    sig = n * bstar                                     # lower bound for sigma at every crossing
    M = 2 * np.sqrt(2) * n ** 3 * om
    out = {}
    # (T0.2)
    out["H0  r_b <= pi/(4(n+1))"] = np.log(rb / (np.pi / (4 * (n + 1))))
    # (S1): t*om <= eps*E(p)/8 with E(p) >= 2^-n (1-1/n)^n ; we check with the exact (1-1/n)^n
    out["S1  t om <= eps E(p)/8"] = (log_t + np.log(om)) - (np.log(eps) - n * LN2 + n * np.log1p(-1 / n) - np.log(8))
    out["S1b (1-1/n)^n >= 1/4"] = np.log(0.25) - n * np.log1p(-1 / n)
    # Lemma D at band crossings (chart ratio 2)
    out["D1  M r <= sig/20"] = np.log(M * rb / (sig / 20))
    rho = 5 * n * n * pi1                               # Frobenius bound of chart Hessian (entries n^2, 2n^2, 2n^2, 4n^2 times pi1)
    out["D2  rho <= sig/20"] = np.log(rho / (sig / 20))
    # gamma <= eps n E(p) gb, gb = Vb (1/sinmin + 4 n rb) + 12 n^-4 om ; sinmin = 0.5(1-1/n) - rb
    sinmin = 0.5 * (1 - 1 / n) - rb
    cotmax = np.sqrt(1 - sinmin ** 2) / sinmin
    Vb = np.exp(n * rb * cotmax)
    gb = Vb * (1 / sinmin + 4 * n * rb) + 12 * n ** -4.0 * om
    out["D3  gamma <= sig r/20"] = np.log(eps * n * gb / (sig * rb / 20))            # worst case E(p)=1
    out["D4  pi0 <= sig r^2/20"] = np.log(9 / 8 * eps / (sig * rb * rb / 20))      # worst case E(p)=1
    out["D5  8 gamma^2/sig <= pi0"] = np.log(8 * (eps * n * gb) ** 2 / sig / (7 / 8 * eps))   # worst case E(p)=1
    # Lemma T0 (T0.5) with A=1, nu=n/2, lambda=2
    A, nu, lam, beta = 1.0, n / 2, 2.0, bstar
    out["P1"] = np.log(2 * pith / (A * beta * n * rb / (2 * np.pi)))
    out["P2"] = np.log(pi1 / (0.495 * A * beta * rb * n * rb / np.pi))
    out["P3"] = np.log(4 * np.pi * (np.pi * pi1 / rb + lam * piph) / (A * beta * n * rb))
    out["M1"] = np.log(2 * piph / (A * nu * beta2 / 2))
    out["M2"] = np.log(pi1 / (A * beta2 * n * rb / np.pi))
    out["M3"] = np.log(4 * (n * om * pi1 / beta2 + pith) / (n * A * beta2))
    return out, dict(bstar=bstar, rb=rb, beta2=beta2, pi1=pi1, gb=gb, Vb=Vb)


def Delta(n, theta):
    n = np.asarray(n, dtype=float)
    return ((1 + 1 / (4 * n)) * np.log(np.sqrt(3)) + np.arccosh(1 / np.tan(theta) / np.sqrt(3)) / (2 * n)
            + n * np.sqrt(4 * n + 5) / (2 * np.sqrt(3) * np.sqrt(n * n - 1) * (2 * n - 1)))


def cap_logratios(n, eta):
    n = np.asarray(n, dtype=float)
    om = np.sqrt(n + 0.5)
    eps = n ** -6.0
    tha = asmu + eta
    q = 1 - mu ** 2 / np.sin(tha) ** 2
    q2 = 1 - mu ** 2 / np.sin(asmu + eta / 2) ** 2
    bst = np.pi ** -0.5 * n * np.sqrt(q)
    rc = bst / (40 * np.sqrt(2) * n * n * om)
    kap = 14 / (n * q2 ** 1.5)
    b2c = np.pi ** -1.5 * (1 - kap) * n * np.sqrt(q2) * rc
    Dn = Delta(n, asmu)
    # logs of quantities divided by 2^-n
    L_pi1 = np.log1p(eps) + 0.5 * np.log((2 * n + 1) / (4 * mu)) + Dn - sig1 * (np.sqrt(n) - n * rc)
    L_pith = L_pi1 + np.log((n + 5) / (2 * mu))
    L_piph = L_pi1 + np.log(n)
    L_t = -10 * np.log(n)
    L_sig = L_t + np.log(n * bst)                       # sigma'_* = t n beta'_*
    L_M = L_t + np.log(2 * np.sqrt(2) * n ** 3 * om)
    sc = np.sin(tha - rc)
    Vc = np.exp(rc * (n + 4) / sc)
    G1 = Vc * (n / sc + 784 * n * n * rc)
    out = {}
    out["C0  r_c <= eta/2"] = np.log(rc / (eta / 2))
    out["C1  kappa_h <= 1/2"] = np.log(kap / 0.5)
    out["C1' kappa_h < 1"] = np.log(kap)
    out["C2  theta_a < theta1 - n^-1/2"] = np.log(tha / (th1 - n ** -0.5))
    out["H0c r_c <= pi/(4(n+1))"] = np.log(rc / (np.pi / (4 * (n + 1))))
    out["top theta1-n^-1/2+r_c < 0.1"] = np.log((th1 - n ** -0.5 + rc) / 0.1)
    out["1/s_c <= 28"] = np.log(1 / sc / 28)
    out["D1c M r <= sig/20"] = (L_M + np.log(rc)) - (L_sig - np.log(20))
    out["D2c"] = (np.log(1568 * (n + 2) ** 2 * Vc) + L_pi1) - (L_sig - np.log(20))
    out["D3c"] = (np.log(G1) + L_pi1) - (L_sig + np.log(rc / 20))
    out["D4c"] = L_pi1 - (L_sig + np.log(rc * rc / 20))
    out["D5c"] = (np.log(8 * G1 ** 2) + L_pi1) - L_sig
    A_L, nu, lam, beta, beta2, r = L_t, n / 28, 28.0, bst, b2c, rc
    # (T0.5) with A = t
    out["P1c"] = (np.log(2) + L_pith) - (A_L + np.log(beta * n * r / (2 * np.pi)))
    out["P2c"] = L_pi1 - (A_L + np.log(0.495 * beta * r * n * r / np.pi))
    out["P3c"] = np.log(4 * np.pi) + np.logaddexp(np.log(np.pi / r) + L_pi1, np.log(lam) + L_piph) - (A_L + np.log(beta * n * r))
    out["M1c"] = (np.log(2) + L_piph) - (A_L + np.log(nu * beta2 / 2))
    out["M2c"] = L_pi1 - (A_L + np.log(beta2 * n * r / np.pi))
    out["M3c"] = np.log(4) + np.logaddexp(np.log(n * om / beta2) + L_pi1, L_pith) - (np.log(n * beta2) + A_L)
    return out, dict(q=q, q2=q2, rc=rc, kap=kap, b2c=b2c, Dn=Dn, bst=bst)


def rho_lower(n, eta):
    tha = asmu + eta
    q = 1 - mu ** 2 / np.sin(tha) ** 2
    I = float(I_mp(eta))
    return n / np.pi * (I - n ** -0.5) - 1 - np.log((1 + 1 / n) ** 2 / q) / (4 * np.pi)


if __name__ == "__main__":
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
    print(f"theta1 = {mp.nstr(THETA1, 15)}   sin theta1 = {mp.nstr(mp.sin(THETA1), 12)}   sigma1 = {mp.nstr(SIG1, 12)}")
    print(f"arcsin(1/28) = {mp.nstr(ASMU, 12)}   c0(1/28) = {mp.nstr(C0, 15)}   1/4 + c0 = {mp.nstr(0.25 + C0, 12)}")
    print(f"closed-form check  int_0^{{pi/6}} dt/sigma = {mp.nstr(mp.quad(lambda x: 2 * mp.sin(x) / ssqrt(4 * mp.cos(x) ** 2 - 3) if 4 * mp.cos(x) ** 2 > 3 else mp.mpf(0), [0, mp.pi / 6]), 15)}"
          f"  vs log sqrt3 = {mp.nstr(mp.log(mp.sqrt(3)), 15)}")
    th = mp.mpf("0.05")
    lhs = mp.quad(lambda x: 1 / (2 * mp.sin(x) * ssqrt(1 - 4 * mp.sin(x) ** 2)) if 4 * mp.sin(x) ** 2 < 1 else mp.mpf(0), [th, mp.pi / 6])
    print(f"closed-form check  int_0.05^{{pi/6}} dt/(4 sin^2 sigma) = {mp.nstr(lhs, 15)} vs (1/2)arccosh(cot/sqrt3) = "
          f"{mp.nstr(mp.acosh(mp.cot(th) / mp.sqrt(3)) / 2, 15)}")
    ns = np.arange(1008, NMAX + 1, 28, dtype=float)
    print(f"\nBAND: all n in 28N, 1008 <= n <= {NMAX} ({len(ns)} values).  max over n of log(LHS/RHS) (must be < 0), "
          f"and value at n = 1008:")
    out, aux = band_logratios(ns)
    for k, v in out.items():
        print(f"   {k:30s} max = {v.max():9.3f}  (ratio {np.exp(v.max()):.3e})   at 1008: ratio {np.exp(v[0]):.3e}"
              f"   argmax n = {int(ns[v.argmax()])}")
    b0 = band_logratios(np.array([1008.0]))[1]
    print("   n=1008: beta_* = %.4f  r_b = %.4e  beta_2 = %.4e  pi1 = %.4e  g_b = %.4f  V_b = %.8f"
          % tuple(float(b0[k][0]) for k in ("bstar", "rb", "beta2", "pi1", "gb", "Vb")))
    print("   r_b n^(11/6) at n = 1e3, 1e5, 1e7:", ["%.5f" % (band_logratios(np.array([x]))[1]["rb"][0] * x ** (11 / 6)) for x in (1e3, 1e5, 1e7)])
    for big in (1e8, 1e12):
        o, _ = band_logratios(np.array([big]))
        print(f"   n = {big:.0e}: max log ratio excluding the identity (D1) = {max(v[0] for k, v in o.items() if not k.startswith('D1')):.2f}")
    print("\nDelta_n(arcsin 1/28): n=1008 %.5f, 2268 %.5f, 6188 %.5f;  monotone decreasing on 4..1e6: %s" % (
        Delta(1008, asmu), Delta(2268, asmu), Delta(6188, asmu),
        bool(np.all(np.diff(Delta(np.arange(4, 1_000_001, dtype=float), asmu)) < 0))))
    third = lambda n: n * np.sqrt(4 * n + 5) / (2 * np.sqrt(3) * np.sqrt(n * n - 1) * (2 * n - 1))
    print("   third term monotone decreasing on 4..1e6:", bool(np.all(np.diff(third(np.arange(4, 1_000_001, dtype=float))) < 0)))
    for eta in (0.01, 0.005, 0.002, 0.001):
        out, aux = cap_logratios(ns, eta)
        ok = np.ones_like(ns, dtype=bool)
        for k, v in out.items():
            if k.startswith("C1'"):
                continue
            ok &= (v < 1e-9) if k.startswith("D1") else (v < 0)
        # N0 = first n from which ALL later n (up to NMAX) are ok
        bad = np.where(~ok)[0]
        N0 = int(ns[bad[-1] + 1]) if len(bad) else 1008
        first_ok = int(ns[np.argmax(ok)])
        i0 = int(np.where(ns == N0)[0][0])
        print(f"\nCAP eta = {eta}: c0(1/28,eta) = {float(I_mp(eta)) / (14 * np.pi):.7f}  q = {aux['q']:.4f}  q2 = {aux['q2']:.4f}  "
              f"first ok n = {first_ok}, N0 (ok for all n in [N0,{NMAX}]) = {N0}")
        print(f"   at N0: r_c = {aux['rc'][i0]:.3e}  kappa_h = {aux['kap'][i0]:.4f}  Delta = {aux['Dn'][i0]:.4f}")
        for k, v in out.items():
            tail = v[i0:]
            print(f"   {k:32s} ratio at N0 = {np.exp(v[i0]):.3e}   max over [N0,NMAX] = {np.exp(tail.max()):.3e}")
        for big in (1e8, 1e12):
            o, _ = cap_logratios(np.array([big]), eta)
            print(f"   n = {big:.0e}: max log ratio excluding the identity (D1c) = {max(v[0] for k, v in o.items() if not k.startswith('D1')):.2f}")
        for n in (N0, 2 * N0, 10 * N0):
            rl = rho_lower(n, eta)
            m, mp_ = n // 2, n // 28
            cnt = m * (m - 1) + 2 * mp_ * (int(np.ceil(rl)) - 1)
            print(f"   n = {n}: rho_n >= {rl:.2f} -> rho_n >= {int(np.ceil(rl))};  N(g) >= {cnt} = {cnt / n ** 2:.6f} n^2;"
                  f"  EJN m(m+1) = {m * (m + 1)};  excess over EJN = {cnt - m * (m + 1)}")
    # explicit instance of the file
    n, eta = 2268, 0.002
    rl = rho_lower(n, eta)
    print(f"\nExplicit instance n=2268, eta=0.002: rho_n >= {rl:.3f}; m(m-1)+2m'(ceil-1) = "
          f"{1134 * 1133 + 162 * (int(np.ceil(rl)) - 1)} vs m(m+1) = {1134 * 1135}")
    # first n in 28N at which the PROVED count exceeds m(m+1), per eta
    for eta in (0.01, 0.005, 0.002, 0.001):
        out, _ = cap_logratios(ns, eta)
        ok = np.ones_like(ns, dtype=bool)
        for k, v in out.items():
            if not k.startswith("C1'"):
                ok &= (v < 1e-9) if k.startswith("D1") else (v < 0)
        for n in ns.astype(int):
            if n > 200000:
                break
            if not ok[(n - 1008) // 28]:
                continue
            rl = rho_lower(n, eta)
            cnt = (n // 2) * (n // 2 - 1) + 2 * (n // 28) * (int(np.ceil(rl)) - 1)
            if cnt > (n // 2) * (n // 2 + 1):
                print(f"   eta = {eta}: first n in 28N (n <= 2e5, all conditions hold) with proved count > m(m+1): n = {n}")
                break
