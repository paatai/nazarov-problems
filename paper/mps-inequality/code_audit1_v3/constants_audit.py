"""Paper audit 1 (version 3): independent interval-arithmetic check of the constants of Section 7.

Formulas (main.tex, Section 7 and Proposition 6.7):
  A = 2^{pi kappa/2}, kM = 2 + sqrt 2, E = 1/(1 - e^{-eta}),
  beta = A kM eta + eps/sqrt 2, L = log(1 + eps^-2),
  S = 2 + 3 log 2 + pi^2/12 + (1 + eps^2)(1 + L) + L^2/2,
  rho0 = 4 A beta + kappa S,
  Lup = (1/pi)(eps^-2 + 2 log(1/eps) + 2.47),  Ldown' = 0.8420 + 2 kM beta,
  1/c_G = E/(1 - rho0),  C_H = (E + 2 Lup + 2 Ldown')/(1 - rho0).
Remark 7.7 (constructor's cruder bounds):
  rho0c = 4 sqrt2 betac + kappa (7 + 2 log 2 + 12 l + 4 l^2), betac = sqrt2 kM eta + eps/sqrt2, l = log(1/eps),
  Ldownc = 0.8420 + 2 kM betac.
"""
from mpmath import iv, mp, mpf, findroot, quad, polylog, log, pi, sqrt, inf

iv.dps = 40
mp.dps = 40


def I(x):
    return iv.mpf([str(x), str(x)]) if not isinstance(x, iv.mpf) else x


KM = 2 + iv.sqrt(2)


def blind(kappa, eta, eps):
    k, h, e = I(kappa), I(eta), I(eps)
    A = iv.exp(iv.pi * k * iv.log(2) / 2)
    E = 1 / (1 - iv.exp(-h))
    beta = A * KM * h + e / iv.sqrt(2)
    L = iv.log(1 + 1 / e**2)
    S = 2 + 3 * iv.log(2) + iv.pi**2 / 12 + (1 + e**2) * (1 + L) + L**2 / 2
    rho0 = 4 * A * beta + k * S
    Lup = (1 / e**2 + 2 * iv.log(1 / e) + I('2.47')) / iv.pi
    Ld = I('0.8420') + 2 * KM * beta
    return dict(A=A, E=E, beta=beta, S=S, rho0=rho0, cG_inv=E / (1 - rho0),
                Lup=Lup, Ldown=Ld, CH=(E + 2 * Lup + 2 * Ld) / (1 - rho0), kS=k * S)


def constructor(kappa, eta, eps):
    k, h, e = I(kappa), I(eta), I(eps)
    E = 1 / (1 - iv.exp(-h))
    betac = iv.sqrt(2) * KM * h + e / iv.sqrt(2)
    l = iv.log(1 / e)
    rho0 = 4 * iv.sqrt(2) * betac + k * (7 + 2 * iv.log(2) + 12 * l + 4 * l**2)
    Lup = (1 / e**2 + 2 * iv.log(1 / e) + I('2.47')) / iv.pi
    Ld = I('0.8420') + 2 * KM * betac
    return dict(rho0=rho0, E=E, cG_inv=E / (1 - rho0), Lup=Lup, Ldown=Ld,
                CH=(E + 2 * Lup + 2 * Ld) / (1 - rho0))


def show(tag, d, keys):
    print(tag)
    for kk in keys:
        v = d[kk]
        print(f"   {kk:7s} in [{mp.nstr(v.a, 12)}, {mp.nstr(v.b, 12)}]")


print("== Theorem G (paper, blind constants)")
g1 = blind('0.001', '0.0332', '0.0076')
show(" kappa=1e-3, eta=0.0332, eps=0.0076", g1, ['A', 'E', 'beta', 'S', 'kS', 'rho0', 'cG_inv'])
print("   check 1/c_G <= 66.46:", g1['cG_inv'].b <= mpf('66.46'))
g5 = blind('0.005', '0.0262', '0.0285')
show(" kappa=5e-3, eta=0.0262, eps=0.0285", g5, ['E', 'rho0', 'cG_inv'])
print("   check 1/c_G <= 105.81:", g5['cG_inv'].b <= mpf('105.81'))

print("== Theorem H (paper, blind constants)")
h1 = blind('0.001', '0.0163', '0.1194')
show(" kappa=1e-3, eta=0.0163, eps=0.1194", h1, ['E', 'rho0', 'Lup', 'Ldown', 'CH'])
print("   check C_H <= 272.68:", h1['CH'].b <= mpf('272.68'))
h5 = blind('0.005', '0.0146', '0.1166')
show(" kappa=5e-3, eta=0.0146, eps=0.1166", h5, ['rho0', 'Ldown', 'CH'])
print("   check C_H <= 335.09:", h5['CH'].b <= mpf('335.09'))

