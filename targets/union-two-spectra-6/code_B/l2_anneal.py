# Curated by Paata Ivanisvili
# Longer search for s(N): keep the best system, repeat: perturb w, remove a few elements, regrow greedily, re-optimise. Lower bounds only.
import numpy as np, sys, time
import l2_search as Q
from l2_search import diffs, ok, opt
N=int(sys.argv[1]); T=float(sys.argv[2]); L=int(sys.argv[3]); M=int(sys.argv[4]); seed=int(sys.argv[5]); nmax=int(sys.argv[6]); Q.M=M
rng=np.random.default_rng(seed); rngF=np.concatenate([np.arange(0,L+1),np.arange(M-L,M)])
def gains(V,U,w,a,bh):
    wf=np.fft.fft(w); f=np.zeros((a.shape[1],M),complex); f[:,np.array(V)%M]=np.conj(bh); gu=(np.abs(np.fft.ifft(np.fft.fft(f,axis=1)*wf,axis=1))**2).sum(0)
    f=np.zeros((a.shape[1],M),complex); f[:,np.array(U)%M]=a.T; gv=(np.abs(np.fft.ifft(np.fft.fft(f,axis=1)*wf,axis=1))**2).sum(0); return gu,gv
def grow(V,U,w,a,bh,val,steps):
    for st in range(steps):
        if len(V)+len(U)>=nmax: break
        gu,gv=gains(V,U,w,a,bh); s=lambda k:int(k) if k<M//2 else int(k)-M
        o=np.argsort(-np.concatenate([gu[rngF],gv[rngF]]))[:250]; DV,DU=diffs(V),diffs(U); done=False
        for t in o:
            if rng.random()<.2: continue
            n=s(rngF[t%len(rngF)]); 
            if n in V or n in U: continue
            if t<len(rngF):
                if ok(U,n,DU): U.append(n);done=True;break
            elif ok(V,n,DV): V.append(n);done=True;break
        if not done: break
        val,w,a,bh=opt(V,U,w,N,6)
    return V,U,w,a,bh,val
t0=time.time(); best=0
while time.time()-t0<T:
    if best==0 or rng.random()<.1:
        val,V,U=Q.run(N,10,L,rng); w=np.zeros(M,complex)
        for u in U:
            for v in V: c=rng.normal()+1j*rng.normal(); w[(u-v)%M]+=c; w[(v-u)%M]+=np.conj(c)
        w/=np.linalg.norm(w); val,w,a,bh=opt(V,U,w,N,60)
    else: V,U,w,a,bh=[list(BV),list(BU),Bw.copy(),Ba,Bb]
    r=int(rng.integers(1,6))
    for _ in range(r):
        S=V if rng.random()<.5 else U
        if len(S)>N+1: S.pop(int(rng.integers(len(S))))
    z=rng.normal(size=M)+1j*rng.normal(size=M); z*=np.abs(w); z=(z+np.conj(np.roll(z[::-1],1)))/2; w=w+rng.choice([0,.3,.8])*z; w/=np.linalg.norm(w)
    val,w,a,bh=opt(V,U,w,N,15); V,U,w,a,bh,val=grow(V,U,w,a,bh,val,r+int(rng.integers(1,8))); val,w,a,bh=opt(V,U,w,N,60)
    if val>best+1e-6 or best==0: best=val; BV,BU,Bw,Ba,Bb=list(V),list(U),w.copy(),a,bh
print('N=%d s>=%.4f  (s-1/2)*N=%.3f |V|=%d |U|=%d t=%.0f'%(N,best,(best-.5)*N,len(BV),len(BU),time.time()-t0),sorted(BV),sorted(BU),flush=True)
