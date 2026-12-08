# Sanity checks (evidence only) of elementary constants used in constructor_A.md
import mpmath as mp
mp.mp.dps = 30
# 1. eps_l = theta(l^2/2)^2 - 1 <= 4.05 exp(-l^2/2) for l >= 3
def eps(l):
    a = mp.mpf(l)**2/2
    th = mp.nsum(lambda j: mp.e**(-a*j*j), [-mp.inf, mp.inf])
    return th**2 - 1
for l in [3, 3.5, 4, 5, 6, 8]:
    print("l=%g eps=%.6e ratio_to_exp=%.5f" % (l, eps(l), eps(l)/mp.e**(-mp.mpf(l)**2/2)))
# 2. int (1/4)Li2(exp(-|y|^2)) dm(y) = pi*zeta(3)/4
I = mp.pi*mp.quad(lambda s: mp.polylog(2, mp.e**(-s)), [0, mp.inf])/4
print("int k =", I, " pi zeta3/4 =", mp.pi*mp.zeta(3)/4)
# 3. one-site bounds for rho_eps(X)=log(1+eps^2/X), X~Exp(1)
for e in [0.5, 0.2, 0.1, 0.01, 1e-3]:
    e = mp.mpf(e)
    f1 = mp.quad(lambda x: mp.log(1+e**2/x)*mp.e**(-x), [0, e**2, 1, mp.inf])
    f2 = mp.quad(lambda x: mp.log(1+e**2/x)**2*mp.e**(-x), [0, e**2, 1, mp.inf])
    b1 = e**2*(2*mp.log(1/e)+2)
    print("eps=%s  E rho=%.4e (bound %.4e)  E rho^2=%.4e (bound 5eps^2=%.4e)" % (mp.nstr(e,3), f1, b1, f2, 5*e**2))
# 4. log E (1+a/X)^{1/2} <= a( (1/2)log(1/a) + 2.07 ), a <= 1/4
for a in [0.25, 0.1, 0.01, 1e-4, 1e-6]:
    a = mp.mpf(a)
    v = mp.log(mp.quad(lambda x: mp.sqrt(1+a/x)*mp.e**(-x), [0, a, 1, mp.inf]))
    print("a=%s  logE=%.5e  bound=%.5e" % (mp.nstr(a,3), v, a*(mp.log(1/a)/2+2.07)))
# 5. phi(x)=log Gamma(1+x)+gamma x <= zeta(2) x^2 on |x|<=1/2
mx = max((mp.loggamma(1+x)+mp.euler*x)/(mp.zeta(2)*x*x) for x in [mp.mpf(k)/200 for k in range(-100,101) if k!=0])
print("max phi/(zeta2 x^2) on |x|<=1/2:", mx)
# 6. Lemma 5 Schur bound: int exp(-(|y|-eta)_+^2/2) dm(y) <= 9 for eta <= 0.3
eta = mp.mpf('0.3')
S = mp.pi*eta**2 + 2*mp.pi*mp.quad(lambda s: (s+eta)*mp.e**(-s*s/2), [0, mp.inf])
print("Schur integral at eta=0.3:", S, " closed form:", mp.pi*eta**2+2*mp.pi*(1+eta*mp.sqrt(mp.pi/2)))
# 7. Lemma 7 constant: 8(4/e)^3/6 <= 4.3, and sup_x x^3 exp(-3x/4) = (4/e)^3
print("8(4/e)^3/6 =", 8*(4/mp.e)**3/6, "  sup x^3 e^{-3x/4} =", max(mp.mpf(x)/100*0+((mp.mpf(x)/100)**3*mp.e**(-0.75*mp.mpf(x)/100)) for x in range(1,2000)), "(4/e)^3 =", (4/mp.e)**3)
