# Curated by Paata Ivanisvili
"""Exact test of (1.2) for the operation # of Theorem 1.3 in dimension one: K=(0,1), B = finite union of closed intervals, A = K minus B.

Condition (5.1) at x: nu(B n [y,x)) + nu([x,z])^delta <= 1 for ALL y<=x<=z in K and ALL log-concave nu on [y,z], and the mirror image.
Reductions, proved in AUDIT_paper_2.md (there is no grid in the condition):
 1. localization: only log-affine nu = c e^{sr} on segments [y,z] containing x;
 2. for fixed s,y the left side is G(t)=rho(1-t)+t^delta with t=nu([x,z]); G is concave, G(0)<=1, G(1)=1. So G(t0)<=1 implies G<=1 on [0,t0],
    and the worst z is the end point 1;
 3. for fixed s and z=1 the worst y is the left end c_i of a component [c_i,d_i] of B.
So a point x of a component (p,q) of A satisfies the left condition iff x >= x_i(s) for all i with c_i<p and all real s, where
    int_{x_i(s)}^1 e^{sr}dr = (g M^{delta-1})^{1/delta},  M = int_{c_i}^1 e^{sr}dr,  g = int_{A n (c_i,1)', } e^{sr}dr  (A-part of (c_i,p) plus all of (p,1)),
and x_i(s) -> min(1, c_i+(d_i-c_i)/delta) as s -> -infinity. Hence A^# n (p,q) is one interval. The supremum over s of the explicit smooth
function x_i(s) is computed by zooming into every local maximum (log domain, no overflow)."""
import numpy as np, math, sys
S0=np.concatenate([-np.logspace(5,-4,500),[0.],np.logspace(-4,5,400)])
def logI(a,b,s,ref):                          # log of int_a^b e^{s(r-ref)} dr, array s, no overflow
    L=b-a; t=np.abs(s)*L; top=np.where(s<0,a,b)
    return s*(top-ref)+math.log(L)+np.where(t<1e-5,-t/2,np.log(-np.expm1(-np.maximum(t,1e-300))/np.maximum(t,1e-300)))
def xi(s,i,B,k,delta):
    c=B[i][0]; s=np.asarray(s,float); ref=np.where(s<0,c,1.); lM=logI(c,1.,s,ref); g=None; e=B[i][1]
    for j in range(i+1,k+1):
        f=B[j][0] if j<k else 1.
        if f>e: t=logI(e,f,s,ref); g=t if g is None else np.logaddexp(g,t)
        if j<k: e=B[j][1]
    lm=(g+(delta-1)*lM)/delta; a=np.abs(s); la=np.log(np.maximum(a,1e-300))
    neg=c+np.logaddexp(la+lm,s*(1-c))/np.where(s<0,s,-1.); pos=1+np.log1p(-np.minimum(a*np.exp(lm),1-1e-16))/np.where(s>0,s,1.)
    return np.where(a<1e-9,1-np.exp(lm),np.where(s<0,neg,pos))
def supmax(f,S=S0,levels=6):                  # sup of a smooth function of s: zoom into every local maximum
    v=f(S); best=v.max(); arg=S[v.argmax()]
    J=[j for j in range(1,len(S)-1) if v[j]>=v[j-1] and v[j]>=v[j+1] and v[j]>best-1e-2]
    for j in J:
        a,b=S[j-1],S[j+1]
        for _ in range(levels):
            T=np.linspace(a,b,41); w=f(T); m=int(w.argmax())
            if w[m]>best: best=w[m]; arg=T[m]
            a,b=T[max(m-1,0)],T[min(m+1,40)]
    return best,arg
def left_threshold(B,k,p,delta):
    x=p; info=None
    for i in range(k):
        c,d=B[i]; y=min(1.,c+(d-c)/delta)
        if y>x: x=y; info=(i,-math.inf)
        y,s=supmax(lambda s:xi(s,i,B,k,delta))
        if y>x: x=y; info=(i,s)
    return x,info
