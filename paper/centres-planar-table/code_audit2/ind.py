# Curated by Paata Ivanisvili
# paper audit 2, N121: (R1)-(R5), (P3), (P4) and (5.6) for q_2 in floating point, at random points or on grids. (These two lines were added at the merge.)
# independent floating checks of statements that rest on programs: (R1), (R2), (R3)-(R5), (P3), (P4) on random points, own code
import numpy as np
from math import *
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(12); m=0.26349020013107/pi; Gs,ts,gs=0.42665687144034,0.12385920269795,-0.04999619110195
J=lambda y,G: quad(lambda t:(t-G)*sqrt(1-t*t),y,1)[0]
def R(s,G): return -3/8*(G-s)**2*sqrt(1-s*s)+J((3*G-s)/2,G) if s<G else J(s,G)
def Pc(psi,chi,G):
    S,c=sin(psi),sin(chi)
    if c+S<1e-12: return 0.
    x=lambda y: cos(psi)+(y+S)/(c+S)*(-cos(chi)-cos(psi)); return -quad(lambda y:(y-G)*x(y),-S,c)[0]
mx=-9
for _ in range(6000):
    psi=rng.uniform(.2,pi/2); n=rng.uniform(.2,psi) if rng.random()<.6 else .2+1e-3*rng.random()
    if n>psi or sin(psi)>2-12*m: continue
    S=sin(psi);c=sin(psi-2*n); v=R(-S,4*m)+R(c,4*m)+Pc(psi,psi-2*n,4*m)
    if v>mx: mx=v;arg=(psi,n)
print('R1 max Theta',mx,arg)
G=.42788; print('R2 max Omega',max((R(-S,G)+R(S,G)+2/3*S*S*sqrt(1-S*S),S) for S in np.linspace(0,.71636,1500)))
def side(s,G,t,g0,Y):   # mode C
    x0=sqrt(1-s*s);a=G-s;y1=(3*G-s)/2;q=a/2;y2=G+t+sqrt((G+t)**2-G*G+q*q+2*g0); ga=lambda y:g0-((y-G)**2-q*q)/2
    return -3/8*a*a*x0+g0*x0-(y1-s)*sqrt(t*t-g0*g0)-quad(lambda y:sqrt(t*t-ga(y)**2),y1,y2)[0]+quad(lambda y:(y-G-2*t)*sqrt(1-y*y),y2,Y)[0],y2
def W(S,G,Y=1):
    t=ts-.3*(G-Gs);r,yr=side(-S,G,t,gs+.02*S,Y);l,yl=side(S,G,t,gs-.02*S,Y);return r+l+2/3*S*S*sqrt(1-S*S)-2*t+t*G/m,yr,yl,t
print('W(0,G*,1)=',W(0,Gs)[0]); d=1e-3
print('R3 max W_1\'\'',max((W(0,g+d)[0]-2*W(0,g)[0]+W(0,g-d)[0])/d**2 for g in np.linspace(4*m,.42788,60)))
w=-9;ok=True
for _ in range(1500):
    S=rng.uniform(.002,.305);g=rng.uniform(4*m,.42788);h=1e-4;w=max(w,(W(S+h,g)[0]-W(S-h,g)[0])/(2*h)/S);v=W(S,g);ok=ok and v[1]>g+2*v[3] and v[1]<1 and v[2]<1
print('R4 max W_S/S',w,' R5',ok)
Gam=.2549583471
def rhs(t,q,k,best=True):
    X=pi*(1-t); c=brentq(lambda c:c+k*tan(c)-X,0,pi/2-1e-13); S=sin(c);s=sin(q);P=pi*t/(2*S)
    U=(k*k/2*(sin(c)/cos(c)**2+atanh(S))-S)/pi; b=min(1,max(0,P*(S/s-1)/Gam)); return U+(1-k)*t-Gam*((1-b)/pi+b*t)+t*s*s*max(0,q/s-(1-k)/(1+cos(q))-P), S-s
r=[rhs(.372,q,1-(pi/2-q)*tan(q)) for q in np.linspace(.746,1.5607,4000)]; print('P3 max',max(x[0] for x in r),' min S-sin q',min(x[1] for x in r))
k2=(pi-1.2-sin(1.2))/(atanh(sin(1.2))+tan(1.2)); t2=(sin(1.2)+k2*atanh(sin(1.2)))/pi
r=[rhs(t,.746,k2) for t in np.linspace(.372,t2,1500)]; print('P4 max',max(x[0] for x in r),' min S-sin q',min(x[1] for x in r)); print('q2 in (5.6):',(1-k2)*cos(.746),'<=',(pi/2-.746)*sin(.746))
