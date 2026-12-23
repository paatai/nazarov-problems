# Second, independent implementation (reader B) in numpy: no directed rounding, instead every upper bound is
# multiplied by 1+1e-12 and every lower bound by 1-1e-12 per step (the accumulated relative rounding error of one step is < 1e-13).
import numpy as np, re, sys, math, time
UP=1+1e-12; DN=1-1e-12
E=[(i,j) for i in(-1,0,1) for j in(-1,0,1)]
def law(z,anti,half,diag): return np.array([z if (i==0 and j==0) else half if (i==0 or j==0) else diag if i==j else anti for i,j in E])
ORIG=law(1/4,1/16,1/8,1/16)
def shift(u,lag): return np.array([ (3*i+(j-i)*u) if lag else (3*j+(i-j)*u) for i,j in E])
def srange(a,b,lag): s=shift(a,lag); t=shift(b,lag); return np.minimum(s,t),np.maximum(s,t)
def val(g,y):   # piecewise linear on [-1,1], len(g)=2n+1
    n=(len(g)-1)//2; z=(y+1)*n; k=np.clip(np.floor(z).astype(np.int64),0,2*n-1); fr=z-k; return (1-fr)*g[k]+fr*g[k+1]
def rmin(g,lo,hi):
    n=(len(g)-1)//2; m=np.minimum(val(g,lo),val(g,hi)); a=np.floor((lo+1)*n).astype(np.int64)+1; b=np.ceil((hi+1)*n).astype(np.int64)-1
    for t in range(int((b-a).max())+1): idx=np.minimum(a+t,2*n); m=np.where(a+t<=b,np.minimum(m,g[idx]),m)
    return m
def rmax(g,lo,hi):
    n=(len(g)-1)//2; lo=np.maximum(lo,-1.0); hi=np.minimum(hi,1.0); m=np.maximum(val(g,lo),val(g,hi)); a=np.floor((lo+1)*n).astype(np.int64)+1; b=np.ceil((hi+1)*n).astype(np.int64)-1
    for t in range(int((b-a).max())+1): idx=np.minimum(np.maximum(a+t,0),2*n); m=np.where(a+t<=b,np.maximum(m,g[idx]),m)
    return m
def iterate(g,p,s,closed):
    n=(len(g)-1)//2; x=np.arange(-n,n+1)/n; out=np.zeros_like(g)
    for pe,se in zip(p,s):
        y=4*x+se; ok=(np.abs(y)<=1) if closed else (np.abs(y)<1); out[ok]+=4*pe*val(g,y[ok])
    if not closed: out[0]=out[-1]=0
    return (out+out[::-1])/2
def ratio_inverse(g,p,sa,sb,Nx,qn,qd):          # upper bound of g/Lg on the cells of [-1,1], g(+-1)=0
    n=(len(g)-1)//2; i=np.arange(0,Nx); xa=i/Nx; xb=(i+1)/Nx; core=i<(Nx//qd)*qn; den=np.zeros(Nx)
    for pe,a,b in zip(p,sa,sb):
        lo=4*xa+a; hi=4*xb+b; ok=core&(lo>-1)&(hi<1)
        if ok.any(): den[ok]+=4*pe*rmin(g,lo[ok],hi[ok])
    R=np.empty(Nx); num=np.maximum(val(g,xa),val(g,xb)); assert (den[core]>0).all(); R[core]=num[core]/(den[core]*DN)*UP
    out=np.where(~core)[0]; pext=p[0]
    def q(k):
        r=np.full(len(k),1/(16*pext)); w=k<Nx; r[w]=val(g,k[w]/Nx)/(4*pext*val(g,4*(k[w]/Nx)-3)*DN); return r*UP
    R[out]=np.maximum(q(out),q(out+1)); return np.concatenate([R[::-1],R])
def ratio_direct(g,p,sa,sb,Nx):                # upper bound of Lg/g on cells, g>0 on [-1,1]
    i=np.arange(0,Nx); xa=i/Nx; xb=(i+1)/Nx; num=np.zeros(Nx)
    for pe,a,b in zip(p,sa,sb):
        lo=4*xa+a; hi=4*xb+b; ok=(hi>=-1)&(lo<=1)
        if ok.any(): num[ok]+=4*pe*rmax(g,lo[ok],hi[ok])
    S=num*UP/(rmin(g,xa,xb)*DN); return np.concatenate([S[::-1],S])
def dualrate(M,kap,p,sa,sb,m,n):
    N=len(M); Nx=N//2; P=M**kap*(1+1e-11); i=np.arange(N); ya=-1+i/Nx; yb=ya+1/Nx; idx=[]
    for a,b in zip(sa,sb):
        lo=(ya-b)/4; hi=(yb-a)/4; u=np.floor((lo+1)*Nx).astype(np.int64); w=np.ceil((hi+1)*Nx).astype(np.int64)-1; assert u.min()>=0 and w.max()<N; idx.append((u,w,int((w-u).max())))
    b=np.ones(N); 
    for it in range(1,m+n+1):
        A=b*P; t=np.zeros(N)
        for pe,(u,w,K) in zip(p,idx):
            q=A[u].copy()
            for r in range(1,K+1): q=np.maximum(q,A[np.minimum(u+r,w)])
            t+=pe*q
        b=t*UP
        if it==m: b=b/b.max(); b0=b.copy()
    return math.log((b/b0).max())/n+1e-10