def core(B,delta):
    m=len(B); Bm=[(1-d,1-c) for c,d in reversed(B)]; out=[]
    for k in range(m+1):
        p=B[k-1][1] if k else 0.; q=B[k][0] if k<m else 1.
        if q<=p: continue
        a=left_threshold(B,k,p,delta)[0]; b=1-left_threshold(Bm,m-k,1-q,delta)[0]
        if min(b,q)>max(a,p): out.append((max(a,p),min(b,q)))
    return out
def mass(L,s):                                # normalized e^{sr}-measure of a union of intervals, array s
    s=np.asarray(s,float); ref=np.where(s<0,0.,1.); t=logI(0.,1.,s,ref); return sum((np.exp(logI(a,b,s,ref)-t) for a,b in L if b>a),np.zeros_like(s))
def gaps(B):
    e=0.; out=[]
    for c,d in B:
        if c>e: out.append((e,c))
        e=d
    if e<1: out.append((e,1.))
    return out
def quotient(B,delta):                        # minimum over all log-affine mu on K of mu(A)/mu(A^#)^delta
    C=core(B,delta)
    if not C: return math.inf,0.,C
    A=gaps(B); q,s=supmax(lambda s:-(mass(A,s)/np.maximum(mass(C,s),1e-300)**delta),S=S0[(np.abs(S0)<2e3)]); return -q,s,C
def brute_check(B,delta,rng,n=4000):          # points of the computed core against random log-concave nu (concave piecewise linear log-density)
    C=core(B,delta); worst=-9.; R=np.linspace(0,1,2001); mid=(R[1:]+R[:-1])/2
    for _ in range(n):
        a,b=C[rng.integers(len(C))]; x=a+(b-a)*rng.choice([1e-6,1-1e-6,rng.random()]); y=x*(rng.random() if rng.random()<.6 else 0.); z=x+(1-x)*(rng.random() if rng.random()<.6 else 1.)
        if rng.random()<.5: y=min([c for c,d in B if c<x],default=y,key=lambda c:rng.random())
        grid=y+(z-y)*R; mids=(grid[1:]+grid[:-1])/2; V=np.zeros_like(mids)
        for _ in range(rng.integers(1,4)): V=np.minimum(V,-rng.normal()*10**rng.uniform(-1,2)*(mids-rng.uniform(y,z)))
        w=np.exp(V-V.max()); inB=lambda lo,hi:sum(np.clip(np.minimum(grid[1:],min(d,hi))-np.maximum(grid[:-1],max(c,lo)),0,None) for c,d in B)
        h=(z-y)/2000; tot=(w*h).sum(); L=np.clip(np.minimum(grid[1:],x)-grid[:-1],0,h)
        r=(w*(h-L)).sum()/tot; worst=max(worst,(w*inB(y,x)).sum()/tot+r**delta-1,(w*inB(x,z)).sum()/tot+max(1-r,0.)**delta-1)
    return worst
def rand_set(rng):
    m=rng.integers(1,6); pts=np.sort(rng.random(2*m)); sh=10**rng.uniform(-2.5,0); B=[[pts[2*i],pts[2*i]+sh*(pts[2*i+1]-pts[2*i])] for i in range(m)]
    if rng.random()<.5: B[0][0]=0.
    if rng.random()<.3: B[-1][1]=1.
    return [tuple(b) for b in B]
if __name__=='__main__':
    seed,N=int(sys.argv[1]),int(sys.argv[2]); rng=np.random.default_rng(seed); lo=math.inf; cnt=0; larger=0
    for _ in range(N):
        B=rand_set(rng); delta=rng.uniform(.05,.95); q,s,C=quotient(B,delta)
        if C: cnt+=1
        if q<lo: lo=q; best=(delta,s,B,C)
    print(f'A. {N} random sets, {cnt} with nonempty core: smallest quotient {lo:.10f}; delta={best[0]:.3f}, s={best[1]:.3f}, B={[(round(a,4),round(b,4)) for a,b in best[2]]}, core={[(round(a,4),round(b,4)) for a,b in best[3]]}')
    w=-9.
    for _ in range(25):
        B=rand_set(rng); delta=rng.uniform(.1,.9)
        if core(B,delta): w=max(w,brute_check(B,delta,rng,400))
    print(f'B. brute force: largest left side of (5.1) minus 1 at points of the computed cores, random log-concave measures: {w:.2e}')
