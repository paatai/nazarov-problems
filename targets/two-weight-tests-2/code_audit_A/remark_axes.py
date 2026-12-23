# Curated by Paata Ivanisvili
# The remark after Lemma 1 (are the truncations needed in Lemma 1?).  Exact check with rational numbers + one sign check.
# (a) f(u,v) of the remark: one-sided limits on the axis u = 0 are -phi(v), +phi(v); so no continuous kernel without zeros and nu >= 0 have kappa*nu = f du dv.
# (b) Beurling kernel kappa(y) = -1/(pi y^2), nu = |y|^2 (length on the two axes): int_R kappa dnu = 0 for every square R with 0 inside, but not after truncation.
import math, random
from fractions import Fraction as F
random.seed(1)
def bump(t): return math.exp(-1/(1-t*t)) if abs(t)<1 else 0.0
def phi(t): return bump((t-1.2)/0.4)-bump((t+1.2)/0.4)
def f(u,v): return phi(u-v)*((u>0 and v>0)-(u<0 and v<0))+phi(u+v)*((u<0<v)-(v<0<u))
print('(a) v, f(0+,v), f(0-,v), phi(v):',[(v,round(f(1e-9,v),3),round(f(-1e-9,v),3),round(phi(v),3)) for v in (1.0,1.2,1.4)])
bad=0
for _ in range(10000):
    p,q=F(random.randint(1,999),1000),F(random.randint(1,999),1000); s=p+q; r=F(random.randint(1,999),1000)*s; t=s-r
    # on the horizontal axis kappa*|y|^2 = -1/pi, on the vertical axis +1/pi  (y = i v, y^2 = -v^2)
    if -(p+q)+(r+t)!=0: bad+=1
print('(b) 10000 squares, violations of int_R kappa dnu = 0:',bad)
def chi(r):
    u=min(max(r-1,0),1); return u*u*u*(10-15*u+6*u*u)
def I(b,a,N=4000): return sum(chi((i+.5)*b/N/a) for i in range(N))*b/N          # int_0^b chi(u/a) du
p,q,r,t,a=0.3,0.7,0.5,0.5,0.25
print('(b) with the truncation a = 0.25, R = [-0.7,0.3]x[-0.5,0.5]: pi*int_R chi kappa dnu = %.4f'%(-(I(p,a)+I(q,a))+I(r,a)+I(t,a)))
