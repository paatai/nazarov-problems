# Curated by Paata Ivanisvili
"""Paper audit 1 (N223). Lemma 3.2 and Lemma 3.3 with aligned data (blocks of Section 3.2, rho=1024): intervals, sparse sets, chirps, J=2 and J=3."""
import numpy as np, math
rng=np.random.default_rng(2)
def run(y,a,k1,J,lam):
    k=[0]+[k1*1024**i for i in range(J)]; M=k[J]; assert len(y)>=M
    n=len(y); b=np.full(n,-1); w=np.zeros(n)
    for i in range(J): b[k[i]:k[i+1]]=i; w[k[i]:k[i+1]]=.5/(k[i+1]-k[i])
    psi=np.ones(n) if lam is None else np.minimum(1,abs(a)/lam); G=np.conj(a)/abs(a)*psi
    T=4*int(2**math.ceil(math.log2(y.max()+1))); F=np.zeros(T,complex); kap=1.0; kaps=[0]*J; prodn=None
    fs=[]
    for i in range(J):
        c=np.zeros(T,complex); m=b==i; c[y[m]]=w[m]*G[m]; fs.append(np.fft.fft(c))
    F=fs[0]
    for i in range(1,J):
        uh=np.fft.fft(abs(fs[i]))/T; hh=np.zeros(T,complex); hh[0]=uh[0]; hh[1:T//2]=2*np.conj(uh[1:T//2]); F=F*np.exp(-np.fft.fft(hh))+fs[i]
        for q in range(i): kaps[q]+=uh[0].real
    cy=np.fft.ifft(F); left=(a*cy[y]).sum().real; right=.5*sum(math.exp(-kaps[i])*(w[b==i]*abs(a[b==i])*psi[b==i]).sum() for i in range(J))
    return left/right, abs(F).max(), left/J, math.sqrt((abs(F)**2).mean())*math.sqrt(k1)
for k1,J in((1,2),(7,2),(1,3)):
    M=k1*1024**(J-1)
    for name in("interval","random","squares","chirp"):
        y=np.arange(M)[::-1].copy() if name!="random" else np.sort(rng.choice(3*M,M,replace=False))[::-1].copy()
        if name=="squares":
            if J==3: continue
            y=(np.arange(M)**2)[::-1].copy()
            if y.max()>2**24: continue
        a=np.ones(len(y),complex) if name!="chirp" else np.exp(1j*np.pi*y.astype(float)**2/M)
        r=run(y,a,k1,J,None); print("k1=%d J=%d %-8s left/right=%.4f  max|F|=%.3f  Re sum/J=%.4f (>=0.2)  ||F||_2 k1^(1/2)=%.3f (<=1)"%(k1,J,name,*r),flush=True)
