# Curated by Paata Ivanisvili
# Sanity test (floating point, not part of the proof): inequality of section 4 (derivative >= Theta, Xi >= 0) on random polygons
import math,random
from scipy.spatial import ConvexHull
import numpy as np
def poly(pts):
    H=ConvexHull(np.array(pts)); return np.array(pts)[H.vertices]
def am(V):
    x,y=V[:,0],V[:,1]; X,Y=np.roll(x,-1),np.roll(y,-1); cr=x*Y-X*y; A=cr.sum()/2
    return A,((x+X)*cr).sum()/6,((y+Y)*cr).sum()/6,np.hypot(X-x,Y-y).sum()
def clip(V,n,d):  # keep x.n>=d
    out=[]
    for i in range(len(V)):
        p,q=V[i],V[(i+1)%len(V)]; a,b=p @ n-d,q @ n-d
        if a>=0: out.append(p)
        if a*b<0: out.append(p+(q-p)*a/(a-b))
    return np.array(out)
random.seed(1); worst=9; cnt=0; wx=9; wl=9
for trial in range(20000):
    tau=random.uniform(0.01,1.2); dl=random.uniform(0,math.pi/2-tau)*random.random()
    t1,t2=tau-dl,tau+dl; P1=(math.cos(t1),-math.sin(t1)); P2=(-math.cos(t2),-math.sin(t2)); n=np.array([-math.sin(dl),math.cos(dl)])
    pts=[P1,P2]
    for _ in range(random.randint(1,8)):
        r=1 if random.random()<0.6 else math.sqrt(random.random()); a=random.uniform(0,2*math.pi); p=(r*math.cos(a),r*math.sin(a))
        if np.dot(p,n)>-math.sin(tau): pts.append(p)
    if len(pts)<3: continue
    K=poly(pts); A,Mx,My,L=am(K)
    # k with (0,k) in K: choose random point on the y axis inside K, below the top and above the chord, k>0, h>|s1|
    C0=clip(clip(K,np.array([1.,0]),-1e-9),np.array([-1.,0]),-1e-9)
    if len(C0)<3: continue
    ylo,yhi=C0[:,1].min(),C0[:,1].max(); k=random.uniform(max(ylo,0.02),yhi) if yhi>0.02 else None
    if k is None: continue
    s1,s2=math.sin(t1),math.sin(t2); h=K[:,1].max()
    if h<=max(-s1,k)+1e-3: continue
    mu=random.uniform(0,0.3); ep=1e-6
    Q1=(math.cos(t1-ep),-math.sin(t1-ep)); Q2=(-math.cos(t2-ep),-math.sin(t2-ep))
    K2=clip(K,n,-math.sin(tau-ep)); K2=poly(list(map(tuple,K2))+[Q1,Q2]); A2,_,My2,L2=am(K2)
    dP=((My2-k*A2-mu*L2)-(My-k*A-mu*L))/ep
    Th=math.cos(tau)**2*(2*k+s1+s2)-3/8*sum(max(k+s,0)*(1+k*s) for s in (s1,s2))+mu*(sum(k*math.cos(t)/math.sqrt(1+2*k*math.sin(t)+k*k) for t in (t1,t2))-2*math.sin(tau))
    cnt+=1; worst=min(worst,dP-Th)
    # Xi inequality: 3 int (y-k) <= Xi for every k with (0,k) in K, provided 2-s_i-3k>=0
    if 2-max(s1,s2)-3*k>=0:
        a=[(math.pi/2+t-k*math.cos(t))/2 for t in (t1,t2)]
        Xi=sum(a[i]*(2-(s1,s2)[i]-3*k) for i in (0,1))-math.cos(tau)*(k*math.cos(dl)+math.sin(tau))*(2*k+2*math.sin(tau)*math.cos(dl))
        wx=min(wx,Xi-3*(My-k*A))
print("tests",cnt,"min(derivative-Theta)=%.6f"%worst,"min(Xi-3int(y-k))=%.6f"%wx)
