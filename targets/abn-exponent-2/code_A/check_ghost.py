# Curated by Paata Ivanisvili
# Sanity check of Lemmas 3 and 5 of section_U.md on true extremal functions: f in L2(S), S = two intervals (|S| = 1, gap h), Sigma = 1-3 intervals.
# (a) |N_K| (|F|<=eps, T1+T2>2K) against |G|/(2h);  (b) the integrated inequality with weight: arg p~ increases at least as fast as Lambda w, tested as
#     int_N Lambda Z <= -2 pi h |N| + small, Z = T1+T2 (Lambda computed on a grid).
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
from virial import nodes, ker
def ft(x,w,f,xi):
    out=np.empty(len(xi),complex)
    for i in range(0,len(xi),4000): out[i:i+4000]=np.exp(-2j*np.pi*np.outer(xi[i:i+4000],x)) @ (w*f)
    return out
rng=np.random.default_rng(3)
for s2,h,T in [(.3,.25,8.),(.3,.1,8.),(.2,.25,9.),(.2,.06,8.),(.45,.25,9.),(.45,.05,8.)]:
    for N in (1,2,3):
        c=rng.uniform(.3,1,N); c*=T/c.sum(); g=rng.uniform(.3,2.5,N-1) if N>1 else []
        Sig=[];x0=0.
        for k in range(N): Sig.append((x0,x0+c[k])); x0+=c[k]+(g[k] if k<N-1 else 0)
        S=[(-(1-s2),0.),(h,h+s2)]; LL=30.; x,w=nodes(S,2.4*(LL+Sig[-1][1])+20,30); q=np.sqrt(w)   # resolve exp(-2 pi i x xi) for |xi| <= LL+|Sigma hull|
        K=q[:,None]*ker(x[:,None]-x[None,:],Sig)*q[None,:]; H=np.eye(len(x))-(K+K.conj().T)/2; lam,U=np.linalg.eigh(H); d=lam[0]; f=U[:,0]/q
        if d<1e-13: print("skip (precision)"); continue
        dx=.004; L=LL; xi=np.arange(-L,x0+L,dx); m1=x<h/2; F1=ft(x[m1],w[m1],f[m1],xi); F2=ft(x[~m1],w[~m1],f[~m1],xi); F=F1+F2; eps=np.sqrt(d)
        T1=np.maximum(np.log(np.abs(F1)/eps),0); T2=np.maximum(np.log(np.abs(F2)/eps),0); Z=T1+T2; G=np.abs(F)>eps
        mass=np.sum(np.abs(F[(xi<Sig[0][0])|(xi>Sig[-1][1])])**2)*dx/d; ok=G.sum()*dx<=T+1.01 and mass<=1.01
        # Lambda Z by FFT on the periodized grid
        k=np.fft.fftfreq(len(xi),dx); LZ=np.real(np.fft.ifft(np.fft.fft(Z)*2*np.pi*np.abs(k)))
        out=[]
        for K0 in (.4,.8,1.3):
            NK=(~G)&(Z>2*K0); n=NK.sum()*dx; out.append("K=%.1f: |N|=%.2f, int_N LZ/(2 pi h|N|)=%s"%(K0,n,"%.2f"%(LZ[NK].sum()*dx/(2*np.pi*h*n)) if n>.05 else "-"))
        print("s2 %.2f h %.2f |Sig|=%g N=%d A=%.2f |G|=%.2f |G|/(2h)=%.1f |"%(s2,h,T,N,-.5*np.log(d),G.sum()*dx,G.sum()*dx/(2*h)),"; ".join(out),"| max LZ/pi %.2f"%(np.quantile(LZ,.9999)/np.pi),"| guard |G|<=|Sig|+1:",ok,flush=True)
