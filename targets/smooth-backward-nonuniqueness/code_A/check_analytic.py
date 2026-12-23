# Curated by Paata Ivanisvili
"""Check of the real-analytic construction of constructor_A2.md, Part I (Proposition N), a few blocks.

e = sum_k chi_k beta_k vhat_k,  f = (Ae)' + (I-cS)e,  R = f (x) psi  (rank one), all explicit and
holomorphic near [0,t_*).  The script evaluates, on real points and on complex points t+is with
|s| <= eps*T_j,
   log ||f||/beta_j(t),   log beta_j(t) ||psi||,   |M-1|,   log ||R||   (divided by Gamma_j),
and checks the identity (Ae)'+(I-cS)e=f by finite differences.
Usage: python3 check_analytic.py [d] [K] [eps] [nblocks]
"""
import sys
import mpmath as mp

mp.mp.dps = 60
d0 = int(sys.argv[1]) if len(sys.argv) > 1 else 25
K = mp.mpf(sys.argv[2]) if len(sys.argv) > 2 else mp.mpf(3000)
eps = mp.mpf(sys.argv[3]) if len(sys.argv) > 3 else mp.mpf(1) / 8000
nb = int(sys.argv[4]) if len(sys.argv) > 4 else 6

c = mp.mpf(1) / 8
q = 1 + c / 8
ks = list(range(nb + 3))                       # blocks 0..nb+2, mu_k=q^k (overall scale irrelevant)
Gam = {k: 64 * d0 / c * (1 + mp.mpf(k) / 200) for k in ks}   # slowly growing Gamma_k = mu_k T_k
mu = {k: q ** k for k in ks}
T = {k: Gam[k] / mu[k] for k in ks}
for k in ks[:-1]:
    assert 1 / q <= T[k + 1] / T[k] <= 1
d = {k: int(mp.ceil(c * Gam[k] / 64)) for k in ks}
tau = {0: mp.mpf(0)}
sig = {-1: -mp.mpf(3) / 8 * T[0]}
th = {}
for k in ks[:-1]:
    tau[k + 1] = tau[k] + mp.mpf(3) / 8 * (T[k] + T[k + 1])
for k in ks:
    sig[k] = tau[k] + mp.mpf(3) / 8 * T[k]
    th[k] = (T[k + 1] if k + 1 in T else T[k]) / 8


def E(w):
    """normalized error function step"""
    return mp.erfc(-w) / 2


def Lam(z):       # Lambda(z), derivative = sum mu_k exp(-((z-tau_k)/T_k)^2)
    return mp.fsum(mu[k] * T[k] * mp.sqrt(mp.pi) / 2 * (mp.erf((z - tau[k]) / T[k])) for k in ks)


def dLam(z):
    return mp.fsum(mu[k] * mp.exp(-((z - tau[k]) / T[k]) ** 2) for k in ks)


cent = {(k, b): sig[k] + b * th[k] / 2 for k in ks for b in (-1, 0, 1)}
LamC = {kb: Lam(x) for kb, x in cent.items()}


def step(k, b, z, Lz):
    w = mp.sqrt(K / Gam[k]) * (mu[k] * (z - cent[(k, b)]) + Lz - LamC[(k, b)])
    return E(w), w


def logell(k, z):   # -(log ell)' = mu(1+ (c/2) tanh(3(z-tau)/T)), ell(tau)=1
    y = 3 * (z - tau[k]) / T[k]
    # log cosh y, continuous branch in the region used: = y*sgn + log((1+exp(-2 y sgn))/2)
    sg = 1 if mp.re(y) >= 0 else -1
    lc = y * sg + mp.log((1 + mp.exp(-2 * y * sg)) / 2)
    return -mu[k] * (z - tau[k]) - mu[k] * c / 2 * T[k] / 3 * lc


loga = {0: mp.mpf(0)}
for k in ks[:-1]:
    loga[k + 1] = loga[k] + logell(k, sig[k]) - logell(k + 1, sig[k])


def ghat(k, z):
    """(c mu)^{-i} g^{(i)}/g, i=0..d_k, where g'/g = -(c mu/2) tanh(3 (z-tau)/T)"""
    n = d[k]
    lam = 3 / (c * Gam[k])                       # variable u=c mu (z-tau), tanh(lam*u)
    y = 3 * (z - tau[k]) / T[k]
    t = [mp.tanh(y)]                             # Taylor coefficients of tanh(y+lam*x) in x
    for i in range(n):
        conv = mp.fsum(t[a] * t[i - a] for a in range(i + 1))
        t.append(lam * ((1 if i == 0 else 0) - conv) / (i + 1))
    G = [mp.mpf(1)]                              # Taylor coefficients of g(u+x)/g(u): G' = -(1/2) tanh * G
    for i in range(n):
        G.append(-mp.fsum(t[a] * G[i - a] for a in range(i + 1)) / 2 / (i + 1))
    return [G[i] * mp.factorial(i) for i in range(n + 1)]


