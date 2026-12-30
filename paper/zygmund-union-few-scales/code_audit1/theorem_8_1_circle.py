# Curated by Paata Ivanisvili
# paper audit 1: direct test of Theorem 8.1 (b) and Proposition 8.3 on the circle (FFT), p=5,7
import numpy as np
def sets(p):
    psi=lambda z:z[0]+4*p*z[1]+16*p*p*z[2]
    w=(p-1)*(1+4*p+16*p*p); T=5*w; Z=2**(p+3)*T
    A=[[Z+2**i*T+psi((s,i*s%p,i*s*s%p)) for s in range(p)] for i in range(1,p)]
    B=[[2**i*T+psi((-t%p,i*t%p,i*t*t%p)) for t in range(p)] for i in range(1,p)]
    return A,B,Z
for p,lg in ((5,24),(7,27)):
    A,B,Z=sets(p); N=p-1; L1=[a for x in A for a in x]; L2=[b for x in B for b in x]
    n=1<<lg; assert n>4*max(L1)
    G=np.zeros(n,dtype=np.complex64)
    for x,y in zip(A,B):
        for a in x:
            for b in y: G[a-b]+=1/(2*p*N)
    mx=max(abs(G)); g=np.fft.ifft(G)*n; del G
    n2=float((np.abs(g)**2).mean())
    ab=np.abs(g); Tg=(g*np.minimum(1,1/(2*np.maximum(ab,1e-9)))).real; share=float((ab>.5).mean()); del ab,g
    Phi=(.5+Tg).astype(np.float32); del Tg
    F=np.fft.rfft(Phi)/n                      # F[k]=Phi^(k), k>=0 ; Phi real: Phi^(b-a)=conj F[a-b]
    D=np.array([[a-b for a in L1] for b in L2])
    s=np.linalg.svd(np.conj(F[D]),compute_uv=False)
    F0=float(F[0].real); F[0]=0; mF=float(np.abs(F).max())
    print("p=%d: ||g||^2=%.4f max g^=%.4f share|g|>1/2: %.4f; max|Phi^(k)|,k!=0: %.4f (bound 1/(2p)+q=%.3f); singular values of P2 Phi P1: max %.4f, number >=1/140: %d of %d"%(p,n2,mx,share,mF,1/(2*p)+N**-.5,s[0],(s>=1/140).sum(),len(s)))
    del F
    rng=np.random.default_rng(p)
    for m in (.5,.2):
        om=min(m,1-m); Ph1=m+om*(Phi-F0); assert Ph1.min()>=-1e-6 and Ph1.max()<=1+1e-6
        E=(rng.random(n,dtype=np.float32)<Ph1).astype(np.float32); FE=np.fft.rfft(E)/n
        sE=np.linalg.svd(np.conj(FE[D]),compute_uv=False); mu=float(E.mean()); FE[0]=0
        print("   m=%.1f: mu(E_n)=%.5f, max|1_E^(k)|=%.4f, singular values >= omega/150: %d, largest %.4f"%(m,mu,float(np.abs(FE).max()),(sE>=om/150).sum(),sE[0]))
        del E,FE,Ph1