print("== Remark 7.11 bounds quoted: rho0, E, kS(eps), Lup at (1e-3, 0.0163, 0.1194)")
print("   rho0 =", mp.nstr(h1['rho0'].a, 8), " E =", mp.nstr(h1['E'].a, 8), " kappa*S =", mp.nstr(h1['kS'].a, 8),
      " Lup =", mp.nstr(h1['Lup'].a, 8))

print("== Remark 7.7 (constructor's cruder bounds)")
c1 = constructor('0.001', '0.0148', '0.0119')
show(" G: kappa=1e-3, eta=0.0148, eps=0.0119", c1, ['rho0', 'E', 'cG_inv'])
print("   1/c_G <= 166.82:", c1['cG_inv'].b <= mpf('166.82'), "  1/c_G <= 166.8:", c1['cG_inv'].b <= mpf('166.8'))
c2 = constructor('0.001', '0.0079', '0.0845')
show(" H: kappa=1e-3, eta=0.0079, eps=0.0845", c2, ['rho0', 'E', 'Lup', 'Ldown', 'CH'])
print("   C_H <= 583.66:", c2['CH'].b <= mpf('583.66'), "  C_H <= 583.65:", c2['CH'].b <= mpf('583.65'))


# ---- thresholds (floating point, 40 digits; then interval confirmation at bracketing kappa values)
def F_blind(kappa, eps):
    kappa, eps = mpf(kappa), mpf(eps)
    A = mp.exp(mp.pi * kappa * mp.log(2) / 2)
    L = mp.log(1 + 1 / eps**2)
    S = 2 + 3 * mp.log(2) + mp.pi**2 / 12 + (1 + eps**2) * (1 + L) + L**2 / 2
    return 2 * mp.sqrt(2) * A * eps + kappa * S


def minF(F, kappa, lo, hi):
    # golden-section on log(eps)
    a, b = mp.log(mpf(lo)), mp.log(mpf(hi))
    g = (mp.sqrt(5) - 1) / 2
    c, d = b - g * (b - a), a + g * (b - a)
    for _ in range(200):
        if F(kappa, mp.exp(c)) < F(kappa, mp.exp(d)):
            b = d
        else:
            a = c
        c, d = b - g * (b - a), a + g * (b - a)
    e = mp.exp((a + b) / 2)
    return F(kappa, e), e


def threshold(F, hi_eps):
    lo, hi = mpf('0.001'), mpf('0.2')
    for _ in range(120):
        mid = (lo + hi) / 2
        if minF(F, mid, mpf('1e-12'), hi_eps)[0] < 1:
            lo = mid
        else:
            hi = mid
    return lo


k0 = threshold(F_blind, mpf('0.5'))
print("== kappa_0 (blind/paper): inf_eps (2 sqrt2 A eps + kappa S(eps)) = 1 at kappa_0 =", mp.nstr(k0, 15))
print("   minimizing eps at kappa_0:", mp.nstr(minF(F_blind, k0, mpf('1e-12'), mpf('0.5'))[1], 10))


def F_constr(kappa, eps):
    kappa, eps = mpf(kappa), mpf(eps)
    l = mp.log(1 / eps)
    return 4 * eps + kappa * (7 + 2 * mp.log(2) + 12 * l + 4 * l**2)


kc = threshold(F_constr, mp.exp(mpf(-0.5)))
print("== kappa_max (constructor, eps <= e^{-1/2}):", mp.nstr(kc, 15), "  (< 0.0106 ?)", kc < mpf('0.0106'))


# interval confirmation: at kappa = 0.0336 some eps works (rho0 < 1 for small eta)
def F_iv_blind(kappa, eps, eta):
    return blind(kappa, eta, eps)['rho0']


ok = F_iv_blind('0.0336', '0.118', '1e-7')
print("   interval: rho0(kappa=0.0336, eta=1e-7, eps=0.118) in [", mp.nstr(ok.a, 10), ",", mp.nstr(ok.b, 10), "] < 1:",
      ok.b < 1)
kc_eps = minF(F_constr, kc, mpf('1e-12'), mp.exp(mpf(-0.5)))[1]
print("   constructor: minimizing eps at kappa_max:", mp.nstr(kc_eps, 10))
for kk in ['0.0105', '0.010598', '0.010599', '0.0106']:
    print(f"   constructor: inf_eps (4 eps + kappa(7+2log2+12l+4l^2)) at kappa={kk}:",
          mp.nstr(minF(F_constr, mpf(kk), mpf('1e-12'), mp.exp(mpf(-0.5)))[0], 12))