def pieces(z, ref):
    Lz = Lam(z)
    dLz = dLam(z)
    S = {}
    for k in ks:
        for b in (-1, 0, 1):
            S[(k, b)] = step(k, b, z, Lz)
    f, e, psi = {}, {}, {}
    M = mp.mpf(0)
    for k in ks:
        on, won = S[(k - 1, -1)] if k > 0 else (mp.mpf(1), None)
        offv, woff = S[(k, 1)]
        dn = mp.sqrt(K / Gam[k - 1]) * (mu[k - 1] + dLz) * mp.exp(-won ** 2) / mp.sqrt(mp.pi) if k > 0 else mp.mpf(0)
        df = -mp.sqrt(K / Gam[k]) * (mu[k] + dLz) * mp.exp(-woff ** 2) / mp.sqrt(mp.pi)
        coff = E(-woff)                         # 1 - step
        chi, dchi = on * coff, dn * coff + on * df
        b = mp.exp(loga[k] + logell(k, z) - ref)
        gh = ghat(k, z)
        for j in range(1, d[k] + 1):
            e[(k, j)] = chi * b * gh[d[k] - j]
            f[(k, j)] = dchi / mu[k] * b * gh[d[k] - j]
        f[(k, 1)] += c * chi * b * gh[d[k]]
        if k > 0:
            p = S[(k - 1, 0)][0] - S[(k, 0)][0]
            # stable evaluation to the right of both centres
            if mp.re(S[(k, 0)][1]) > 0:
                p = E(-S[(k, 0)][1]) - E(-S[(k - 1, 0)][1])
        else:
            p = E(-S[(0, 0)][1])
        psi[k] = p / b
        M += p * chi
    return e, f, psi, M


def nrm(dct):
    return mp.sqrt(mp.fsum(abs(x) ** 2 for x in dct.values()))


print("c=%s q=%s d=%s K=%s eps=%s; Gamma_j ~ %s" % (mp.nstr(c, 4), mp.nstr(q, 6), d0, mp.nstr(K, 6), mp.nstr(eps, 4), mp.nstr(Gam[2], 6)))
worst = -mp.inf
for j in range(1, nb):
    for name, t in [("left end", sig[j - 1] * mp.mpf(1) + T[j] / 10 ** 6), ("s_{j-1}+th/4", sig[j - 1] + th[j - 1] / 4), ("s_{j-1}+th/2", sig[j - 1] + th[j - 1] / 2), ("tau_j", tau[j]),
                    ("s_j-th", sig[j] - th[j]), ("s_j-th/2", sig[j] - th[j] / 2), ("s_j-th/4", sig[j] - th[j] / 4), ("right end", sig[j] - T[j] / 10 ** 6)]:
        for s in (0, eps * T[j] / 2, eps * T[j]):
            z = mp.mpc(t, s) if s != 0 else mp.mpf(t)
            ref = loga[j] + logell(j, mp.mpf(t))
            e, f, psi, M = pieces(z, ref)
            lf, lp = mp.log(nrm(f)), mp.log(nrm(psi))
            lR = lf + lp - mp.log(abs(M))
            worst = max(worst, lR / Gam[j])
            if j in (2,):
                print(" j=%d %-13s s/T=%-9s log|f|/b=%-10s log b|psi|=%-9s |M-1|=%-9s log|R|=%-10s /Gamma=%s"
                      % (j, name, mp.nstr(s / T[j], 3), mp.nstr(lf, 6), mp.nstr(lp, 5), mp.nstr(abs(M - 1), 3), mp.nstr(lR, 6), mp.nstr(lR / Gam[j], 4)))
print("max over all blocks of log||R(z)||/Gamma_j = %s (must be negative)" % mp.nstr(worst, 6))

# identity (Ae)'+(I-cS)e = f by central differences
t0 = sig[2] - th[2] * mp.mpf("0.45")
ref = loga[2] + logell(2, t0)
hs = mp.mpf(10) ** (-6)
W = {1: mp.mpf(3) / 4, 2: -mp.mpf(3) / 20, 3: mp.mpf(1) / 60}
ee = pieces(t0, ref)
der = {}
for m_, w_ in W.items():
    ep, em = pieces(t0 + m_ * hs, ref)[0], pieces(t0 - m_ * hs, ref)[0]
    for key in ep:
        der[key] = der.get(key, 0) + w_ * (ep[key] - em[key]) / hs
res = {}
for (k, j) in ee[0]:
    res[(k, j)] = der[(k, j)] / mu[k] + ee[0][(k, j)] - (c * ee[0][(k, j - 1)] if j > 1 else 0) - ee[1][(k, j)]
print("finite-difference residual of (Ae)'+(I-cS)e=f: %s; |f|=%s, |e|=%s, <e,psi>/M=%s" % (
    mp.nstr(nrm(res), 3), mp.nstr(nrm(ee[1]), 3), mp.nstr(nrm(ee[0]), 3),
    mp.nstr(mp.fsum(ee[0][(k, d[k])] * ee[2][k] for k in ks) / ee[3], 20)))
