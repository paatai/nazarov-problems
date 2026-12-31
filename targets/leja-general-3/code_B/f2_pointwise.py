# Curated by Paata Ivanisvili
# Independent pointwise check of r_s'' by direct differentiation (mpmath, 40 digits) of r_s = Phi_s/(Phi+c(s)) from the series definition.
import mpmath as mp, random
mp.mp.dps=40
def Phi(x): return -mp.euler-(mp.digamma(x)+mp.digamma(1-x))/2
def Phis(s,x): return mp.nsum(lambda i: (mp.exp(-s*(i+x))/(i+x)+mp.exp(-s*(i+1-x))/(i+1-x))/2,[0,mp.inf])
def r(s,x): return Phis(s,x)/(Phi(x)-mp.log(1-mp.exp(-s)))
random.seed(5); m=9
for _ in range(60):
    s=mp.mpf(random.uniform(2,60)); x=mp.mpf(random.uniform(0.002,0.5))
    v=mp.diff(lambda t:r(s,t),x,2,h=mp.mpf(10)**-10)*mp.exp(s*x)/s**2; m=min(m,v)
for s,x in ((2,0.5),(2,0.0005),(2.5,0.5),(3,0.45),(60,0.5),(60,0.001)):
    v=mp.diff(lambda t:r(mp.mpf(s),t),mp.mpf(x),2,h=mp.mpf(10)**-10)*mp.exp(s*mp.mpf(x))/mp.mpf(s)**2; print(s,x,mp.nstr(v,8)); m=min(m,v)
print("minimum of the pointwise values:",mp.nstr(m,8))