# limits kappa -> 0
fG0 = lambda h: (1 / (1 - mp.exp(-h))) / (1 - 4 * (2 + mp.sqrt(2)) * h)
a_, b_ = mpf('0.001'), mpf('0.07')
gr = (mp.sqrt(5) - 1) / 2
for _ in range(200):
    c_, d_ = b_ - gr * (b_ - a_), a_ + gr * (b_ - a_)
    if fG0(c_) < fG0(d_):
        b_ = d_
    else:
        a_ = c_
hstar = (a_ + b_) / 2
print("== kappa -> 0 limit of 1/c_G: inf_eta E/(1-4 kM eta) =", mp.nstr(fG0(hstar), 10), "at eta =", mp.nstr(hstar, 8))


def CH0(h, e):
    kM = 2 + mp.sqrt(2)
    E = 1 / (1 - mp.exp(-h))
    beta = kM * h + e / mp.sqrt(2)
    Lup = (1 / e**2 + 2 * mp.log(1 / e) + mpf('2.47')) / mp.pi
    Ld = mpf('0.8420') + 2 * kM * beta
    return (E + 2 * Lup + 2 * Ld) / (1 - 4 * beta)


from scipy.optimize import minimize
r = minimize(lambda v: float(CH0(mpf(v[0]), mpf(v[1]))), [0.0167, 0.1201], method='Nelder-Mead',
             options=dict(xatol=1e-10, fatol=1e-12))
print("== kappa = 0: inf C_H =", mp.nstr(CH0(mpf(r.x[0]), mpf(r.x[1])), 10), "at", r.x,
      "; at Theorem D parameters:", mp.nstr(CH0(mpf('0.0167'), mpf('0.1201')), 10))

# kappa = 1e-2 values (floating optimum)
for kap in ['0.01']:
    rG = minimize(lambda v: float(blind(kap, v[0], v[1])['cG_inv'].a) if 0 < v[0] <= 1 and 0 < v[1] <= .5 else 1e9,
                  [0.02, 0.02], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-10))
    rH = minimize(lambda v: float(blind(kap, v[0], v[1])['CH'].a) if 0 < v[0] <= 1 and 0 < v[1] <= .5 else 1e9,
                  [0.012, 0.1], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-10))
    print(f"== kappa = {kap}: inf 1/c_G ~ {rG.fun:.4f} at {rG.x};  inf C_H ~ {rH.fun:.4f} at {rH.x}")

# are the stated parameters optimal to the digits shown?  (floating optimum vs stated)
for kap, (h0, e0), key in [('0.001', (0.0332, 0.0076), 'cG_inv'), ('0.005', (0.0262, 0.0285), 'cG_inv'),
                           ('0.001', (0.0163, 0.1194), 'CH'), ('0.005', (0.0146, 0.1166), 'CH')]:
    rr = minimize(lambda v: float(blind(kap, v[0], v[1])[key].a) if 0 < v[0] <= 1 and 0 < v[1] <= .5 else 1e9,
                  [h0, e0], method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12))
    print(f"   {key} kappa={kap}: stated ({h0},{e0}) -> {float(blind(kap, h0, e0)[key].a):.6f};"
          f" optimum {rr.fun:.6f} at ({rr.x[0]:.5f},{rr.x[1]:.5f})")

# Lemma 7.4 integrals
print("== Lemma 7.4: int_0^{1/2} log(1/u)/(1-u) du =", mp.nstr(quad(lambda u: -mp.log(u) / (1 - u), [0, 0.5]), 15),
      "; pi^2/12 + log^2(2)/2 =", mp.nstr(mp.pi**2 / 12 + mp.log(2)**2 / 2, 15),
      "; log^2 2 + Li2(1/2) =", mp.nstr(mp.log(2)**2 + polylog(2, 0.5), 15))
print("   int_1^inf log(1+w)/w^2 dw =", mp.nstr(quad(lambda w: mp.log(1 + w) / w**2, [1, inf]), 15),
      "; 2 log 2 =", mp.nstr(2 * mp.log(2), 15))
print("   (2/5) log 5 =", mp.nstr(mpf(2) / 5 * mp.log(5), 10))
print("   (1 + pi^2/6)/pi =", mp.nstr((1 + mp.pi**2 / 6) / mp.pi, 10))
