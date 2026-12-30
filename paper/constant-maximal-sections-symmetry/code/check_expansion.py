# Curated by Paata Ivanisvili
# numerical check of the second-order expansion of W(y,y';eps,tau) against c, b, D
import numpy as np
from loc import funcs
from mpmath import mpf, radians
r2,r6=np.sqrt(2),np.sqrt(6)
q=np.array([1,0,-1])/r2; qp=np.array([-1,2,-1])/r6
X=lambda y:np.cos(y)*q+np.sin(y)*qp
n=1200; gx,gw=np.polynomial.legendre.leggauss(n)
t=(gx+1)/2; z=t; ph=t*np.pi/2; Z,P=np.meshgrid(z,ph,indexing='ij'); w=np.outer(gw/2,gw/2)
v2=np.stack([(1-Z**2)*np.cos(P)**2,Z**2,(1-Z**2)*np.sin(P)**2])
lin=lambda a:np.tensordot(a,v2,1)
bil=lambda a,b:2*np.dot(a,b)-4*lin(a*b)+lin(a)*lin(b)
def W(y,yp,eps,tau):
    x,N=X(y),X(yp); u2=2*np.sin(eps)/r6; c=np.cos(eps)/r2
    a=1.5*u2*lin(x); b=1.5*u2*lin(N); R=c*np.sqrt(np.maximum(bil(x,x),1e-300)); RN=c*np.sqrt(np.maximum(bil(N,N),1e-300)); C=bil(N,x)/np.maximum(bil(x,x),1e-300)
    # E[Y_+] with Y=b+RN cos: (1/pi)(b acos(-b/RN)+sqrt(RN^2-b^2))
    s=np.clip(-b/RN,-1,1); Yp=(b*np.arccos(s)+RN*np.sqrt(1-s*s))/np.pi
    # E[Y 1{X>tau}], X=a+R cos chi, E[Y|X]=b+C (X-a)
    s=np.clip((tau-a)/R,-1,1); th=np.arccos(s); Y1=(b*th+C*R*np.sin(th))/np.pi
    return float(np.sum(w*(Yp-Y1)))
for (yd,ypd) in [(0,20),(10,-15),(20,-25),(20,28),(-12,5)]:
    y,yp=np.radians(yd),np.radians(ypd); al=yp-y
    f0,f0p,F,Fp,c3=[float(v) for v in funcs(radians(mpf(yd)))]; g0,g0p,G,Gp,_=[float(v) for v in funcs(radians(mpf(ypd)))]
    c=np.cos(al)*f0-np.sin(al)*f0p; b=-1.5*F/c3*np.sin(al); D=(g0-2*G)-np.cos(al)*(f0-2*F)-np.sin(al)*(f0p-2*Fp)
    W0=W(y,yp,0,0); e=.02; t0=.02
    num=lambda s,r:(W(y,yp,s,r)+W(y,yp,-s,-r)-2*W0)
    tt=num(0,t0)/t0**2; ee=num(e,0)/e**2; et=(num(e,t0)-num(e,-t0))/(4*e*t0)
    print(yd,ypd,"tau^2: %.4f vs %.4f | eps^2: %.4f vs %.4f | mixed: %.4f vs %.4f"%(tt,c,ee,D,et,b))
