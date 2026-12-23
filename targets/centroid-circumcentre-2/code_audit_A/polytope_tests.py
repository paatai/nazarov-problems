# Independent tests of Lemma 2, Theorem 1', Theorem 1, (6.1) and Theorem 2 for polytopes (floating point; attack, not proof).
# Written from the text of constructor_A.md only.  Usage: python3 polytope_tests.py [seed]
import sys, math
import numpy as np
from scipy.spatial import ConvexHull
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)

def Dconst(d):
    x,w=np.polynomial.legendre.leggauss(200); t=(x+1)/2; w=w/2
    best=0
    for lam in np.linspace(0,1,20001):
        l=((1-lam)*(1-t)+lam*t)**(d-2); i0,i1,i2=(w*l).sum(),(w*l*t).sum(),(w*l*t*t).sum(); best=max(best,i2/i1-i1/i0)
    return best

def hull(P):
    return ConvexHull(P,qhull_options='QJ Pp') if P.shape[1]>4 else ConvexHull(P,qhull_options='Qt Pp')

def vol(P):
    if P.shape[1]==1: return P.max()-P.min()
    return hull(P).volume

def profile(P,om):
    """heights of the vertices and the section width in the direction om at these heights (exact for polytopes)"""
    t=P[:,0]; s=P[:,1:]@om
    T=np.unique(t); up=np.empty(len(T)); lo=np.empty(len(T))
    # upper and lower hull of the planar projection, by brute force over pairs
    for k,x in enumerate(T):
        a=t<=x; b=t>=x
        ta,sa=t[a],s[a]; tb,sb=t[b],s[b]
        dt=tb[None,:]-ta[:,None]; m=dt>1e-14
        lam=np.where(m,(x-ta[:,None])/np.where(m,dt,1),0.0)
        v=np.where(m,(1-lam)*sa[:,None]+lam*sb[None,:],np.nan)
        same=s[np.abs(t-x)<1e-14]
        vals=np.concatenate([v[m],same]); up[k]=vals.max(); lo[k]=vals.min()
    return T,up-lo

def normalize(P):
    P=P.copy(); a,b=P[:,0].min(),P[:,0].max(); P[:,0]=(P[:,0]-a)/(b-a); return P

def cut(P,tau):
    """vertices of K cut at height tau, rescaled to height 1"""
    t=P[:,0]; low=P[t<=tau+1e-13]; hi=P[t>tau+1e-13]
    new=[low]
    for q in hi:
        for p in low:
            if tau-p[0]>1e-13:
                l=(tau-p[0])/(q[0]-p[0]); r=(1-l)*p+l*q; r[0]=tau; new.append(r[None,:])
    Q=np.vstack(new); Q=Q.copy(); Q[:,0]/=tau
    try:
        H=hull(Q); Q=Q[H.vertices]
    except Exception: pass
    return Q

def shadow(P):
    """|P|, int h1, int h2 for the shadow along e_1"""
    n=P.shape[1]-1; A=vol(P[:,1:])
    B0=P.copy(); B0[:,0]=0; B1=P.copy(); B1[:,0]=1
    return A, A-vol(np.vstack([P,B1])), vol(np.vstack([P,B0]))

def centres(P):
    """b_1, c_1 (and s_1 if d=3) of conv P"""
    d=P.shape[1]; H=hull(P); S=H.simplices; X=P[S]
    E=X[:,1:,:]-X[:,:1,:]; G=np.einsum('ijk,ilk->ijl',E,E)
    ar=np.sqrt(np.maximum(np.linalg.det(G),0))/math.factorial(d-1); b=(ar*X[:,:,0].mean(1)).sum()/ar.sum()
    z=P[H.vertices].mean(0); M=X-z; v=np.abs(np.linalg.det(M))/math.factorial(d)
    c=(v*(X[:,:,0].sum(1)+z[0])/(d+1)).sum()/v.sum()
    s=None
    if d==3:
        cur={int(i):2*math.pi for i in H.vertices}
        for tri in S:
            for k in range(3):
                p,q,r=P[tri[k]],P[tri[(k+1)%3]],P[tri[(k+2)%3]]
                u,w=q-p,r-p; ang=math.atan2(np.linalg.norm(np.cross(u,w)),u@w); cur[int(tri[k])]-=ang
        s=sum(P[i,0]*a for i,a in cur.items())/(4*math.pi)
        assert abs(sum(cur.values())-4*math.pi)<1e-6
    return b,c,s

