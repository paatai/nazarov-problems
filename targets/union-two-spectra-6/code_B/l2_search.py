# Curated by Paata Ivanisvili
# L2 form: s(N) = sup ||Re g||^2, g=(1/N) sum_i psi_i conj(phi_i), phi_i in L^2_{V}, psi_i in L^2_{U} orthonormal, V,U disjoint B_2-sets in Z/M (M large: Z).
# Alternating maximisation (w = Re g normalised, U = top N singular vectors of (w^(u-v))) + greedy growth/pruning of the sets. Lower bounds only.
import numpy as np, sys, time
def diffs(S):
    d=set()
    for i in S:
        for j in S:
            if i!=j: d.add(i-j)
    return d
def ok(S,n,D):
    new=set()
    for s in S:
        x=n-s
        if x==0 or x in D or -x in D or x in new or -x in new: return False
        new.add(x)
    return True
def opt(V,U,w,N,it):
    val=0; V=np.array(V);U=np.array(U); K=(U[:,None]-V[None,:])%M
    for _ in range(it):
        S=w[K]; a,sv,bh=np.linalg.svd(S,full_matrices=False); k=min(N,len(sv))
        C=(a[:,:k] @ bh[:k])/N
        g=np.zeros(M,complex); np.add.at(g,K.ravel(),C.ravel())
        r=(g+np.conj(np.roll(g[::-1],1)))/2; new=np.sum(np.abs(r)**2)
        w=r/np.sqrt(new)
        if new<=val+1e-7: break
        val=new
    return val,w,a[:,:k],bh[:k]
def run(N,steps,L,rng):
    V=[0];U=[int(rng.integers(1,L//4+2))]
    for S,T in ((V,U),(U,V)):
        while len(S)<max(2,N):
            n=int(rng.integers(-L,L+1))
            if n not in T and n not in S and ok(S,n,diffs(S)): S.append(n)
    w=np.zeros(M,complex)
    for k in rng.integers(1,L,size=3): c=rng.normal()+1j*rng.normal(); w[k%M]+=c; w[-k%M]+=np.conj(c)
    for u in U:
        for v in V: c=rng.normal()+1j*rng.normal(); w[(u-v)%M]+=c; w[(v-u)%M]+=np.conj(c)
    w/=np.linalg.norm(w); val,w,a,bh=opt(V,U,w,N,40); best=val; 
    rngF=np.concatenate([np.arange(0,L+1),np.arange(M-L,M)])
    wf=np.fft.fft(w)
    for st in range(steps):
        wf=np.fft.fft(w); gu=np.zeros(M);gv=np.zeros(M)
        for i in range(a.shape[1]):
            f=np.zeros(M,complex); f[np.array(V)%M]=np.conj(bh[i]); gu+=np.abs(np.fft.ifft(np.fft.fft(f)*wf))**2
            f=np.zeros(M,complex); f[np.array(U)%M]=a[:,i]; gv+=np.abs(np.fft.ifft(np.fft.fft(f)*wf))**2
        c=[(gu[k],0,int(k) if k<M//2 else int(k)-M) for k in rngF]+[(gv[k],1,int(k) if k<M//2 else int(k)-M) for k in rngF]; c.sort(reverse=True)
        DV,DU=diffs(V),diffs(U); done=False
        for g,s,n in c[:300]:
            if n in V or n in U: continue
            if rng.random()<.15: continue
            if s==0 and ok(U,n,DU): U.append(n);done=True;break
            if s==1 and ok(V,n,DV): V.append(n);done=True;break
        if not done: break
        val,w,a,bh=opt(V,U,w,N,12)
        if st%6==5:            # prune light elements
            pu=np.sum(np.abs(a)**2,1); pv=np.sum(np.abs(bh)**2,0); th=0.02
            U2=[u for u,p in zip(U,pu) if p>th]; V2=[v for v,p in zip(V,pv) if p>th]
            if len(U2)>=N and len(V2)>=N: U,V=U2,V2; val,w,a,bh=opt(V,U,w,N,12)
        best=max(best,val)
    val,w,a,bh=opt(V,U,w,N,60); return max(best,val),V,U
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2]); Ns=[int(x) for x in sys.argv[3].split(',')]; L=int(sys.argv[4]); M=int(sys.argv[5]); steps=int(sys.argv[6])
    rng=np.random.default_rng(seed)
    for N in Ns:
        t=time.time(); b=0;c=0
        while time.time()-t<T: 
            r=run(N,steps+2*N,L,rng); c+=1
            if r[0]>b: b=r[0]; s=r
        print('N=%d s(N)>=%.4f  |V|=%d |U|=%d runs %d'%(N,b,len(s[1]),len(s[2]),c), sorted(s[1])[:14],sorted(s[2])[:14],flush=True)
