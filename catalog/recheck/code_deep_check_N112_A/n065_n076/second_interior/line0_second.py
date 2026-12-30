# Curated by Paata Ivanisvili
"""own proof of V<=2.895 Delta in the mean position E tau=Id (used in (0.1), (0.1+), Phi_0, for small a):
2.895 l(x)+Q(x)>=t^2 for all x>0, t=x-1, l=t-log x, Q=2(H^2-(H-kt)^2/(1+ct))-F/x, c=.978796, k=.386182, w=0 on [0,1], piecewise linear in t with the table of arXiv:2612.41854, l. 2654-2670.
Then E tr Q(tau)<=0 (SYSTEM.md (3.3)) gives V=E tr(tau-Id)^2<=2.895 Delta."""
from consts import *
TT = '0 .01 .025 .05 .1 .2 .3 .5 .8 1 1.4 2 3 4 6 9 13 20 30 50 80'.split(); WW = '0 .071289 .116099 .181731 .284495 .447379 .578782 .808337 1.100578 1.280287 1.627533 2.124272 3.504104 4.546197 6.795919 10.712546 17.100233 31.745171 60.663331 147.511101 351.428375'.split()
x_ = [1+q(t) for t in TT]; w_ = [q(z) for z in WW]; al, c, k = r('2.895'), r('.978796'), r('.386182'); N = len(x_)-1
sl = [(w_[i+1]-w_[i])/(x_[i+1]-x_[i]) for i in range(N)]; c0 = [w_[i]-sl[i]*x_[i] for i in range(N)]; assert all(s > 0 for s in sl)
pr = lambda i, x: c0[i]**2*x+c0[i]*sl[i]*x*x+sl[i]**2*x**3/3
Fn, Hn = [fmpq(0)], [arb(0)]
for i in range(N): Fn.append(Fn[-1]+pr(i, x_[i+1])-pr(i, x_[i])); Hn.append(Hn[-1]+arb(sl[i])*arb(x_[i+1]-x_[i])+arb(c0[i])*(arb(x_[i+1])/arb(x_[i])).log())
def lt2(t):          # l/t^2=int_0^1 u/(1+ut)du, decreasing in t; for |t|<.05 by the alternating series, else directly at the ends
    f = lambda t: (t-(1+t).log())/t**2 if abs(float(t)) > .05 else 1/arb(2)-t/3+t*t/4-t**3/5+t**4/6-t**5/7+arb(0, abs(float(t))**6/7/.9)
    a, b = arb(t.lower()), arb(t.upper()); return cell(f(b).lower(), f(a).upper())
ok = True; cnt = 0
# left side: w=H=F=0: 2.895 l/t^2-2k^2/(1+ct)>=1, -1<t<0
assert bool(al*(-1-r('1e-7').log()) > 1+2*k*k/(1-c))          # x<=1e-7: l/t^2>=-1-log x and 1+ct>=1-c
st = [(r('1e-7')-1, arb(-.999)), (arb(-.999), arb(-.9)), (arb(-.9), arb(-.05)), (arb(-.05), arb(0))]
while st:
    a, b = st.pop(); t = cell(a, b); cnt += 1
    if bool(al*lt2(t)-2*k*k/(1+c*t) > 1): continue
    m = arb(((a+b)/2).mid()); st += [(a, m), (m, b)]; assert float(b-a) > 1e-12
# first piece 1<=x<=1.01, w=s t: H>=s(t^2/2)/(1+t) and <=s t^2/2, F=s^2t^3/3.  Q/t^2=[2c t h^2+4kh-2k^2]/(1+ct)-F/(x t^2), h=H/t>=0 (increasing in h)
s0 = arb(sl[0]); st = [(arb(0), arb(.01))]
while st:
    a, b = st.pop(); t = cell(a, b); cnt += 1; h = low(s0*arb(t.lower())/(2*(1+b))) if bool(a > 0) else arb(0)
    if bool(al*lt2(t)+(2*c*t*h*h+4*k*h-2*k*k)/(1+c*t)-s0**2*t/(3*(1+t)) > 1): continue
    m = arb(((a+b)/2).mid()); st += [(a, m), (m, b)]; assert float(b-a) > 1e-12
for i in range(1, N):
    st = [(x_[i], x_[i+1])]
    while st:
        a, b = st.pop(); X = cell(a, b); t = X-1; cnt += 1; H = Hn[i]+arb(sl[i])*(X-arb(x_[i]))+arb(c0[i])*(X/arb(x_[i])).log(); F = arb(Fn[i])+arb(c0[i])**2*(X-arb(x_[i]))+arb(c0[i]*sl[i])*(X*X-arb(x_[i])**2)+arb(sl[i])**2/3*(X**3-arb(x_[i])**3)
        H, F = cell(low(Hn[i]+arb(sl[i])*(arb(a)-arb(x_[i]))+arb(c0[i])*(arb(a)/arb(x_[i])).log()), hi(Hn[i]+arb(sl[i])*(arb(b)-arb(x_[i]))+arb(c0[i])*(arb(b)/arb(x_[i])).log())), cell(arb(Fn[i]+pr(i, a)-pr(i, x_[i])), arb(Fn[i]+pr(i, b)-pr(i, x_[i])))
        if bool(al*(t-X.log())+2*(H*H-(H-k*t)**2/(1+c*t))-F/X-t*t > 0): continue
        m = (a+b)/2; st += [(a, m), (m, b)]; assert b-a > fmpq(1, 10**9)
# t>=80: h=H/t>=2.5 (H'=lam x-part), w<=lam x with lam=w(81)/81
lam = arb(w_[-1])/81; assert bool(Hn[-1] >= r('2.5')*80) and bool(lam >= r('2.5')) and c0[-1] <= 0          # continuation: w=lam x
# w(x)/x<=lam for x<=81: w<=lam x on every node (w is piecewise linear)
assert all(bool(arb(w_[i]) <= lam*arb(x_[i])+r('1e-30')) for i in range(N+1)); h = r('2.5'); tc = arb(80)
print('t>=80:', bool((2*c*tc*h*h)/(1+c*tc)-2*k*k-lam**2/3*(arb(81)/80)**2 > 1)); print('V<=2.895 Delta PROVED,', cnt, 'cells')
