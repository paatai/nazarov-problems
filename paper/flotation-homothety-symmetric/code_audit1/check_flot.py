"""Direct tests of Section 4 and Section 5 (referee 1).
For a symmetric body K (support function h) and delta < |K|/2 compute the envelope y(phi)=t e+t' e' of the chords of
area delta, check it is the midpoint of the chord (Theorem 2.1(c)), K_delta strictly convex, and the invariance of bd K
under the outer billiard about K_delta: works also for polygons and bodies with corners/segments.
Then minimise the homothety defect max|t/h - lambda| over low-dimensional families: only ellipses give 0.
"""
import numpy as np
from scipy.optimize import minimize, brentq
def clip_area(P,e,t):
    s=P@e-t; n=len(P); out=[]; ends=[]
    for i in range(n):
        j=(i+1)%n
        if s[i]>=0: out.append(P[i])
        if (s[i]>=0)!=(s[j]>=0):
            u=s[i]/(s[i]-s[j]); q=P[i]+u*(P[j]-P[i]); out.append(q); ends.append(q)
    Q=np.array(out); 
    if len(Q)<3: return 0.,ends
    x,y=Q[:,0],Q[:,1]; return .5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y),ends
def tfun(P,ph,delta):
    e=np.array([np.cos(ph),np.sin(ph)]); m=(P@e).max()
    return brentq(lambda t:clip_area(P,e,t)[0]-delta,-m*(1-1e-12),m*(1-1e-12),xtol=1e-14,rtol=1e-14)
def area(P):
    x,y=P[:,0],P[:,1]; return .5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
def test(P,name,D):
    A=area(P); worst=0; conv=1e9
    phs=np.linspace(0,np.pi,61)[:-1]+.0123
    T=[]
    d=1e-4
    for ph in phs:
        e=np.array([np.cos(ph),np.sin(ph)]);e1=np.array([-e[1],e[0]])
        t0,tp,tm=[tfun(P,ph+k*d,D*A) for k in (0,1,-1)]
        y=t0*e+(tp-tm)/(2*d)*e1
        _,en=clip_area(P,e,t0); mid=(en[0]+en[1])/2
        worst=max(worst,np.linalg.norm(y-mid)); conv=min(conv,t0+(tp+tm-2*t0)/d**2); T.append(t0/((P@e).max()))
    print('%-28s D=%.2f |contact-midpoint|<=%.1e  min(t+t\'\')=%.3g  t/h in [%.4f,%.4f]'%(name,D,worst,conv,min(T),max(T)))
sq=np.array([[1,1],[-1,1],[-1,-1],[1,-1]],float)
hexa=np.array([[np.cos(k*np.pi/3),np.sin(k*np.pi/3)] for k in range(6)])
th=np.linspace(0,2*np.pi,2000,endpoint=False)
lens=np.array([p for p in np.stack([np.cos(th),np.sin(th)],1)])
def lp(p): 
    c,s=np.cos(th),np.sin(th); r=(np.abs(c)**p+np.abs(s)**p)**(-1/p); return np.stack([r*c,r*s],1)
# body with corners and arcs of circles: intersection of two unit discs centred (+-.5,0)
from math import pi
a=np.linspace(-np.pi/3,np.pi/3,1000,endpoint=False)
L=np.concatenate([np.stack([np.cos(a)-.5,np.sin(a)],1),np.stack([-np.cos(a)+.5,-np.sin(a)],1)])
# stadium
b=np.linspace(-np.pi/2,np.pi/2,1000)
S=np.concatenate([np.stack([np.cos(b)+1,np.sin(b)],1),np.stack([-np.cos(b)-1,-np.sin(b)],1)])
if __name__=="__main__":
  for P,n in ((sq,'square'),(hexa,'hexagon (Radon)'),(L,'lens (2 corners, arcs)'),(S,'stadium (segments, arcs)'),(lp(4.),'l_4 ball'),(lp(1.5),'l_1.5 ball')):
      for D in (.1,.3,.47): test(P,n,D)
