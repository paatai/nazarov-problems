# Curated by Paata Ivanisvili
"""Numerical test (evidence only) for constructor_A_part4.md, plane and explicit examples. o = 0, R = 1.
(1) d=2, random polygons: <c-o,u> < w/2, <s-o,u> < h_K(u)/2, |s-o| <= 1/pi, |s-o| <= diam/(2 pi), <i-o,u> <= r+h_K(-u) if positive; c boundary centroid, s Steiner point, i incentre
(2) d=2: the function Q(a,b) of Section 4 is positive on 0<=a<=b/3, 0<b<=1
(3) the bodies K_eps: ratio <c-o,u>/w -> (2d-3)/(2d-2) and <g-o,u>/w -> (d-1)/d."""
import numpy as np, sys, time
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
from scipy.integrate import quad
from check_boundary_incentre import data, simplex_vol
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def contact2():
    if rng.random()<.4: t=rng.uniform(0,2*np.pi); return np.array([[np.cos(t),np.sin(t)],[-np.cos(t),-np.sin(t)]])
    while True:
        t=np.sort(rng.uniform(0,2*np.pi,3)); g=np.diff(np.r_[t,t[0]+2*np.pi])
        if g.max()<=np.pi: return np.c_[np.cos(t),np.sin(t)]
def plane(P):
    H=ConvexHull(P); X=P[H.vertices]; e=np.roll(X,-1,0)-X; L=np.linalg.norm(e,axis=1); m=(X+np.roll(X,-1,0))/2; c=(L[:,None]*m).sum(0)/L.sum(); an=np.arctan2(e[:,1],e[:,0]); ex=(an-np.roll(an,1))%(2*np.pi); s=(ex[:,None]*X).sum(0)/ex.sum()
    N=H.equations[:,:2]; b=-H.equations[:,2]; r=linprog([0,0,-1],A_ub=np.c_[N,np.ones(len(N))],b_ub=b,bounds=[(None,None)]*2+[(0,None)],method='highs').x
    return X,c,s,r[:2],r[2]
print('Curated by Paata Ivanisvili')
m=dict(c=-9,s=-9,sR=-9,sD=-9,i=-9,iw=-9); t0=time.time(); n=0
while time.time()-t0<40:
    C=contact2(); k=int(rng.integers(1,12)); X=rng.normal(size=(k,2)); X/=np.linalg.norm(X,axis=1)[:,None]; 
    if rng.random()<.7: X*=rng.random((k,1))**.5
    th=rng.uniform(0,2*np.pi); u=np.array([np.cos(th),np.sin(th)])
    if rng.random()<.6: X=X[X@u>0]
    if rng.random()<.3: X=X*rng.choice([1,.3,.05])+0*u
    P=np.vstack([C,X])
    try: V,c,s,i,r=plane(P)
    except Exception: continue
    n+=1; q=V@u; b=q.max(); a=-q.min(); w=a+b; D=max(np.linalg.norm(V-v,axis=1).max() for v in V); m['c']=max(m['c'],c@u/w); m['s']=max(m['s'],s@u/b if b>1e-9 else -9); m['sR']=max(m['sR'],np.linalg.norm(s)*np.pi); m['sD']=max(m['sD'],np.linalg.norm(s)*2*np.pi/D)
    m['i']=max(m['i'],(i@u-r-a) ); m['iw']=max(m['iw'],i@u/w)
print('plane, %d polygons: max <c,u>/w %.4f (<.5), <s,u>/h(u) %.4f (<.5), pi|s| %.4f (<=1), 2pi|s|/diam %.4f (<=1), <i,u>-r-h(-u) %.1e (<=0 up to rounding), <i,u>/w %.4f (<=.5)'%(n,m['c'],m['s'],m['sR'],m['sD'],m['i'],m['iw']))
half=np.c_[np.cos(np.linspace(0,np.pi,2001)),np.sin(np.linspace(0,np.pi,2001))]; print('half disc: pi|s| = %.6f'%(np.pi*np.linalg.norm(plane(half)[2])))
best=9.
for b in np.r_[np.linspace(.02,.99,60),.999,1.]:
    for a in np.linspace(0,b/3,25):
        mm=(a+b)/2; q=(b-a)/2; I=np.sqrt(1-mm**2)-np.sqrt(1-b*b)-mm*(np.arcsin(b)-np.arcsin(mm)); Q=mm*np.sqrt(1-a*a)+mm*mm/2-I-q*np.sqrt(1-b*b); best=min(best,Q/(b*(a+b*b)))
print('min of Q(a,b)/(b(a+b^2)) on the grid: %.4f (> 0)'%best)
for d in (3,4):
    for ep in (.1,.03,.01):
        Z=[np.r_[1.,np.zeros(d-1)],np.r_[-1.,np.zeros(d-1)]]; S=[[1.],[-1.]] if d==3 else [[np.cos(t),np.sin(t)] for t in np.linspace(0,2*np.pi,33)[:-1]]
        for z in S:
            for x in (1-ep,-(1-ep)): Z.append(np.r_[x,ep*np.array(z),ep**2])
        P=np.array(Z); sc=np.r_[1,np.full(d-2,ep),ep**2]; H=ConvexHull(P/sc); T=P[H.simplices]; ar=np.array([simplex_vol(t) for t in T]); c=(ar*T.mean(1)[:,-1]).sum()/ar.sum(); X=P/sc; q=X[H.vertices].mean(0); vol=np.abs(np.linalg.det(X[H.simplices]-q)); g=(vol*(X[H.simplices][:,:,-1].sum(1)+q[-1])/(d+1)).sum()/vol.sum()
        print('d=%d eps=%.2f max|x|=%.4f: <c-o,u>/w = %.4f (limit %.4f), <g-o,u>/w = %.4f (limit %.4f)'%(d,ep,np.linalg.norm(P,axis=1).max(),c/ep**2,(2*d-3)/(2*d-2),g,(d-1)/d))
