"""Independent numerical sanity checks (mpmath) of the lemmas of Section 7 (v3).
Not part of any proof; checks that the stated identities/bounds are not violated.
Run: python3 lemma_sanity.py > lemma_sanity.txt
"""
import mpmath as mp
import random

mp.mp.dps = 40
random.seed(1)

th = mp.mpf("0.7254")
r = (1 - mp.sqrt(1 - th**2)) / th
beta = 2 - th * r
cp = 2 / (beta**2 - th**2)
cD = cp * th**2
cpp = (2 + cp * th**2) * (4 + 2 * cp * th**2) / beta**3 / (1 - r**2)
am = cp * th**2 + r * cpp * th**3 + cp**2 * th**4 - 1


def J(nu, x):
    return mp.besselj(nu, x)


def q(nu, L):
    return J(nu + 1, L) / J(nu, L)


# 1. Structure lemma (a): X_{kl} = c_{k-l} - c_{k+l+2} = [U_l(-i d/dLam) gamma_k](Lam)
print("== 1. structure lemma (a),(c),(d) ==")
def gamma(k, L):
    return 2 * (k + 1) / L * (1j) ** k * J(k + 1, L)

def c(s, L):
    return (1j) ** s * J(s, L)

worst = 0
for (k, l, L) in [(5, 0, mp.mpf("3.7")), (7, 2, mp.mpf("4.1")), (12, 3, mp.mpf("9.3")), (4, 4, mp.mpf("2.2"))]:
    lhs = c(k - l, L) - c(k + l + 2, L)
    # U_l(-i d) via Chebyshev recursion on differential operators: U_0=1, U_1=2t, U_{j+1}=2t U_j - U_{j-1}, t -> -i d/dL
    # represent operator as polynomial in d: coefficients list
    U = [[mp.mpf(1)], [mp.mpf(0), -2j]]
    for jj in range(1, l):
        a = [mp.mpf(0)] + [-2j * co for co in U[jj]]
        b = U[jj - 1] + [mp.mpf(0)] * (len(a) - len(U[jj - 1]))
        U.append([a[i] - b[i] for i in range(len(a))])
    op = U[l]
    rhs = sum(op[p] * mp.diff(lambda x: gamma(k, x), L, p) for p in range(len(op)))
    worst = max(worst, abs(lhs - rhs))
print("  max |X_kl - U_l(-i d)gamma_k| over samples:", mp.nstr(worst, 5))
# (c) sigma_k and (d) omega_k
L = mp.mpf("5.3"); k = 8
sig = k / L - q(k + 1, L)
dg = mp.diff(lambda x: gamma(k, x), L)
print("  |d gamma_k - sigma_k gamma_k| :", mp.nstr(abs(dg - sig * gamma(k, L)), 5))
dsig = mp.diff(lambda x: k / x - q(k + 1, x), L)
d1 = q(k + 1, L) - q(k + 2, L)
om = k / L**2 + q(k + 1, L) / L + q(k + 1, L) * d1
print("  |d sigma_k + omega_k|        :", mp.nstr(abs(dsig + om), 5))

# 2. Lemma spacing and Lemma omega bounds
print("== 2. node spacing (a),(b) and Lemma omega, ratios to bounds (must be <= 1) ==")
mx = {"da": 0, "db": 0, "Dlo": 10, "Dhi": 0, "om_lo": 0, "om_hi": 0}
for n in [2, 3, 5, 10, 40, 200, 1000]:
    for frac in [mp.mpf("1e-4"), mp.mpf("0.1"), mp.mpf("0.5"), mp.mpf("0.9"), mp.mpf(1)]:
        L = frac * th * (n + 1)
        qs = {nu: q(nu, L) for nu in range(n + 1, n + 12)}
        for j in range(n + 1, n + 8):
            d = qs[j] - qs[j + 1]
            d2 = (qs[j] - qs[j + 1]) - (qs[j + 1] - qs[j + 2])
            mx["da"] = max(mx["da"], d / (cp * L / ((j + 1) * (j + 2))))
            mx["db"] = max(mx["db"], d2 / (cpp * L / ((j + 1) * (j + 2) * (j + 3))))
            assert d > 0 and d2 > 0
        for kk in range(n, n + 6):
            Dk = 1 / L + (qs[kk + 1] - qs[kk + 2])
            mx["Dlo"] = min(mx["Dlo"], L * Dk)
            mx["Dhi"] = max(mx["Dhi"], L * Dk)
            omk = kk / L**2 + qs[kk + 1] / L + qs[kk + 1] * (qs[kk + 1] - qs[kk + 2])
            omk1 = (kk + 1) / L**2 + qs[kk + 2] / L + qs[kk + 2] * (qs[kk + 2] - qs[kk + 3])
            v = L**2 * (omk1 - omk)
            mx["om_lo"] = min(mx["om_lo"], v)
            mx["om_hi"] = max(mx["om_hi"], v)
