# Curated by Paata Ivanisvili
"""Exact test of (1.2) for the operation # of Theorem 1.3 in dimension one: K=(0,1), B = finite union of closed intervals, A = K minus B.

Condition (5.1) at x: nu(B n [y,x)) + nu([x,z])^delta <= 1 for ALL y<=x<=z in K and ALL log-concave nu on [y,z], and the mirror image.
Reductions, proved in AUDIT_paper_2.md (there is no grid in the condition):
 1. localization: only log-affine nu = c e^{sr} on segments [y,z] containing x;
 2. for fixed s,y the left side is G(t)=rho(1-t)+t^delta with t=nu([x,z]); G is concave, G(0)<=1, G(1)=1. So G(t0)<=1 implies G<=1 on [0,t0],
    and the worst z is the end point 1;
 3. for fixed s and z=1 the worst y is the left end c_i of a component [c_i,d_i] of B.
So a point x of a component (p,q) of A satisfies the left condition iff x >= x_i(s) for all i with c_i<p and all real s, where
    int_{x_i(s)}^1 e^{sr}dr = (g M^{delta-1})^{1/delta},  M = int_{c_i}^1 e^{sr}dr,  g = int e^{sr}dr over the A-part of (c_i,p) and over (p,1),
and x_i(s) -> min(1, c_i+(d_i-c_i)/delta) as s -> -infinity. Hence A^# n (p,q) is one interval. The supremum over s of the explicit smooth
function x_i(s) is computed by zooming into every local maximum (log domain, no overflow).
V0, V1 check the thresholds in both directions (a first version of xi gave cores that were too small, which the one-sided check V2 cannot detect)."""
import numpy as np, mpmath as mp, math, sys
S0=np.concatenate([-np.logspace(5,-4,300),[0.],np.logspace(-4,5,240)])
def logI(a,b,s,ref):                          # log of int_a^b e^{s(r-ref)} dr, array s, no overflow
    L=b-a; t=np.abs(s)*L; top=np.where(s<0,a,b)
    return s*(top-ref)+math.log(L)+np.where(t<1e-5,-t/2,np.log(-np.expm1(-np.maximum(t,1e-300))/np.maximum(t,1e-300)))
