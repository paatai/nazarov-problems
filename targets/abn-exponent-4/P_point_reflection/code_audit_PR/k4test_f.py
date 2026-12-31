# Curated by Paata Ivanisvili
# (1) K4 for random 2- and 3-component sets, all gaps; (2) pointwise derivative inequality along the Loewner growth
import numpy as np
rng=np.random.default_rng(5)
hh=1/16.; ss=np.arange(-64,65)*hh; TS=np.pi/2*np.sinh(ss); X1=1/(1+np.exp(-2*TS)); W1=hh*np.pi/2*np.cosh(ss)*2*X1*(1/(1+np.exp(2*TS)))
def mart(lens,gaps):
    """components of lengths lens separated by gaps; returns heights"""
    N=len(lens); e=[0.0]
    for i in range(N):
        e.append(e[-1]+lens[i])
        if i<N-1: e.append(e[-1]+gaps[i])
    e=np.array(e); L=e[0::2]; Rr=e[1::2]
    th=np.pi/2*X1; w=np.pi/2*W1; s2=np.sin(th)**2; c2=np.cos(th)**2
    A=np.zeros((N,N)); r=np.zeros(N); dat=[]
    for i in range(N):
        # distances computed from both ends to avoid cancellation
        f=2*np.ones_like(th); xl=lens[i]*s2; xr=lens[i]*c2
        for j in range(N):
            if j<i: f=f/np.sqrt((L[i]-L[j]+xl)*(L[i]-Rr[j]+xl))
            if j>i: f=f/np.sqrt((L[j]-Rr[i]+xr)*(Rr[j]-Rr[i]+xr))
        x=L[i]+xl
        for k in range(N): A[i,k]=np.sum(w*f*x**k)
        r[i]=-np.sum(w*f*x**N)
    c=np.linalg.solve(A,r); roots=np.sort(np.roots(np.r_[1,c[::-1]]).real); H=[]
    for i in range(N):
        t0=np.arcsin(np.sqrt(np.clip((roots[i]-L[i])/lens[i],0,1))); t=t0*X1; ww=t0*W1; xl=lens[i]*np.sin(t)**2; xr=lens[i]*np.cos(t)**2
        f=2*np.ones_like(t); P=np.ones_like(t)
        for j in range(N):
            if j<i: f=f/np.sqrt((L[i]-L[j]+xl)*(L[i]-Rr[j]+xl))
            if j>i: f=f/np.sqrt((L[j]-Rr[i]+xr)*(Rr[j]-Rr[i]+xr))
            P=P*(L[i]+xl-roots[j])
        H.append(abs(np.sum(ww*f*P)))
    return np.array(H),roots,L,Rr
a=lambda D:2*np.sqrt(D*(1+D))/(1+2*D)