def dirs(n,m):
    if n==1: return np.array([[1.0]])
    if n==2:
        a=(np.arange(m)+rng.random())*math.pi/m; return np.stack([np.cos(a),np.sin(a)],1)
    x=rng.normal(size=(m,n)); return x/np.linalg.norm(x,axis=1)[:,None]

def randP(d,N):
    kind=rng.integers(4)
    P=rng.normal(size=(N,d))*np.exp(rng.normal(size=d)*rng.choice([0.3,1.0,2.0]))
    if kind==1:
        P[:,0]=rng.integers(0,2,size=N); P[:2,0]=[0,1]
    if kind==2:
        P[:,0]=np.round(rng.random(N)*3)/3; P[:2,0]=[0,1]
    if kind==3: P[:,1:]*=np.exp(rng.normal(size=(N,1)))
    return normalize(P)

def lastpeak(P,om):
    T,w=profile(P,om); return T[np.where(w>=w.max()*(1-1e-12))[0][-1]]
def firstpeak(P,om):
    T,w=profile(P,om); return T[np.where(w>=w.max()*(1-1e-12))[0][0]]

def ratioL(P,om):
    """n*int(h1+h2)/|P| for the part of K below the last peak of the width in the direction om; should be >= 1"""
    tau=lastpeak(P,om)
    if tau<1e-6: return None
    Q=cut(P,tau); A,h1,h2=shadow(Q); return P.shape[1]-1 if A<=0 else (P.shape[1]-1)*(h1+h2)/A
def ratioB(P,om):
    tau=lastpeak(P,om)
    if tau<1e-6: return None
    Q=cut(P,tau); return 2*(P.shape[1]-1)*centres(Q)[0]

def climb(f,P,om,steps,keep=None):
    best=f(P,om); sc=0.3
    for k in range(steps):
        Q=P.copy()
        if rng.random()<0.5: Q[rng.integers(len(P))]+=rng.normal(size=P.shape[1])*sc*np.concatenate([[1],np.ptp(P[:,1:],axis=0)+1e-9])
        elif rng.random()<0.5: Q[:,1:]=Q[:,1:]*np.exp(rng.normal(size=P.shape[1]-1)*sc)
        else: Q[:,1:]+=np.outer(Q[:,0],rng.normal(size=P.shape[1]-1)*sc*np.ptp(P[:,1:],axis=0))
        try:
            Q=normalize(Q); v=f(Q,om)
        except Exception: continue
        if v is not None and v<best: best,P=v,Q
        elif k%40==39: sc=max(sc*0.85,1e-3)
    return best,P

if __name__=='__main__':
    print('D_d for d=2..6:',[round(Dconst(d),7) for d in range(2,7)],' 1-sqrt(2/3)=',round(1-math.sqrt(2/3),7))
    # (A) Lemma 2 and the last sentence of Theorem 1'
    for d,N,R,C in ((2,6,1500,12),(3,7,1500,12),(4,8,600,8),(5,9,200,4)):
        n=d-1; mL=9; mB=9; bestP=[]
        for i in range(R):
            try:
                P=randP(d,rng.integers(d+1,d+N)); om=dirs(n,1)[0]; a=ratioL(P,om); b=ratioB(P,om)
            except Exception: continue
            if a is None: continue
            mL=min(mL,a); mB=min(mB,b); bestP.append((a,b,i,P,om))
        bestP.sort(key=lambda x:x[0]); cl=[climb(ratioL,p[3],p[4],400)[0] for p in bestP[:C]]
        bestP.sort(key=lambda x:x[1]); cb=[climb(ratioB,p[3],p[4],400)[0] for p in bestP[:C]]
        print('d=%d: n*int(h1+h2)/|P| >= 1: random min %.6f, after local search %.6f;  2(d-1)*b_1 >= 1: random min %.6f, after local search %.6f'%(d,mL,min(cl),mB,min(cb)),flush=True)