def xi(s,i,B,k,delta):                        # threshold x_i(s), vectorized in s; no cancellation in either regime
    c=B[i][0]; s=np.asarray(s,float); out=np.empty_like(s); N=s<-1e-7; P=s>1e-7; Z=~(N|P)
    if N.any():                               # s<0: e^{s(x-c)} = |s| m + e^{s(1-c)}, m = (g M^{delta-1})^{1/delta}, g = sum over the gaps
        t=s[N]; lM=logI(c,1.,t,c); g=None; e=B[i][1]
        for j in range(i+1,k+1):
            f=B[j][0] if j<k else 1.
            if f>e: u=logI(e,f,t,c); g=u if g is None else np.logaddexp(g,u)
            if j<k: e=B[j][1]
        out[N]=c+np.logaddexp(np.log(-t)+(g+(delta-1)*lM)/delta,t*(1-c))/t
    if P.any():                               # s>0: e^{s(x-1)} = 1 - s m, s M = 1-E, s g = 1-E-b, E = e^{-s(1-c)}, b = s * mass of B
        t=s[P]; lE=-t*(1-c); lb=None
        for j in range(i,k):
            cc,d=B[j]
            if d>cc: u=-t*(1-d)+np.log(-np.expm1(-t*(d-cc))); lb=u if lb is None else np.logaddexp(lb,u)
        T=np.logaddexp(lE,lb); small=T<-18
        with np.errstate(all='ignore'):
            v=np.log(-np.expm1((np.log(-np.expm1(np.minimum(T,-1e-300)))-(1-delta)*np.log(-np.expm1(lE)))/delta))
        out[P]=1+np.where(small,np.logaddexp(lb-math.log(delta),lE),v)/t
    if Z.any(): b=sum(B[j][1]-B[j][0] for j in range(i,k)); out[Z]=1-((1-c-b)*(1-c)**(delta-1))**(1/delta)
    return out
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
def lmass(L,s):                               # log of the normalized e^{sr}-measure of a union of intervals, array s
    s=np.asarray(s,float); ref=np.where(s<0,0.,1.); g=None
    for a,b in L:
        if b>a: t=logI(a,b,s,ref); g=t if g is None else np.logaddexp(g,t)
    return g-logI(0.,1.,s,ref)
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
    A=gaps(B); q,s=supmax(lambda s:delta*lmass(C,s)-lmass(A,s)); return math.exp(-q),s,C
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
def mass_mp(s,a,b): return (mp.exp(s*(b-1))-mp.exp(s*(a-1)))/s if s!=0 else b-a
def digits(s,delta): mp.mp.dps=60+int(abs(float(s))/delta)      # e^{-|s|/delta} must be resolved
def xi_check(B,delta,rng,n=6):               # thresholds xi against the definition nu(B n [c_i,x)) + nu([x,1])^delta = 1, solved for x in high precision
    w=0.; cnt=0
    for BB in (B,[(1-d,1-c) for c,d in reversed(B)]):
        for k in range(1,len(BB)+1):
            if (BB[k][0] if k<len(BB) else 1.)<=BB[k-1][1]: continue
            for i in range(k):
                for _ in range(n):
                    s=float(rng.choice([-1,1])*10**rng.uniform(-3,3)); digits(s,delta); S=mp.mpf(s); c=mp.mpf(BB[i][0]); M=mass_mp(S,c,mp.mpf(1))
                    b=sum(mass_mp(S,mp.mpf(a),mp.mpf(e)) for a,e in BB[i:k]); r=mp.power(1-b/M,1/mp.mpf(delta))*M
                    w=max(w,abs(float(1+mp.log(1-S*r)/S)-float(xi(np.array([s]),i,BB,k,delta)[0]))); cnt+=1
    return cnt,w
def sharpness_check(B,delta):                 # maximality of the computed core: just below a threshold (5.1) fails for the reported pair (c_i,s), just above that instance holds
    bad=0; n=0
    for BB in (B,[(1-d,1-c) for c,d in reversed(B)]):
        for k in range(1,len(BB)+1):
            p=BB[k-1][1]; q=BB[k][0] if k<len(BB) else 1.
            if q<=p: continue
            x,info=left_threshold(BB,k,p,delta)
            if info is None or x>=q: continue
            i,s=info; s=max(s,-4000.); digits(s,delta); S=mp.mpf(s); c=mp.mpf(BB[i][0]); M=mass_mp(S,c,mp.mpf(1)); b=sum(mass_mp(S,mp.mpf(a),mp.mpf(e)) for a,e in BB[i:k])
            for sign in (-1,1):
                y=mp.mpf(x)+sign*mp.mpf((x-p)*1e-3); lhs=b/M+mp.power(mass_mp(S,y,mp.mpf(1))/M,mp.mpf(delta)); n+=1
                bad+=(lhs<=1) if sign<0 else (lhs>1)
    return n,bad
def rand_set(rng):
    m=rng.integers(1,6); pts=np.sort(rng.random(2*m)); sh=10**rng.uniform(-2.5,0); B=[[pts[2*i],pts[2*i]+sh*(pts[2*i+1]-pts[2*i])] for i in range(m)]
    if rng.random()<.5: B[0][0]=0.
    if rng.random()<.3: B[-1][1]=1.
    return [tuple(b) for b in B]
