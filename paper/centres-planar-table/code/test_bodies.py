# Curated by Paata Ivanisvili
# Independent test: the optimal bodies of Theorems 1-3 as fine polygons; centres computed from the definitions.
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
pi=np.pi; A=lambda x:np.arctanh(np.sin(x))
def centres(P):
    P=np.asarray(P); Q=np.roll(P,-1,0); e=Q-P; l=np.hypot(e[:,0],e[:,1]); ok=l>1e-15; P=P[ok]; Q=np.roll(P,-1,0); e=Q-P; l=np.hypot(e[:,0],e[:,1])
    L=l.sum(); b=((P+Q)/2*l[:,None]).sum(0)/L; cr=P[:,0]*Q[:,1]-P[:,1]*Q[:,0]; ar=cr.sum()/2; g=((P+Q)*cr[:,None]).sum(0)/(6*ar)
    an=np.unwrap(np.arctan2(e[:,1],e[:,0])); prev=np.roll(an,1); prev[0]-=2*pi; s=(P*(an-prev)[:,None]).sum(0)/(2*pi)   # exterior angles
    d=max(np.hypot(P[:,0]-p[0],P[:,1]-p[1]).max() for p in P[::max(1,len(P)//400)])
    return g,b,s,L,ar,d
def upper(xi,ys):   # body |x|<=xi(y), 0<=y<=1, counterclockwise
    x=np.array([xi(y) for y in ys]); R=np.c_[x,ys]; return np.r_[R,np.c_[-x[::-1],ys[::-1]]]
def Kk(k,n=4000):
    f=lambda e:1-np.sqrt(1-e*e)-e*(k-e)*(np.arccosh(1/(e*(k-e))*k)-np.arccosh(1/e)); e=brentq(f,k/2*(1+1e-9),k*(1-1e-9)); c=e*(k-e)
    xi=lambda y: np.sqrt(max(0,1-y*y)) if y>=e else np.sqrt(1-e*e)+c*(np.arccosh((k-y)/c)-np.arccosh((k-e)/c))
    return upper(xi,np.r_[np.linspace(0,e,n),np.sin(np.linspace(np.arcsin(e),pi/2,n))[1:]])
f=lambda k:centres(Kk(k))[1][1]
kR=brentq(lambda k:f(k)-k,.3,.5,xtol=1e-10); kw=brentq(lambda k:f(k)-k/2,.6,.78,xtol=1e-10); g,b,s,L,ar,d=centres(Kk(kw)); print('Thm 1: kR %.8f kw %.8f Cw %.8f'%(kR,kw,b[1]/(L/pi)))
def KB(p,B,n=8000):
    th=np.linspace(p,-p,n); A2=lambda t:np.sin(t)+B*A(t); x=np.array([A2(t) for t in th]); y=np.array([np.cos(t)-B/np.cos(t) for t in th]); y=y-y[0]   # dy=-(1+B/cos^2)sin dtheta
    return np.c_[x,y]
pw=brentq(lambda p:p+2*np.sin(p)+np.cos(p)*A(p)-pi,.5,1.2); g,b,s,L,ar,d=centres(KB(pw,np.cos(pw))); print('Thm 2a: phi %.8f L/2pi %.8f  C %.8f'%(pw,L/2/pi,np.hypot(*(b-s))/(L/pi)))
B=lambda p:(pi-p-np.sin(p))/(A(p)+np.tan(p)); pD=1.0253121181; g,b,s,L,ar,d=centres(KB(pD,B(pD))); print('Thm 2b: L/2pi %.8f C %.9f  B %.8f'%(L/2/pi,np.hypot(*(b-s))/d,B(pD)))
G,t,g0=0.42665687144,0.12385920270,-0.04999619110; y1=1.5*G; y2=G+t+np.sqrt((G+t)**2-.75*G*G+2*g0); gam=lambda y:g0 if y<=y1 else g0-.5*((y-G)**2-G*G/4)
ys=np.r_[np.linspace(0,y1,50),np.linspace(y1,y2,6000)[1:]]; xs=[1.0]
for a,bb in zip(ys[:-1],ys[1:]):
    m=(a+bb)/2; h=bb-a; F=lambda y:gam(y)/np.sqrt(t*t-gam(y)**2); xs.append(xs[-1]+h/6*(F(a)+4*F(m)+F(bb)))
print('match at y2:',xs[-1]-np.sqrt(1-y2**2)); yy=np.r_[ys,np.sin(np.linspace(np.arcsin(y2),pi/2,6000))[1:]]; xx=np.r_[xs,np.sqrt(np.maximum(0,1-yy[len(ys):]**2))]
P=np.r_[np.c_[xx,yy],np.c_[-xx[::-1],yy[::-1]]]; g,b,s,L,ar,d=centres(P); print('Thm 3: g %.8f  tau L-G|K| %.2e  C %.9f  L %.7f'%(g[1],t*L-G*ar,g[1]/(L/pi),L))
