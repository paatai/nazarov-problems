# Curated by Paata Ivanisvili
"""Paper audit 1 (N223). (A) Lemma 3.2 with the blocks of Section 7 (Lambda=2, rho=2^14, J=2) and of Section 3.2 (J=2), random heavy-tailed a_y.
(B) Lemma 6.1 for all primitive e with m<=N/16, N<=80."""
import numpy as np, math
rng=np.random.default_rng(1)
def test(Lam,rho,k1,trial,E_only_H=False):
    k=[0,k1,k1*rho]; J=2; M=k[2]
    h=np.zeros(M,int)           # heights h_1>...>h_M, with extra rows of E between them, at most Lam*k above h_k for k>=k1
    lab=[]                      # list from above: 1 = row of H, 0 = extra
    ex=0
    for j in range(1,M+1):
        if not E_only_H:
            room=int(Lam*max(j,k1))-j-ex; add=min(room,rng.integers(0,3)) if room>0 else 0
            lab+= [0]*add; ex+=add
        lab.append(1)
    lab=np.array(lab); n=len(lab); gaps=rng.integers(1,3,n); y=np.cumsum(gaps); y=y.max()-y   # decreasing heights
    pos=np.flatnonzero(lab==1); b=np.zeros(n,int); b[pos[k[1]-1]+1:]=1
    ni=[k[1],k[2]-k[1]]; w=np.where(lab==1,1/(4*np.array(ni)[b]),1/(8*Lam*np.array(ni)[b]))
    if E_only_H: w=1/(2*np.array(ni)[b])
    a=np.exp(rng.normal(0,[.5,2,4][trial%3],n)*1.0)*np.exp(2j*np.pi*rng.random(n))
    if trial%4==3: a[rng.random(n)<.9]*=1e-3
    lam=np.exp(rng.normal(0,2)); psi=np.minimum(1,abs(a)/lam); G=np.conj(a)/abs(a)*psi
    T=4*int(2**math.ceil(math.log2(y.max()+1)))
    f=[]
    for i in range(2):
        c=np.zeros(T,complex); m=b==i; np.add.at(c,y[m]%T,w[m]*G[m]); f.append(np.fft.fft(c))     # sum c_y e(-y t), t=j/T
    F=f[0]
    u=abs(f[1]); uh=np.fft.fft(u)/T            # uh[k]=hat u(k)
    hh=np.zeros(T,complex); hh[0]=uh[0]; hh[1:T//2]=2*np.conj(uh[1:T//2])    # coefficients of e(-kt): 2 hat u(-k)
    hfun=np.fft.fft(hh); F=f[0]*np.exp(-hfun)+f[1]
    cy=np.fft.ifft(F)                          # coefficient of e(-y t) = int F e(yt)
    left=(a*cy[y]).sum().real; kap=[math.exp(-uh[0].real),1.0]
    right=.5*sum(kap[i]*(w[b==i]*abs(a[b==i])*psi[b==i]).sum() for i in range(2))
    return left/right, abs(F).max(), n, kap[0]
for name,arg in [("Section 7, Lambda=2",(2,2**14,1)),("Section 7, Lambda=1",(1,2**12,3)),("Section 3.2",(1,1024,5,))]:
    res=[test(*arg,trial=j,E_only_H=(name=="Section 3.2")) for j in range(24)]
    print(name,"min left/right = %.3f (>= 1), max|F| = %.3f (<= 2), |E| up to %d, min kappa_1 = %.4f"%(min(r[0] for r in res),max(r[1] for r in res),max(r[2] for r in res),min(r[3] for r in res)))
bad=0;cnt=0;mn=9
for N in range(16,81):
    for p in range(-N//16,N//16+1):
        for q in range(0,N//16+1):
            m=max(abs(p),abs(q))
            if m==0 or math.gcd(p,q)!=1: continue
            k1,k2=np.meshgrid(np.arange(N),np.arange(N)); _,c=np.unique(p*k2-q*k1,return_counts=True); g=(c>=N/(4*m)).sum(); cnt+=1; mn=min(mn,g/(m*N)); bad+=g<m*N/3 or c.max()>3*N/m or len(c)>5*m*N
print("Lemma 6.1: cases",cnt,"violations",bad,"min ratio %.3f (>= 0.333)"%mn)