def grid_core(B,delta,h,Sg):                 # the condition only on a grid: x,y,z in h*Z and finitely many s (what a naive test does)
    n=round(1/h); G=np.arange(n+1)/n; ok=[]
    cumB=lambda s,x:sum(np.exp(np.minimum(logI(c,min(d,x),s,1. if s>0 else 0.),700)) if min(d,x)>c else 0. for c,d in B)
    T=[(s,np.array([cumB(s,x) for x in G]),np.array([0.]+[float(np.exp(logI(0.,x,s,1. if s>0 else 0.))) for x in G[1:]])) for s in Sg]
    for k in range(1,n):
        x=G[k]
        if any(c<=x<=d for c,d in B): ok.append(False); continue
        good=True
        for s,b,F in T:
            M=F[k+1:][None,:]-F[:k][:,None]; l=(b[k]-b[:k])[:,None]/M+((F[k+1:][None,:]-F[k])/M)**delta
            r=(b[k+1:][None,:]-b[k])/M+((F[k]-F[:k])[:,None]/M)**delta
            if l.max()>1+1e-12 or r.max()>1+1e-12: good=False; break
        ok.append(good)
    return [(G[k]-h/2,G[k]+h/2) for k in range(1,n) if ok[k-1]]
def fmt(L): return [(round(float(a),4),round(float(b),4)) for a,b in L]
def search(rng,m,delta,left0,right0,it=220): # minimize the quotient over sets with m components
    enc=lambda B:np.array([math.log(max(L,1e-9)) for L in np.diff([0.]+[t for b in B for t in b]+[1.])])
    def dec(v):
        w=np.exp(v-v.max()); 
        if left0: w[0]=0.
        if right0: w[-1]=0.
        e=np.cumsum(w/w.sum())[:-1]; return [(float(e[2*i]),float(min(e[2*i+1],1.))) for i in range(m)]
    best=math.inf
    for _ in range(30):
        v=rng.normal(size=2*m+1)*1.5; v[1::2]-=rng.uniform(0,5); q,s,C=quotient(dec(v),delta)
        if q<best: best,bv=q,v
    if best==math.inf: return best,None
    step=1.
    for _ in range(it):
        v=bv+step*rng.normal(size=2*m+1)*(rng.random(2*m+1)<.6); q,s,C=quotient(dec(v),delta)
        if q<best: best,bv=q,v; step=min(step*1.3,2.)
        else: step=max(step*.93,1e-7)
    q,s,C=quotient(dec(bv),delta); return q,(s,dec(bv),C)
if __name__=='__main__':                     # usage: exact_sharp.py seed N runs   (N random sets; runs of the minimizing search)
    seed,N,runs=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); rng=np.random.default_rng(seed)
    if N:
        n=bad=cx=0; w=-9.; wx=0.
        for _ in range(40):
            B=rand_set(rng); delta=rng.uniform(.1,.9); a,b=sharpness_check(B,delta); n+=a; bad+=b; a,b=xi_check(B,delta,rng); cx+=a; wx=max(wx,b)
            if core(B,delta): w=max(w,brute_check(B,delta,rng,150))
        print(f'V0. thresholds x_i(s) against the definition in high precision, |s| from 1e-3 to 1e3: {cx} tests, largest error {wx:.1e}',flush=True)
        print(f'V1. computed thresholds, high precision: (5.1) fails just below and the extremal instance holds just above: {n} tests, {bad} wrong',flush=True)
        print(f'V2. random log-concave measures at points of the computed cores: largest left side of (5.1) minus 1 = {w:.1e}',flush=True)
        lo=math.inf; cnt=0
        for _ in range(N):
            B=rand_set(rng); delta=rng.uniform(.05,.95); q,s,C=quotient(B,delta); cnt+=bool(C)
            if q<lo: lo=q; best=(delta,s,B,C)
        print(f'A. {N} random sets, {cnt} with nonempty core: smallest quotient mu(A)/mu(A#)^delta over all log-affine mu: {lo:.10f}; delta={best[0]:.3f}, s={best[1]:.3f}, B={fmt(best[2])}, core={fmt(best[3])}',flush=True)
    lo=math.inf
    for r in range(runs):
        m=int(rng.integers(1,5)); delta=float(rng.uniform(.1,.9)); q,info=search(rng,m,delta,rng.random()<.5,rng.random()<.3)
        if q<lo: lo=q; best=(m,delta,info)
    if runs: m,delta,(s,B,C)=best; print(f'C. minimizing search, {runs} runs: smallest quotient {lo:.10f}; delta={delta:.3f}, s={s:.4f}, B={fmt(B)}, core={fmt(C)}')