print("  max d_j / bound(a)              :", mp.nstr(mx["da"], 8))
print("  max d2_j / bound(b)             :", mp.nstr(mx["db"], 8))
print("  Lambda*Delta_k in [", mp.nstr(mx["Dlo"], 8), ",", mp.nstr(mx["Dhi"], 8), "]  vs [1, 1+c_Delta] = [1,", mp.nstr(1 + cD, 8), "]")
print("  Lambda^2(omega_{k+1}-omega_k) in [", mp.nstr(mx["om_lo"], 8), ",", mp.nstr(mx["om_hi"], 8), "]  vs [-a_-, 1] = [", mp.nstr(-am, 8), ", 1]")

# 3. Lemma contfrac: complex polydisc checks
print("== 3. Lemma contfrac on polydiscs D(mu0), rho=(1-theta)/3 and rho=(1-theta)/2 ==")
def Qcf(mu, Lp, J_=400):
    t = mp.mpf(0)
    for jj in range(J_, 0, -1):
        a = Lp**2 / (4 * (mu + jj) * (mu + jj + 1))
        t = a / (1 - t)
    return Lp / (2 * (mu + 1)) / (1 - t)

for rho_name, rho in [("(1-th)/3", (1 - th) / 3), ("(1-th)/2", (1 - th) / 2)]:
    worst_a = 0; worst_ratio = 0; worst_Q = 0; worst_err = 0
    for trial in range(60):
        n = random.choice([2, 3, 5, 10, 30])
        mu0 = n + 1 + random.random() * 5
        L = th * (n + 1) * random.random()
        ph1 = 2 * mp.pi * random.random(); ph2 = 2 * mp.pi * random.random()
        rr1 = random.choice([1, random.random()]); rr2 = random.choice([1, random.random()])
        mu = mu0 + rho * mu0 * rr1 * mp.expjpi(2 * ph1 / (2 * mp.pi))
        Lp = L + rho * mu0 * rr2 * mp.expjpi(2 * ph2 / (2 * mp.pi))
        a_max = max(abs(Lp**2 / (4 * (mu + jj) * (mu + jj + 1))) for jj in range(1, 50))
        Qv = Qcf(mu, Lp)
        worst_a = max(worst_a, a_max)
        if abs(Lp) > 0:
            worst_ratio = max(worst_ratio, abs(Qv) / (abs(Lp) / abs(mu + 1)))
        worst_Q = max(worst_Q, abs(Qv))
        Jm = mp.besselj(mu, Lp)
        if abs(Jm) > mp.mpf("1e-30"):
            worst_err = max(worst_err, abs(Qv - mp.besselj(mu + 1, Lp) / Jm))
    print(f"  rho={rho_name}: max|a_j| = {mp.nstr(worst_a,6)} (<=1/4 needed), max |Q|/(|L'|/|mu+1|) = {mp.nstr(worst_ratio,6)}, max|Q| = {mp.nstr(worst_Q,6)}, max|CF - J_(mu+1)/J_mu| = {mp.nstr(worst_err,3)}")
# show that rho slightly above (1-theta)/2 can violate |a_1|<=1/4 (n large, mu0=n+1, Lambda=theta(n+1))
for rho in [(1 - th) / 2, (1 - th) / 2 * mp.mpf("1.2")]:
    n = 10**6; mu0 = mp.mpf(n + 1); L = th * (n + 1)
    mu = mu0 - rho * mu0; Lp = L + rho * mu0
    print(f"  worst corner, rho={mp.nstr(rho,5)}: |a_1| = {mp.nstr(abs(Lp**2/(4*(mu+1)*(mu+2))),8)}")

