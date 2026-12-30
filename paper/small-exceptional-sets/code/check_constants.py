# Curated by Paata Ivanisvili
# Sanity check of all inequalities between the constants used in paper/small-exceptional-sets (Sections 2-8).
# The paper does not depend on this program.
from mpmath import mp, mpf, log, sqrt, pi, e, exp, ceil
mp.dps = 60
bad = 0; total = 0
def chk(name, cond, info=""):
    global bad, total
    total += 1
    if not cond:
        bad += 1
        print("FAIL", name, info)
worst = {}
for A in [mpf(2), mpf(4), mpf(316), mpf(10)**6]:
    C0 = log(2*A); C1 = log(32*A); C2 = C1 + 2; C3 = C1 + C2 + 1
    c = 2*log(2*A) + 4; Cs = 2*sqrt(c)
    for beta in [mpf('0.999'), mpf('0.7'), mpf('0.5'), mpf('0.1'), mpf('0.01'), mpf('1e-4'), mpf('1e-8'), mpf('1e-20')]:
        r = beta**2/(8*Cs**2)
        sig = beta/(32*C2); kap = sig/8; H = mpf(2)**18/kap**2; Q = 128/kap
        Gam = max(4*C0, 2*log(2/kap)); N = 16*C2*Gam/beta
        D = 288*C1*(1+Gam)/beta
        L = C1 + 2 + log(32/kap); K = 8*C3**2*H*D*L**2/r
        Cp = 16 + C3; C5 = mpf(2)**15*Cp*H*D*Q**2; th = 1/(16*C5)
        R0 = min(beta/(8*K*Q), r*beta**2/(mpf(2)**14*C3**2)); rho = R0/5
        x = th**(N+1)*rho/2
        t = (A, beta)
        chk("1<C0<=C1", 1 < C0 <= C1, t)
        chk("r<=1/16", r <= mpf(1)/16, t)
        chk("ends: Cs sqrt(8r)<=beta", Cs*sqrt(8*r) <= beta*(1+mpf(10)**-40), t)
        chk("4r+2rho<=1/2", 4*r+2*rho <= 0.5, t)
        chk("x<=rho, x<=1/4", x <= rho and x <= 0.25, t)
        chk("kernel norm", (Q+2)/(Q-3) <= exp(kap/16) and (Q+2)/(Q-3) <= 2, t)
        chk("b: trivial range", sqrt(2*128/H) <= kap/32*(1+mpf(10)**-40), t)
        chk("b: other range", 2/H <= 1/(32*e) and sqrt(128/(8*e)) >= 2, t)
        chk("tail", 2*K*r/H >= L**2, t)
        # step lemma
        chk("near+far", exp(-kap/8) + kap/16 <= 1, t)
        chk("8D>=45", 8*D >= 45, t)
        chk("e^{-3X/4}<=1/2 at X=8D", exp(-6*D) <= 0.5 and exp(2*D) >= 4, t)
        chk("hR^{1/2}<=X/160", mpf(2)**(-mpf(15)/2) <= mpf(1)/160, t)
        chk("TR<=rX/320", mpf(2)**-15*H*C3**2*D/K <= r/320, t)
        chk("R<=r/40", mpf(2)**-15*H*C3**2*D/K <= r/40, t)
        chk("|t-s|<=(r/8)2^-j", H*C3**2*D/K <= r/8, t)
        chk("Q>=4", Q >= 4, t)
        # level choice
        chk("(i)", 2*sig*C2 <= beta/16*(1+mpf(10)**-40), t)
        chk("(ii)", C2*Gam/N <= beta/16*(1+mpf(10)**-40), t)
        chk("(iii)", (1+Gam)*(8*C1+8*C0+2)/D <= beta/16, t)
        # path
        chk("Gamma>=4C0", Gam >= 4*C0, t)
        chk("harmless step: 2exp(-Gamma/2)<=kappa<=1", 2*exp(-Gam/2) <= kap*(1+mpf(10)**-40) and kap <= 1, t)
        chk("harmless step: 1/8+C0/Gamma-1<=-1/2", mpf(1)/8 + C0/Gam - 1 <= -mpf(1)/2, t)
        chk("critical step: Gamma/8<=D/2", Gam/8 <= D/2, t)
        chk("kappa/sigma<=1/8", kap/sig <= mpf(1)/8, t)
        # coarsest scale
        h = C1*sqrt(2/r)
        chk("W R0", K*Q*R0 <= beta/8*(1+mpf(10)**-40), t)
        chk("h R0", h*sqrt(R0) <= beta/80, t)
        chk("T R0", C3*R0 <= r*beta/160, t)
        chk("R0", R0 <= r/40 and 8*R0 < r/2 and rho < R0/4, t)
        rate = log(1/x)*beta/log(e/beta)**2
        worst[(A,beta)] = rate
print("checks:", total, "failures:", bad)
for k in worst: print("A=%s beta=%s  beta*log(1/x(beta))/log(e/beta)^2 = %s" % (mp.nstr(k[0],3), mp.nstr(k[1],3), mp.nstr(worst[k],6)))
