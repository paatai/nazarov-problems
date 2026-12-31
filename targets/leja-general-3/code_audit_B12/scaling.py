# Curated by Paata Ivanisvili
# B12, 1.1: deviation dev = Psi-C_2-Pi-y-f(k^+)-2k^- for the states (lam,empty), closed formula for |P_lam|.  k truncated at M (text) and not truncated (repair).
import numpy as np
def logP(w,p,b):                                                   # log|prod(w-c)|, |c|=1, by P(w)=2 b^p w^{p/2} T_p((w^{1/2}+w^{-1/2})/(2b))
    s=np.sqrt(w.astype(complex)); z=(s+1/s)/(2*b); e=z+np.sqrt(z-1)*np.sqrt(z+1); e=np.where(np.abs(e)<1,1/e,e); le=np.log(e)
    return p*np.log(b)+p/2*np.log(np.abs(w))+p*le.real+np.log(np.abs(1+np.exp(-2*p*le))+1e-300)
P0=24.
for p in [32,64,128,256,512]:
    al=2/np.sqrt(p); b=np.cos(al/2); X=1+P0/p; lX=np.log(X); q0=p*lX; M=3*p; t=2*np.arccos(b*np.cos(np.pi*(np.arange(p)+.5)/p)); lr=(np.arange(M)-M)*lX
    if p==32: c=np.exp(1j*t); w=np.array([.3+.2j,1.7*np.exp(2j),np.exp(1.234j),.99*np.exp(3j)]); print("formula check",np.abs(logP(w,p,b)-np.log(np.abs(w[:,None]-c[None,:])).sum(1)).max())
    L=lambda z,lz: (np.log(np.abs(1-z)) if False else None)
    tm=np.concatenate([(t[1:]+t[:-1])/2,[al,al+.3*(t[0]-al)]]); tm=tm[np.linspace(0,len(tm)-1,min(len(tm),60)).astype(int)]; tm=np.append(tm,al)
    lay=np.unique((np.array([0,.02,.1,.3,.6,.9,1])*(M-1)).astype(int)); ang=[];lz=[]
    for l in lay: ang+=list(tm); lz+=[lr[l]]*len(tm)
    for x in np.concatenate([np.linspace(-1.5,M,80)]): ang.append(np.pi); lz.append((x-M)*lX)                 # spine, inside
    ni=len(ang)
    for x in np.linspace(.02,np.log(3),25): ang.append(np.pi); lz.append(x)                                  # spine, 1<|z|<=3
    ang=np.array(ang); lz=np.array(lz); z0=np.exp(np.minimum(lz-lr[0],600)+1j*ang); big=lz-lr[0]>500
    Lc=np.where(big,(lz-lr[0])+1j*(ang-np.pi),np.log(1-z0))/lX; Psi=(q0/2*(Lc**2+Lc)-2*Lc).real; mu=np.maximum(lz-lr[0],0)/lX; S=np.zeros(len(lz)); d1=[];d2=[];d3=[]; D=[]
    for lam in range(M):
        for ver,k in ((1,np.minimum(mu,M)-lam),(2,mu-lam)):
            kp=np.maximum(k,0); dev=(Psi-S+2*lam-q0/2*(kp**2+kp)-2*np.maximum(-k,0))/(1+kp/p)
            if ver==1: d1.append((dev[:ni].min(),dev[:ni].max())); d2.append(dev[ni:].max())
            else: d3.append((dev[ni:].min(),dev[ni:].max()))
        if lam in lay or lam%max(1,M//40)==0:
            zc=lr[lam]-lr[0]; a=t; w0=(zc+1j*(a-np.pi) if zc>500 else np.log(1-np.exp(zc+1j*a)))/lX; Sc=sum(logP(np.exp((lr[lam]-lr[q])+1j*a),p,b) for q in range(max(0,lam-int(60/lX)),lam)); q=max(0,lam-int(60/lX)); Sc=Sc+sum(p*np.log(b)*0+p*(lr[lam]-lr[j]) for j in range(q)); D.append(((q0/2*(w0**2+w0)-2*w0).real-Sc+2*lam))
        w=np.exp(np.clip(lz-lr[lam],-300,300)+1j*ang); add=logP(w,p,b); far=lz-lr[lam]>300; S=S+np.where(far,p*(lz-lr[lam]),add)
    k0=M*1.; z3=ni+24; dk=(Psi[z3]-0-(q0*sum((np.log(3)-lr[j])/lX for j in range(0)))-(q0/2*(k0**2+k0)))/k0
    d1=np.array(d1); d3=np.array(d3); D=np.concatenate(D)
    print("p=%4d M=%d: |z|<=1: dev/p^2 in [%.3f,%.3f] | (D_max-D_min)/p^2=%.3f | 1<|z|<=3: max dev/p^2, index truncated (text): %8.2f; not truncated: [%.3f,%.3f]; at |z|=3, state (0,empty): dev/k^+=%.0f=%.2f p"%(p,M,d1[:,0].min()/p**2,d1[:,1].max()/p**2,(D.max()-D.min())/p**2,np.max(d2)/p**2,d3[:,0].min()/p**2,d3[:,1].max()/p**2,dk,dk/p),flush=True)