# 4. Lemma node: tau'(nu) in (1, 1+c_Delta]
print("== 4. Lemma node: tau'(nu) ==")
mn, mxv = 10, 0
for n in [2, 5, 20, 100]:
    for frac in [mp.mpf("0.01"), mp.mpf("0.5"), mp.mpf(1)]:
        L = frac * th * (n + 1)
        for nu in [n, n + mp.mpf("0.37"), n + 3]:
            tp = mp.diff(lambda x: x - L * mp.besselj(x + 2, L) / mp.besselj(x + 1, L), nu)
            mn = min(mn, tp); mxv = max(mxv, tp)
print("  tau' in [", mp.nstr(mn, 8), ",", mp.nstr(mxv, 8), "] vs (1,", mp.nstr(1 + cD, 8), "]")

# 5. Theorem E: actual dual-vector tails (m=2, below), and lambda_min(G) (m=2, above)
print("== 5. Theorem E: actual quantities ==")
def gam_abs_ratio(n, L, kmax):
    return [gamma(k, L) for k in range(n, kmax)]

T0max = 0; T1max = 0
for n in [2, 3, 5, 10, 50, 200]:
    for frac in [mp.mpf("0.05"), mp.mpf("0.5"), mp.mpf("0.9"), mp.mpf(1)]:
        L = frac * th * (n + 1)
        K = n + 80
        g = {k: gamma(k, L) for k in range(n, K)}
        s = {k: k / L - q(k + 1, L) for k in range(n, K)}
        Dn = s[n + 1] - s[n]
        T0 = sum(abs(g[k] * (s[k] - s[n + 1]) / (g[n] * Dn)) for k in range(n + 2, K))
        T1 = sum(abs(g[k] * (s[k] - s[n]) / (g[n + 1] * Dn)) for k in range(n + 2, K))
        T0max = max(T0max, T0); T1max = max(T1max, T1)
print(f"  max actual T0 = {mp.nstr(T0max,6)} (bound 1.788172), max actual T1 = {mp.nstr(T1max,6)} (bound 4.204937)")

def lam_min_G_m2(n, L):
    X = mp.matrix(n, 2)
    for k in range(n):
        for l in range(2):
            X[k, l] = c(k - l, L) - c(k + l + 2, L)
    G = mp.eye(2) - X.H * X
    return min(mp.re(e) for e in mp.eighe(G)[0])

worstG = 1
for n in [2, 3, 5, 10, 40, 120]:
    for Dfac in [mp.mpf("1.1701"), mp.mpf("1.5"), mp.mpf(3), mp.mpf(10)]:
        D = Dfac * (n + 1)
        L = mp.mpf("1.5") * D
        worstG = min(worstG, lam_min_G_m2(n, L))
print(f"  min actual lambda_min(G), m=2, D>1.17(n+1): {mp.nstr(worstG,6)} (proved >= 0.261671)")

# 6. Prop HD3: actual T_i for m=3
print("== 6. Prop HD3: actual dual-vector tails for m=3 ==")
Tm = [0, 0, 0]
for n in [2, 3, 5, 10, 50, 200]:
    for frac in [mp.mpf("0.05"), mp.mpf("0.5"), mp.mpf(1)]:
        L = frac * th * (n + 1)
        K = n + 90
        g = {k: gamma(k, L) for k in range(n, K)}
        qq = {k: q(k, L) for k in range(n + 1, K + 3)}
        s = {k: k / L - qq[k + 1] for k in range(n, K)}
        om = {k: k / L**2 + qq[k + 1] / L + qq[k + 1] * (qq[k + 1] - qq[k + 2]) for k in range(n, K)}
        M = mp.matrix(3, 3)
        for j in range(3):
            k = n + j
            M[j, 0] = g[k]; M[j, 1] = g[k] * s[k]; M[j, 2] = g[k] * (s[k] ** 2 - om[k])
        Minv = M**-1
        for i in range(3):
            b = [Minv[0, i], Minv[1, i], Minv[2, i]]
            T = sum(abs(g[k] * (b[0] + b[1] * s[k] + b[2] * (s[k] ** 2 - om[k]))) for k in range(n + 3, K))
            Tm[i] = max(Tm[i], T)
print("  max actual T_i =", [mp.nstr(t, 6) for t in Tm], " (bounds 21.976, 91.913, 96.472; blind's 2.62, 13.39, 18.57)")
