# Curated by Paata Ivanisvili
# N054, audit of Theorem A (text 5A). Test case "hidden disc": the solution nu_N of target -6 (Theorem 3) with N = closed unit disc, gluing along a
# Cantor set of ratio 1/4 (levels 1..q folded, the charge 2^-q is still on N). Exact end map e(v) from the welding; tau = reflection in the centres.
# Compared with the ends e_n(v) of the lines of a polynomial with n random zeros (samples of nu, moved by about 0.3/n in a random direction).
import numpy as np
from random_zeros import lines
def cantor(ratios):
    keep=[(0.0,1.0)]; rem=[]
    for r in ratios:
        new=[]
        for (p,q) in keep:
            l=(q-p)*r; new+=[(p,p+l),(q-l,q)]; rem.append(((p+q)/2,(q-p)/2-l))
        keep=new
    return rem,keep
def weld(ratios,M,mN=6):
    rem,keep=cantor(ratios); cot=lambda s: 1/np.tan(np.pi*s); K=len(rem); d=np.arange(1,M+1)/M
    XL=np.array([[cot(c-h*t) for t in d] for c,h in rem]); XR=np.array([[cot(c+h*t) for t in d] for c,h in rem]); XC=np.array([cot(c) for c,h in rem])
    XN=np.array([[cot(p+(q-p)*(i+.5)/mN) for i in range(mN)] for p,q in keep]); Z=np.zeros((K,M),complex); done=np.zeros((K,M),bool)
    P=1j; dP=1.0+0j; XB=np.zeros(K); fin=np.zeros(K,bool)
    for k in np.argsort([-h for c,h in rem]):
        base=XC[k]
        for j in range(M):
            x2,x1=XL[k,j],XR[k,j]; a=(base-x1)/(x2-x1); g=lambda z: np.exp(a*np.log(z-x1)+(1-a)*np.log(z-x2))
            tip=abs(base-x1)**a*abs(base-x2)**(1-a)*np.exp(1j*np.pi*(1-a)); fr=lambda x: np.where(x>x2,1.0,-1.0)*np.abs(x-x1)**a*np.abs(x-x2)**(1-a)
            Z[done]=g(Z[done]); q=g(P); dP*=q*(a/(P-x1)+(1-a)/(P-x2)); P=q; Z[k,j]=tip; done[k,j]=True
            XN=fr(XN); XC=fr(XC); XL=fr(XL); XR=fr(XR); XB[fin]=fr(XB[fin]); base=0.0
        XB[k]=0.0; fin[k]=True
    disc=lambda w: (w-np.conj(P))/(w-P); kap=P.imag/dP                 # f_N(b) ~ kap*b at oo
    return np.hstack([disc(Z),disc(XB.astype(complex))[:,None]])/kap, disc(XN.astype(complex))/kap, rem, keep, abs(kap)
if __name__=="__main__":
    q=5; Z,XN,rem,keep,kap=weld([.25]*q,24); M=Z.shape[1]-1; rng=np.random.default_rng(7)
    def e_exact(s):                                                     # s = v/2pi in (0,1)
        out=np.full(len(s),np.nan+0j)
        for k,(c,h) in enumerate(rem):
            i=np.where(abs(s-c)<h)[0]; t=abs(s[i]-c)/h*M; out[i]=np.interp(t,np.arange(M+1),Z[k].real)+1j*np.interp(t,np.arange(M+1),Z[k].imag)
        return out
    print("hidden disc of radius %.4f (in the normalization Z ~ exp(u+iv)); arcs: %d; charge left on N: %.4f"%(1/kap,len(rem),.5**q))
    s=(np.arange(240)+.31)/240; ex=e_exact(s); ok=~np.isnan(ex); v=s*2*np.pi; v=np.where(v>np.pi,v-2*np.pi,v)
    for n in (100,400,1600):
        t=rng.uniform(size=n); x=e_exact(t); b=np.isnan(x); x[b]=rng.choice(XN.ravel(),size=b.sum()); x=x+(rng.normal(size=n)+1j*rng.normal(size=n))*.3/n
        e=lines(x,v,u0=1.5); err=abs(e-ex)[ok]; inside=np.mean(abs(e)<.97/kap)
        print("n = %4d: mean |e_n - e| = %.4f, median %.4f, 90%% quantile %.4f (over v on the arcs)"%(n,np.nanmean(err),np.nanmedian(err),np.nanquantile(err,.9)))
