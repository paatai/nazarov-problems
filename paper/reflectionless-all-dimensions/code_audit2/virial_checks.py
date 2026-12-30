# Curated by Paata Ivanisvili
# Paper audit 2 of paper/reflectionless-all-dimensions: Section 3 (polynomial identities of Lemma 3.3, bounds r_n, q_n, Lemma 3.4, Remark 3.5, Section 10 (3)).
import sympy as sp, math, random
from mpmath import mp, mpf, gamma, mpc, re, cosh, log
mp.dps = 30
print('Curated by Paata Ivanisvili')
u, k, j, h = sp.symbols('u kappa j h')
P = (u+1)*(u+2)*((u+k-j)**2-j*(2*k-3))-(u+1-j)*(u+2-j)*(u+k)**2
claim = j*((2*k*(k-j-3)+3*j+5)*u+k**2*(3-j)-8*k+2*j+6)
print('Lemma 3.3, P after the replacement:', sp.expand(P-claim) == 0)
c = h-1+j
print('j(2kappa-3)-c^2 = j-(h-1-j)^2:', sp.expand(j*(4*h-3)-c**2-(j-(h-1-j)**2)) == 0)
v = sp.expand((claim/j).subs(u, j)); print('value at u=j:', sp.expand(v-(k**2*(j+3)-2*k*(j**2+3*j+4)+3*j**2+7*j+6)) == 0, sp.factor(v.subs(k, 2*j)), sp.factor((2*k*(k-j-3)+3*j+5).subs(k, 2*j)))
# (3.7): r_n >= gamma/lambda for h=2, positivity for h<2; direct numerical Fourier check of k_n for one case
def rn(lam, hh, n, tau):
    a = (lam-hh+n)/2; y = tau/2; return re((lam-hh-1j*tau)*gamma(a+hh+1j*y)*gamma(a-1j*y)/abs(gamma(a+hh/2+1j*y))**2)/lam
for s, kap in ((6, 4), (9, 4), (30, 4), (4, 2), (5, 3.9), (3.5, 2.4), (20, .5)):
    lam, hh = mpf(s-1)/2, mpf(kap)/2
    m = min(rn(lam, hh, n, mpf(t)/4) for n in range(0, 40) for t in list(range(0, 60))+[200, 1000, 4000]); print('s=%s kappa=%s min r_n=%s' % (s, kap, mp.nstr(m, 6)), ' 1-4/(s-1)=%.4f' % (1-4/(s-1)) if kap == 4 else '')
def qn(kp, hh, jj, n, y):
    cc = hh-1+jj; M = (kp+n)/2; bm, bp = (jj+cc)/2, (cc-jj)/2
    return mpf(2)**(-jj)*gamma(n+1)/gamma(n-jj+1)*abs(gamma(mpc(M-bm, y))*gamma(mpc(M+bp, y)))/abs(gamma(mpc(M, y)))**2
w = 0
for s in (7, 7.5, 9, 14.9, 15, 20, 22.99, 23, 40, 101):
    kp = mpf(s+1)/2; hh = kp/2; jj = 2*int(float(hh)//2)
    w = max(w, max(qn(kp, hh, jj, n, mpf(y)/3) for n in range(jj, jj+60) for y in (0, 1, 3, 10, 40)))
print('Lemma 3.3: max q_n =', mp.nstr(w, 12))
w = 0; low = 9
for s in (7, 8, 10, 18, 34, 50, 66, 100):
    for jj in range(2, int((s+1)//4)+1, 2):
        kap = 2+2*math.sqrt(jj*(s-2))-2*jj
        if kap >= 4:
            hh = mpf(kap)/2; w = max(w, max(qn(mpf(s+1)/2, hh, jj, n, mpf(y)/3) for n in range(jj, jj+40) for y in (0, 1, 5, 20)))
    best = max(2+2*math.sqrt(jj*(s-2))-2*jj for jj in range(2, int((s+1)//4)+1, 2)); low = min(low, best-(s+1)/2)
print('Remark 3.5: max q_n at the end of the range =', mp.nstr(w, 12), ' min over s of (best kappa - (s+1)/2) =', round(low, 6))
# Lemma 3.4: the smallest quotient of (left - (1-eps)/j*(1-t^j cosh(cw))) and (cosh w - t)
def F34(hh, jj, eps):
    cc = hh-1+jj; best = 1e9
    for iw in range(0, 400):
        ww = 0.0005*1.03**iw if iw else 0.0
        if cc*ww > 600: break
        for it in range(-40, 401):
            t = it/400 if it >= 0 else it/40
            for tt in {t, 1-10**(-6*abs(t)) if t > 0 else t, min(1, math.exp(-ww)*(1+t))}:
                if ww == 0 and tt == 1: continue
                q = (math.cosh((hh-1)*ww)-tt*math.cosh(hh*ww)-(1-eps)/jj*(1-tt**jj*math.cosh(cc*ww)))/(math.cosh(ww)-tt); best = min(best, q)
    return best
for hh in (2, 2.5, 3.9, 4, 6, 8): jj = 2*int(hh//2); print('Lemma 3.4: h=%s j=%d, min quotient for eps=0: %.5f, eps=1e-3: %.5f' % (hh, jj, F34(hh, jj, 0), F34(hh, jj, 1e-3)))
# Section 10 (3): k(u,t0)/k(0,t0) for theta=.55
th, uu = .55, .2; t0 = math.exp(-uu)*1.0005
for lam in (100, 1000, 10000, 40000):
    b = th*uu-math.log((math.cosh(uu)-t0)/(1-t0)); hh = th*lam
    val = (math.cosh(uu)-t0); lr = -(lam+1)*math.log(val/(1-t0))+math.log(abs(.5*math.exp(-uu)-.5*t0))+hh*uu-math.log(1-t0)
    print('Section 10: lambda=%d log ratio %.2f, lambda*bracket %.2f' % (lam, lr, lam*b))
