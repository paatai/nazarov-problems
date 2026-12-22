# Curated by Paata Ivanisvili
# smallest C such that a symmetric staircase M (rise by log(N 2^-i) on windows N 2^-i before N, mirrored fall after N) satisfies
# (a) sum_{s<=j<s+q} M_j <= q M_s + C q log(q+1)   and  (**) 2 sum_[s,m) + sum_[m,t) <= (t-s) M_s + (m-s) M_t + C (t-s) log(t+1)
import numpy as np
def stair(p):
    N=2**p; M=np.zeros(2*N+1)
    for i in range(1,p):                       # level i: starts at N - N 2^-i, ramp with slope 1
        h=np.log(N*2.0**-i); st=N-int(N*2.0**-i); j=np.arange(2*N+1)
        up=np.clip(j-st,0,h); down=np.clip((N+int(N*2.0**-i))-j,0,h)
        M+=np.minimum(up,down)
    return N,M
for p in (5,6,7,8,9,10):
    N,M=stair(p); n=len(M); S=np.concatenate([[0],np.cumsum(M)]); t=np.arange(n); lt=np.log(t+1.0)
    Ca=0; Cb=0
    for s in range(n):
        q=np.arange(1,n-s+1); Ca=max(Ca,np.max((S[s+q]-S[s]-q*M[s])/(q*np.log(q+1.0))))
    step=1 if p<=8 else (3 if p==9 else 7)
    for s in range(0,n,step):
        for m in range(s+1,n,step):
            tt=t[m:]; v=2*(S[m]-S[s])+S[tt]-S[m]-(tt-s)*M[s]-(m-s)*M[tt]
            Cb=max(Cb,np.max(v/((tt-s)*lt[tt])))
    print('p=%d N=%d  M_max=%.1f  M_max/log^2N=%.2f  M_max/logN=%.1f  C(a)=%.2f  C(**)=%.2f'%(p,N,M.max(),M.max()/np.log(N)**2,M.max()/np.log(N),Ca,Cb),flush=True)
