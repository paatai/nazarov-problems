# Curated by Paata Ivanisvili
# sanity checks for the audit of Theorem C
# (1) Lemma 1 / (E2): solution on two intervals [-b,-a] u [a,b] (preimage of an interval under z^2), m=2: lines, level classes, orientation, [v1,v2] n C
# (2) f(z)=z+t^2/z : disc of radius t -> segment, normalisation of the comb
# (3) similarity formulas of part (a)
import numpy as np
from scipy.integrate import solve_ivp
a,b=1.0,2.0; m=2.0
# nu = p^* nu_0, p=z^2, nu_0 = arcsine of [a^2,b^2]; F = p'(z)/sqrt((p-a^2)(p-b^2)), U = log|w+sqrt(w^2-1)| + const with w=(2p-a^2-b^2)/(b^2-a^2)
A,B=a*a,b*b
def sq(w):
    r=np.sqrt(w-1+0j)*np.sqrt(w+1+0j); return r
def om(z): w=(2*z*z-A-B)/(B-A); return w+sq(w)
c0=np.log((B-A)/4)
U=lambda z:np.log(abs(om(z)))+c0          # U = 2 log|z| + o(1)
F=lambda z:2*z/((B-A)/2*sq((2*z*z-A-B)/(B-A)))
z=30*np.exp(0.7j); print("U-2log|z| at |z|=30:",U(z)-2*np.log(30),"  F*z:",F(z)*z)
# Z(u,v): p(Z) = inverse of om at exp((u-c0)+i v) ; v in R/4pi, two branches of the square root
def Z(u,v):
    zeta=np.exp(u-c0+1j*v); w=(zeta+1/zeta)/2; p=(w*(B-A)+A+B)/2
    # continuous branch in u from +infinity: Z ~ exp((u+iv)/2)
    us=np.linspace(max(u,8.0),u,400); prev=np.exp((us[0]+1j*v)/2)
    for x in us:
        ze=np.exp(x-c0+1j*v); p=(((ze+1/ze)/2)*(B-A)+A+B)/2; s=np.sqrt(p+0j); prev=s if abs(s-prev)<abs(s+prev) else -s
    return prev
crit=U(1e-9+0j); print("level of the critical point 0:",crit,"  H = c0 =",c0)
print("ends e(v), v=0.5,-0.5, 2pi+0.5, 2pi-0.5:",[np.round(Z(c0+1e-12,v),6) for v in (0.5,-0.5,2*np.pi+0.5,2*np.pi-0.5)])
# below the critical level there are two classes: |v|<pi (right interval) and |v-2pi|<pi; test (E2) on [v1,v2] n C for v1,v2 in the same class, arc passing through the other class
u=(crit+c0)/2; h=1e-5
Zu=lambda v:(Z(u+h,v)-Z(u-h,v))/(2*h)
v1,v2=1.0,4*np.pi-1.0              # both in the class of the right interval; the positive arc [v1,v2] contains the whole other class (pi,3pi)
xs1=np.linspace(v1,np.pi,1501)[:-1]+ (np.pi-v1)/3000; xs2=np.linspace(3*np.pi,v2,1501)[:-1]+(v2-3*np.pi)/3000
I=1j*(sum(Zu(v) for v in xs1)*(np.pi-v1)/1500+sum(Zu(v) for v in xs2)*(v2-3*np.pi)/1500)
print("(E2): Z(u,v2)-Z(u,v1) =",np.round(Z(u,v2)-Z(u,v1),6)," i*int over [v1,v2] n C =",np.round(I,6))
xs=np.linspace(np.pi,3*np.pi,3001)[:-1]+np.pi/3000; print("   integral over the other class (closed curve, should be 0):",np.round(1j*sum(Zu(v) for v in xs)*2*np.pi/3000,6))
# (2)
t=0.8; z=t*1.0000001*np.exp(1j*np.array([.3,1.,2.])); print("(2) image of |z|=t under z+t^2/z:",np.round(z+t*t/z,5)," capacity of [-2t,2t] = t:",t)
# (3) similarity: segment, Z=cosh(u+log2+iv), H=-log2
al=0.9; r=1.7; aa=r*np.exp(1j*al); bb=0.3-0.2j; Zs=lambda u,v:np.cosh(u+np.log(2)+1j*v); Zp=lambda u,v:aa*Zs(u-np.log(r),v-al)+bb
print("(3) (E5) for Z' at u=12:",np.round(Zp(12,2.)*np.exp(-(12+2j)),6)," e'(v)-e'(2al-v):",np.round(Zp(-np.log(2)+np.log(r),2.)-Zp(-np.log(2)+np.log(r),2*al-2.),12))
