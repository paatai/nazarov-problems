# Curated by Paata Ivanisvili
# the upper bound of Theorem J+ (a),(c) for K=[-1/2,1/2], N, far components with bounds beta_i
import numpy as np
def arcP(I,x,y1,y2):
    """P_x(exit from I=(a,b) lands in (y1,y2)), y1<y2 outside I"""
    a,b=I; L=b-a
    f=lambda s,u,v: 2/np.pi*np.arctan(np.sqrt(s*u/((s+L)*v))) if np.isfinite(s) else 2/np.pi*np.arctan(np.sqrt(u/v))
    if y1>=b-1e-15: return f(y2-b,x-a,b-x)-f(max(y1-b,0),x-a,b-x)
    return f(a-y1,b-x,x-a)-f(max(a-y2,0),b-x,x-a)
def expect(T0,pieces,xs,n=80):
    """E_x l(X) for the exit from T0 (list of intervals); pieces: (y1,y2,val) outside T0"""
    ph=(np.arange(n)+.5)*np.pi/n; nodes=[(a+b)/2+(b-a)/2*np.cos(ph) for a,b in T0]; wq=[(b-a)/2*np.sin(ph)*np.pi/n for a,b in T0]
    def dens(I,x,y): a,b=I; return np.sqrt((x-a)*(b-x))/np.pi/np.sqrt(np.abs((y-a)*(y-b)))/np.abs(y-x)
    N=len(T0); A=np.eye(N*n); r=np.zeros(N*n)
    for i in range(N):
        for q in range(n):
            x=nodes[i][q]; r[i*n+q]=sum(v*arcP(T0[i],x,y1,y2) for y1,y2,v in pieces)
            for j in range(N):
                if j!=i: A[i*n+q,j*n:(j+1)*n]-=dens(T0[i],x,nodes[j])*wq[j]
    w=np.linalg.solve(A,r); out=[]
    for x in xs:
        i=[k for k in range(N) if T0[k][0]<x<T0[k][1]][0]; v=sum(val*arcP(T0[i],x,y1,y2) for y1,y2,val in pieces)
        for j in range(N):
            if j!=i: v+=(dens(T0[i],x,nodes[j])*wq[j]) @ w[j*n:(j+1)*n]
        out.append(v)
    return np.array(out)
def closure(far,Ks):
    """e: images of [p,q] (value beta) under s->k-s, k/2<=s<k, iterated. returns list of (s1,s2,val)"""
    todo=[(p,q,b) for p,q,b in far]; seen=[]; 
    while todo:
        p,q,b=todo.pop()
        for k in Ks:
            lo=max(p,k/2); hi=min(q,k)
            if lo<hi-1e-12:
                im=(max(k-hi,0.0),k-lo,b)
                if im[1]<=im[0]+1e-12: continue
                if any(abs(im[0]-s[0])<1e-9 and abs(im[1]-s[1])<1e-9 and s[2]>=b-1e-12 for s in seen): continue
                seen.append(im); todo.append(im)
    return seen
def mirrors(d,qmax,far=None):
    """finite set K: for s in [d,2q]: s<=k<=s+d, k>=2/3 (d=1/2-x_1)."""
    ks=[]; s=d
    while s<=2*qmax+1e-12:
        k=max(2/3,s+d) if s+d>=2/3 else 2/3
        ks.append(k); s=k+1e-13 if k>s else s+1e-6
        if len(ks)>200: break
    return ks
def weight(x1,farR,farL,plus=False):
    """pieces (y1,y2,val) of l_{x1} on R minus K (also over N, to be cut later). far: list of (p,q,beta)"""
    if plus: sR,sL,uL,uR=2/3,1/3,2/3,1/3
    else: sR,sL,uL,uR=1.0,.5-x1,1.0,.5+x1
    qR=max([q for p,q,b in farR],default=0); qL=max([q for p,q,b in farL],default=0)
    KR=mirrors(.5-x1,qR) if farR else []; KL=mirrors(.5+x1,qL) if farL else []
    eR=closure(farR,KR); eL=closure(farL,KL)
    R=[(p,q,b) for p,q,b in farR]+eR+[(0,q-sR,b) for p,q,b in farR if q>sR]+[(0,q-sL,b) for p,q,b in farL if q>sL]
    Lf=[(p,q,b) for p,q,b in farL]+eL+[(0,q-uL,b) for p,q,b in farL if q>uL]+[(0,q-uR,b) for p,q,b in farR if q>uR]
    def flat(P):
        c=sorted(set([z for p in P for z in p[:2]])); o=[]
        for u,v in zip(c[:-1],c[1:]):
            m=(u+v)/2; val=max([p[2] for p in P if p[0]<=m<=p[1]],default=0)
            if val>0 and v-u>1e-12: o.append((u,v,val))
        return o
    return flat(R),flat(Lf)
def cut(pieces,T0):
    out=[]
    for y1,y2,v in pieces:
        seg=[(y1,y2)]
        for a,b in T0:
            new=[]
            for u,w in seg:
                if w<=a or u>=b: new.append((u,w))
                else:
                    if u<a: new.append((u,a))
                    if w>b: new.append((b,w))
            seg=new
        out+=[(u,w,v) for u,w in seg if w-u>1e-12]
    return out
def bound(x1,N,farR,farL,plus=False,uT0=None):
    """bound of (a) at x1, or of (c) (plus=True, x1=1/6). N: list of intervals"""
    T0=sorted([(-.5,.5)]+N); R,L=weight(x1,farR,farL,plus); P=cut([(.5+u,.5+v,b) for u,v,b in R]+[(-.5-v,-.5-u,b) for u,v,b in L],T0)
    from ucheck import uvals
    return uvals(T0,[x1])[0],expect(T0,P,[x1])[0],P
if __name__=="__main__":
    print('exit law check (all outside):',expect([(-.5,.5),(.6,.8)],[(-np.inf,-.5,1.0),(.5,.6,1.0),(.8,np.inf,1.0)],[0.0,.3,.7]))
    # Remark 4(2): small component at distance q: factor
    for q in (.5,1,1.5,2,3,5): print(q,round(bound(0.0,[],[(q-1e-6,q,1.0)],[])[1],3),end=' | ')
    print(); print(bound(0.0,[(.55,.7)],[(.8,1.1,.3)],[(.4,.6,.2)]))