def tent(n): return 1-np.abs(np.arange(-n,n+1))/n
def itest(ua,ub,q,k,Ng,Nx,m,n):
    s=shift((ua+ub)/2,0); g=tent(Ng)
    for _ in range(k): g=iterate(g,ORIG,s,False)
    sa,sb=srange(ua,ub,0); return dualrate(ratio_inverse(g,ORIG,sa,sb,Nx,3,4),q+1,ORIG,sa,sb,m,n)
def ptest(pa,pb,lag,T,r,k,Ng,Nx,m,n):
    s=shift((pa+pb)/2,lag); g=np.ones(2*Ng+1)
    for _ in range(k): g=iterate(g,T,s,True)
    sa,sb=srange(pa,pb,lag); return dualrate(ratio_direct(g,T,sa,sb,Nx),r-1,T,sa,sb,m,n)
def growth(pa,pb,lag,A,Nx,m,n):
    sa,sb=srange(pa,pb,lag); N=2*Nx; i=np.arange(N); xa=-1+i/Nx; xb=xa+1/Nx; lowidx=[]; upidx=[]
    for pe,a,b in zip(A,sa,sb):
        lo=4*xa+a; hi=4*xb+b; u=np.floor((lo+1)*Nx).astype(np.int64); w=np.ceil((hi+1)*Nx).astype(np.int64)-1; K=int((w-u).max())
        lowidx.append((pe,np.where((lo>-1)&(hi<1))[0],u,w,K)); upidx.append((pe,np.where((lo<1)&(hi>-1))[0],np.maximum(u,0),np.minimum(w,N-1),K))
    def step(f,idx,op):
        g=np.zeros(N)
        for pe,c,u,w,K in idx:
            q=f[u[c]].copy()
            for r in range(1,K+1): q=op(q,f[np.minimum(u[c]+r,w[c])])
            g[c]+=4*pe*q
        return g
    d=1-np.maximum(np.abs(xa),np.abs(xb)); f=np.minimum(1,2*d); f[0]=f[-1]=0; sl=2.0; pext=A[0]
    for it in range(1,m+n+1):
        mm=min(f[-2],f[-3],f[-4]); g=step(f,lowidx,np.minimum)*DN; sl=min(16*pext*sl,4*pext*mm*Nx)*DN; g[0]=g[-1]=0; f=g
        if it==m: f0=f.copy(); s0=sl
    Km=min((f[1:-1]/f0[1:-1]).min(),sl/s0); f=np.ones(N)
    for it in range(1,m+n+1):
        f=step(f,upidx,np.maximum)*UP
        if it==m: f0=f.copy()
    Kp=(f/f0).max(); return max(0,-math.log(Km)/n)+1e-10,max(0,math.log(Kp)/n)+1e-10
def main():
    what=sys.argv[1]; t0=time.time()
    if what=="T1":
        worst=0; cnt=0; prev=None; tot=0
        for fn in sys.argv[2:]:
            L=[]
            for line in open(fn):
                w=re.match(r"ok (\S+) (\S+) l=(\d+) k=(\d+)",line)
                if w: L.append((float(w[1]),float(w[2]),int(w[3]),int(w[4])))
            L.sort(); assert all(L[i][1]==L[i+1][0] for i in range(len(L)-1)); print(fn,"covers exactly",L[0][0],L[-1][1],len(L),flush=True)
            for a,b,l,k in L:
                lx=min(max(l+1,10),17); lg=min({3:10,4:11,5:12}[k],lx-2); r=itest(a,b,2,k,2**lg,2**lx,40,10)
                if r>math.log(1.154): r=min(r,itest(a,b,2,k,2**lg,2**lx,50,10))
                if r>math.log(1.154): print("NOT CONFIRMED",a,b,l,k,math.exp(r),flush=True)
                worst=max(worst,r); cnt+=1; tot+=b-a
            print(fn,"done, worst rate",math.exp(worst),"count",cnt,"length",tot,"time",time.time()-t0,flush=True)
    else:
        w=int(what[1]); lag=1 if w==2 else 0; Q=3 if w==2 else 4
        A=law(1/12,1/8,1/8,1/12) if lag else law(1/12,1/12,1/8,1/8); T=A*A/ORIG; lt=-math.log(4*(A**2).sum()); worst=0; ivs=[tuple(map(float,x.split())) for x in open(sys.argv[2])]
        assert all(ivs[i][1]==ivs[i+1][0] for i in range(len(ivs)-1)); print("covers",ivs[0][0],ivs[-1][1],len(ivs),"log(1/tau0)",lt)
        for a,b in ivs:
            l=round(-math.log2(b-a)); lx=min(l+(3 if lag else 1),17); Nx=2**lx; Ng=2**min(12,lx-2)
            if lag: pa=(3-b)/(1+b)-2.0**-30; pb=(3-a)/(1+a)+2.0**-30; pa=math.floor(pa*2**30)/2**30; pb=math.ceil(pb*2**30)/2**30
            else: pa,pb=a,b
            tl,tu=growth(pa,pb,lag,A,Nx,20,30); lr=min(itest(a,b,Q,k,Ng,Nx,40,20) for k in(2,3,4)); ls=min(ptest(pa,pb,lag,T,Q,k,Ng,Nx,40,20) for k in(2,3,4))
            k0=1/(lt-2*(tl+tu)); M=(1+k0*(lr+ls+2*Q*tl))/Q; worst=max(worst,M); print("%.12f %.12f log rho %.5f log sig %.5f |log th| %.5f log th+ %.5f M %.5f"%(a,b,lr,ls,tl,tu,M),flush=True)
        print("window",w,"worst M",worst,"time",time.time()-t0)
main()
