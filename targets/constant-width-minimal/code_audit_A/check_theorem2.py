# Audit of Section 5 (Theorem 2) of constructor_A.md.  Evidence only; the proof is by hand.
# (1) exact identities behind Phi, G and the quartic, Sturm count on [0,1]
# (2) worst case of |alpha u + beta p - q| over ALL admissible triples (u,p,q) in R^3 (three vectors span at most R^3)
# (3) the best pair (alpha,beta) for the exact admissible set; special cases quoted in the remarks
import numpy as np, sympy as sp
from scipy.optimize import minimize, minimize_scalar, brentq
s,x,h,z,al,be,D,b,uq,pq=sp.symbols('s x h z alpha beta D b uq pq',real=True)
# |S-q|^2 with -2<p,q> <= 4-s-b and -2<u,q> <= -2h+zs+4D+4z-zb
val=al**2+2*al*be*h+be**2*s+b+al*(-2*h+z*s+4*D+4*z-z*b)+be*(4-s-b)
Phi=2+al**2+2*al*be*h+2*be-be*(1-be)*s-2*al*h+al*((2+s)*z+4*D)
print('(1) Phi identity      :',sp.expand(val.subs(b,2)-Phi)==0,'; coefficient of b:',sp.factor(sp.diff(val,b)))
print('    (5.2) from the triangle inequality:',sp.expand(((D+2*z)**2-1-z**2*b).subs(D**2,1-2*z*h+z**2*s)-z*(-2*h+z*s+4*D+4*z-z*b))==0 or sp.expand(sp.expand((D+2*z)**2-1-z**2*b)-D**2+(1-2*z*h+z**2*s)-z*(-2*h+z*s+4*D+4*z-z*b))==0)
Y2=(s-1)/(12*s-4-s**2)
Y=sp.symbols('Y',positive=True); zs=(1-(2+s)*Y)/s
print('    root^2 = 16 Y^2   :',sp.simplify(sp.expand((1-2*zs+s*zs**2)*s-((2+s)**2*Y**2+s-1)))==0, sp.simplify(((2+s)**2*Y2+s-1)/s-16*Y2)==0)
a0,b0=sp.Rational(14,25),sp.Rational(7,25)
G=sp.symbols('G')
Ph=sp.expand((2+al**2+2*al*be+2*be-be*(1-be)*s-2*al+al*(4+G)).subs({al:a0,be:b0}))
print('    Phi(s,1,z(s))     :',sp.simplify(Ph-(4+(192-126*s+350*G)/sp.Integer(625)))==0)
T=sp.expand(((126*s**2-192*s)/350+3*s-2).subs(s,1+x)); P=sp.expand(T**2-x*(7+10*x-x**2))
print('    T =',T,'; T^2-x(7+10x-x^2) =',P,'; real roots in [0,1]:',sp.Poly(P,x).count_roots(0,1),'; min on [0,1] = %.5f'%min(float(P.subs(x,t)) for t in np.linspace(0,1,2001)))
print('    alpha^2+2 alpha beta =',a0**2+2*a0*b0,'= (14 sqrt2/25)^2:',(a0*sp.sqrt(2))**2==a0**2+2*a0*b0)

# (2) coordinates: u=e1, p=(h,sqrt(s-h^2),0), q arbitrary with |q|^2<=2, |p-q|<=2, <q,u> >= h-2.
def worst(a,bb,h=1.0,n=60,use_q2=True):
    best=(-9,None); rng=np.random.default_rng(0)
    for s_ in np.linspace(max(1,h*h)+1e-12,2,41):
        p=np.array([h,np.sqrt(max(s_-h*h,0)),0.]); S=a*np.array([1.,0,0])+bb*p
        # maximize |S-q| on the intersection of two balls and a half space: extreme points; sample sphere-sphere circle and spheres
        th=np.linspace(0,np.pi,721); ph=np.linspace(0,np.pi,181); Th,Ph_=np.meshgrid(th,ph,indexing='ij')
        d=np.stack([np.cos(Th),np.sin(Th)*np.cos(Ph_),np.sin(Th)*np.sin(Ph_)],-1).reshape(-1,3)
        for c,r in ((np.zeros(3),np.sqrt(2)),(p,2.0)):
            q=c+r*d; ok=((q*q).sum(1)<=2+1e-9)&(((q-p)**2).sum(1)<=4+1e-9)&(q[:,0]>=h-2-1e-9)
            if ok.any():
                v=((S-q[ok])**2).sum(1); i=v.argmax()
                if v[i]>best[0]: best=(v[i],(s_,q[ok][i]))
        # circle |q|^2=2,|q-p|=2
        t=(s_-2)/2; e=p/np.sqrt(s_); c0=t/np.sqrt(s_); rr=2-c0*c0
        if rr>=0:
            f=np.array([-e[1],e[0],0]); g=np.array([0,0,1.]); an=np.linspace(0,2*np.pi,4001)
            q=c0*e+np.sqrt(rr)*(np.cos(an)[:,None]*f+np.sin(an)[:,None]*g); ok=q[:,0]>=h-2-1e-9
            if ok.any():
                v=((S-q[ok])**2).sum(1); i=v.argmax()
                if v[i]>best[0]: best=(v[i],(s_,q[ok][i]))
    return best
w=worst(.56,.28); print('(2) alpha=.56,beta=.28: max |S-q|^2 = %.5f (must be < 4) at |p|^2=%.3f, q=%s'%(w[0],w[1][0],np.round(w[1][1],3)))
# upper bound of the proof for comparison
def Phi_min(a,bb,s_):
    f=lambda z_:2+a*a+2*a*bb+2*bb-bb*(1-bb)*s_-2*a+a*((2+s_)*z_+4*np.sqrt(max(1-2*z_+z_*z_*s_,0)))
    r=minimize_scalar(f,bounds=(0,1),method='bounded',options={'xatol':1e-12}); return min(r.fun,f(0.))
m=max(Phi_min(.56,.28,s_) for s_ in np.linspace(1,2,2001)); print('    max_s min_z Phi = %.5f'%m)
# (3)
def value(a,bb): return a*a+2*a*bb
def bmax(a,test):       # largest beta<=1-a with test<=4
    lo,hi=0.,1-a
    if test(a,hi)<=4: return hi
    for _ in range(40):
        mid=(lo+hi)/2
        if test(a,mid)<=4: lo=mid
        else: hi=mid
    return lo
sg=np.linspace(1,2,201)
t1=lambda a,bb:max(Phi_min(a,bb,s_) for s_ in sg)
best=max((np.sqrt(value(a,bmax(a,t1))),a) for a in np.linspace(.4,.73,34)); print('(3) best constant of the method (Phi): %.4f at alpha=%.2f'%best)
t0=lambda a,bb:max(2+a*a+2*a*bb+2*bb-bb*(1-bb)*s_+2*a for s_ in (1.,2.))
best=max((np.sqrt(value(a,bmax(a,t0))),a) for a in np.linspace(.4,.73,331)); print('    with z=0 only: %.4f at alpha=%.3f'%best)
t2=lambda a,bb:2+a*a+2*a*bb+2*bb*bb+2*a
best=max((np.sqrt(value(a,bmax(a,t2))),a) for a in np.linspace(.4,.73,3301)); print('    |p|^2=2: %.5f ; ((71-17 sqrt17)/2)^(1/4) = %.5f'%(best[0],((71-17*17**.5)/2)**.25))
