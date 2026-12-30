# Curated by Paata Ivanisvili
# Remarks 10.1, 10.2 and Section 1.3 of "Reflectionless measures near planes"
import mpmath as mp, numpy as np
from scipy.integrate import quad
mp.mp.dps=25
def C(e,b): return mp.gamma(b+1)*mp.gamma(1-e)/mp.gamma(b+2-e)-mp.gamma(e-1-b)*mp.gamma(1-e)/mp.gamma(-b)
print('(1) half space of R^n, density dist^b; field = C x^(1+b-e)+const, e=s-n+1')
for n,s in ((2,1.5),(2,1.2),(3,2.7),(1,1.5),(2,2.4)):
    e=mp.mpf(s)-n+1
    print('  n=%d s=%.1f:'%(n,s),'  '.join('b=%+.2f C=%s'%(float(b),mp.nstr(C(e,mp.mpf(b)),6)) for b in ((1+s-n)/2,(s-n-1)/2,0.3)),' admissible range b<%.2f'%(s+1-n))
e,b=0.5,0.25          # n=2, s=1.5, direct quadrature with the substitution near the singularities
def F(x,Y=1e7):
    # int_0^Y [sgn(x-y)|x-y|^-e - sgn(1-y)|1-y|^-e] y^b dy with u=|x-y|^(1-e)
    def one(x):
        g=lambda u:(x-u**2)**b*2; h=lambda u:(x+u**2)**b*2
        return quad(g,0,np.sqrt(x),limit=400)[0]-sum(quad(h,p,q,limit=400)[0] for p,q in zip([0,1,10,100,1000],[1,10,100,1000,np.sqrt(Y-x)]))
    return one(x)-one(1.0)
for x in (0.3,2.0,5.0): print('  direct F(%.1f)-F(1) = %.4f (cut-off 1e7, tail O(Y^(b-e)) = %.4f)'%(x,F(x),1e7**(b-e)*abs(x-1)*0.5/0.25))
print('(2) light double planes between heavy planes')
def force(h,R,m,s):
    bb=mp.mpf(s)-m; c=(2*R)**(-bb)
    return h**(-bb)+R**(bb+1)*c*(mp.zeta(bb,mp.mpf(1)/2+h/(4*R))-mp.zeta(bb,mp.mpf(1)/2-h/(4*R)))+c*(mp.zeta(bb,1+h/(2*R))-mp.zeta(bb,1-h/(2*R)))
for m,s in ((1,1.5),(1,1.9),(2,2.3)):
    for R in (3,30,300,3000):
        lo,hi=mp.mpf('0.01'),mp.mpf(R)
        for _ in range(80):
            mid=(lo+hi)/2
            if force(mid,mp.mpf(R),m,s)>0: lo=mid
            else: hi=mid
        h=lo; r=mp.sqrt(R)*2
        D=2*r**(m-s); A=r*(R**(s-m+1)*2*mp.mpf(R)**(m-s-1))/(1)   # orders of magnitude only
        print('  m=%d s=%.1f R=%d: h=%s, force %s; D/A at r=2 sqrt R is of the order %s'%(m,s,R,mp.nstr(h,7),mp.nstr(force(h,mp.mpf(R),m,s),2),mp.nstr(D/A,3)))
