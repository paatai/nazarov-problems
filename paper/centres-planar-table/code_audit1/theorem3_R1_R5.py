# Curated by Paata Ivanisvili
# paper audit 1, N121: Theorem 3 from the system (1.3) by quadrature; (R1)-(R5) on grids from the printed formulas
import numpy as np
from mpmath import mp, mpf, quad, sqrt, findroot, pi, asin, nstr
mp.dps=22
def body(G,t,g0):
    y1=3*G/2; y2=G+t+sqrt((G+t)**2-3*G*G/4+2*g0); g=lambda y:g0-((y-G)**2-G*G/4)/2; sl=lambda y:g(y)/sqrt(t*t-g(y)**2)
    s0=g0/sqrt(t*t-g0*g0); x1=1+y1*s0
    # integrals over [y1,y2] by parts: int xi = [y xi] - int y xi', int y xi = [y^2/2 xi] - int y^2/2 xi'
    I0=quad(sl,[y1,y2]); I1=quad(lambda y:y*sl(y),[y1,y2]); I2=quad(lambda y:y*y*sl(y)/2,[y1,y2]); x2=x1+I0; w=sqrt(1-y2*y2)
    a=y1+s0*y1**2/2+(y2*x2-y1*x1-I1)+(pi/2-asin(y2)-y2*w)/2; My=y1**2/2+s0*y1**3/3+(y2**2*x2/2-y1**2*x1/2-I2)+w**3/3
    l=y1*sqrt(1+s0**2)+quad(lambda y:t/sqrt(t*t-g(y)**2),[y1,y2])+pi/2-asin(y2); return x2-w,2*a,2*My,2+2*l,y1,y2
f=lambda G,t,g:(lambda b:[b[0],b[2]-G*b[1],t*b[3]-G*b[1]])(body(G,t,g))
r=findroot(f,(mpf('.43'),mpf('.125'),mpf('-.05'))); G,t,g=r; b=body(G,t,g); m=G/b[3]
print("G*",nstr(G,14),"tau*",nstr(t,14),"gamma*",nstr(g,13),"C*",nstr(pi*m,15),"y1,y2",nstr(b[4],8),nstr(b[5],8),"L",nstr(b[3],10),"|K|",nstr(b[1],10))
Gs,ts,gs,m=map(float,(G,t,g,m)); G0=.42788; x,wt=np.polynomial.legendre.leggauss(60); x=(x+1)/2; wt=wt/2
seg=lambda y:(np.arccos(y)-y*np.sqrt(1-y*y))/2; mom=lambda y:(1-y*y)**1.5/3
def R(s,G):
    lo=s<G; y=min((3*G-s)/2,1) if lo else s; return mom(y)-G*seg(y)-(3/8*(G-s)**2*np.sqrt(1-s*s) if lo else 0)
best=(-9,)
for p in np.linspace(.2,np.arcsin(2-12*m),200):
    for n in np.linspace(.2,p,120):
        S,ch=np.sin(p),p-2*n; c=np.sin(ch); u=-S+(c+S)*x; X=np.cos(p)+(np.cos(ch)*-1-np.cos(p))*x; P=-(c+S)*np.sum(wt*(u-4*m)*X); best=max(best,(R(-S,4*m)+R(c,4*m)+P,p,n))
print("R1 max Theta",best); Om=lambda S:R(-S,G0)+R(S,G0)+2/3*S*S*np.sqrt(1-S*S); v=[(Om(S),S) for S in np.linspace(0,2-3*G0,4001)]; print("R2 max Omega",max(v))
def B(s,G,t,g0):
    a=G-s; x0=np.sqrt(1-s*s); y1=(3*G-s)/2; y2=G+t+np.sqrt((G+t)**2-G*G+a*a/4+2*g0); y=y1+(y2-y1)*x; ga=g0-((y-G)**2-a*a/4)/2
    return -3/8*a*a*x0+g0*x0-(y1-s)*np.sqrt(t*t-g0*g0)-(y2-y1)*np.sum(wt*np.sqrt(t*t-ga**2))+mom(y2)-(G+2*t)*seg(y2),y2
T=lambda G:ts-.3*(G-Gs)
def W(S,G): t=T(G); return B(-S,G,t,gs+.02*S)[0]+B(S,G,t,gs-.02*S)[0]+2/3*S*S*np.sqrt(1-S*S)-2*t+t*G/m
Gr=np.linspace(4*m,G0,60); h=1e-3; print("R3 max W1''",max((W(0,G+h)-2*W(0,G)+W(0,G-h))/h/h for G in Gr)," W1(G*)",W(0,Gs)," max W1",max(W(0,G) for G in Gr))
q=[((W(S+1e-5,G)-W(S-1e-5,G))/2e-5/S,S,G) for S in np.linspace(.002,.305,80) for G in Gr]; print("R4 max W_S/S",max(q))
e=[(B(-S,G,T(G),gs+.02*S)[1],B(S,G,T(G),gs-.02*S)[1],G+2*T(G)) for S in np.linspace(0,.305,80) for G in Gr]; print("R5 min y2+ -(G+2tau)",min(a-c for a,b,c in e)," max y2",max(max(a,b) for a,b,c in e))
