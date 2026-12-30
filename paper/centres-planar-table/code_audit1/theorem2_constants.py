# Curated by Paata Ivanisvili
# paper audit 1, N121: constants of Theorem 2, and |s-b| of K(phi,B) from polygons
import numpy as np
from mpmath import mp, mpf, findroot, sin, cos, tan, atanh, pi, nstr, diff, sqrt
mp.dps=25
A=lambda p:atanh(sin(p)); pw=findroot(lambda p:p+2*sin(p)+cos(p)*A(p)-pi,mpf('.908')); Jw=(2-cos(pw))*(pi-pw)-3*sin(pw)
print("phi_w",nstr(pw,12),"J_w",nstr(Jw,10),"C_w'",nstr(Jw/(4*pi),12))
B=lambda p:(pi-p-sin(p))/(A(p)+tan(p)); a=lambda p:2*sin(p)+2*B(p)*A(p); j=lambda p:2*B(p)*(A(p)-sin(p))+B(p)**2*(sin(p)/cos(p)**2-A(p))
pD=findroot(lambda p:diff(lambda x:j(x)/a(x),p),mpf('1.025')); print("phi_D",nstr(pD,10),"C_D",nstr(j(pD)/(2*pi*a(pD)),13),"B",nstr(B(pD),8),"a",nstr(a(pD),8))
def body(p,Bv,n=20001):  # polygonal points of K(p,B)
    th=np.linspace(-p,p,n); r=1+Bv/np.cos(th)**2; h=th[1]-th[0]; fx=r*np.cos(th); fy=-r*np.sin(th); c=lambda f:np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*h)]); return np.stack([c(fx),c(fy)],1)
def sb(P):
    P=np.vstack([P,P[:1]]); d=np.diff(P,axis=0); l=np.hypot(d[:,0],d[:,1]); b=((P[1:]+P[:-1])/2*l[:,None]).sum(0)/l.sum()
    ang=np.unwrap(np.arctan2(d[:,1],d[:,0])); ang=np.append(ang,ang[0]-2*np.pi); w=ang[:-1]-ang[1:]; s=(P[1:-1]*w[:-1,None]).sum(0)+P[-1]*w[-1]; return b,s/(2*np.pi),l.sum()
for p,Bv,C in ((float(pw),float(cos(pw)),"w"),(float(pD),float(B(pD)),"D")):
    P=body(p,Bv); b,s,L=sb(P); D=np.hypot(*(P[0]-P[-1])); print(C,"|s-b|/wbar %.8f |s-b|/length of the lower edge %.9f"%(np.hypot(*(b-s))/(L/np.pi),np.hypot(*(b-s))/D))
