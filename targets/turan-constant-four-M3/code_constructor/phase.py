# Curated by Paata Ivanisvili
# test of the phase condition (P'): exists lam in Lambda such that for all k and x in [0,1]: cos arg h_k(x) >= t_k cos^+ arg h_k(0), h_k = (x-t_k)R_{k,lam}
import numpy as np, sys, time, mpmath as mp
mp.mp.dps=60
def Hall(lam,T,xs):
    # returns array h[r][k][x] for every removed index r
    n=len(lam); m=n-1; out=[]
    E=mp.matrix(m,n)
    for k in range(m):
        for j in range(n): E[k,j]=mp.expj(lam[j]*T[k])
    for r in range(n):
        idx=[j for j in range(n) if j!=r]; B=mp.matrix(m,m)
        for a,j in enumerate(idx):
            for k in range(m): B[a,k]=E[k,j]
        C=B**-1
        L=lambda x: [mp.fsum(C[k,a]*mp.expj(lam[j]*x) for a,j in enumerate(idx)) for k in range(m)]
        dL=lambda x: [mp.fsum(C[k,a]*mp.mpc(0,lam[j])*mp.expj(lam[j]*x) for a,j in enumerate(idx)) for k in range(m)]
        et=[mp.expj(lam[r]*t) for t in T]; dq=[]
        for k in range(m):
            d=dL(T[k]); dq.append(mp.mpc(0,lam[r])*et[k]-mp.fsum(et[i]*d[i] for i in range(m)))
        H=np.zeros((m,len(xs)),complex)
        for i,x in enumerate(xs):
            Lx=L(x); q=mp.expj(lam[r]*x)-mp.fsum(et[k]*Lx[k] for k in range(m))
            for k in range(m): H[k,i]=complex((x-T[k])*dq[k]*Lx[k]/q)
        out.append(H)
    return out
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); st={}
    while time.time()-t0<T0:
        m=int(rng.integers(1,7)); s=rng.uniform(.1,2.2); S=s*m; k0=int(rng.integers(0,4))
        lam=[rng.random(m+1),np.concatenate([rng.random((m+1)//2)*.05,1-.05*rng.random(m+1-(m+1)//2)]),np.append(.05*rng.random(m),1.),np.append(1-.05*rng.random(m),0.)][k0]
        lam=np.sort(lam); lam=(lam-lam[0])/(lam[-1]-lam[0])*S
        for i in range(1,m+1):
            if lam[i]-lam[i-1]<1e-3: lam[i]=lam[i-1]+1e-3
        c=rng.random(); T=np.sort(np.clip(c+rng.choice([.02,.3,1.])*(rng.random(m)-.5),.01,1))
        if rng.random()<.3: T=np.sort(np.where(rng.random(m)<.5,rng.random()*.6,.98)+.02*rng.random(m))
        for i in range(1,m):
            if T[i]-T[i-1]<2e-3: T[i]=T[i-1]+2e-3
        T=T/max(1,T[-1]); xs=np.concatenate([[0.],np.linspace(.0013,.99987,14)])
        H=Hall([mp.mpf(float(a)) for a in lam],[mp.mpf(float(a)) for a in T],[mp.mpf(float(x)) for x in xs]); best=-9
        for r,h in enumerate(H):
            co=np.cos(np.angle(h)); v=min((co[k,1:]-T[k]*max(co[k,0],0)).min() for k in range(m)); best=max(best,v)
        key=round(s*4)/4; a=st.setdefault(key,[0,0,9,None]); a[0]+=1; a[1]+=int(best<-1e-9)
        if best<a[2]: a[2]=best; a[3]=(m,np.round(T,3).tolist(),np.round(lam,2).tolist())
    for k in sorted(st): print('s~%.2f'%k,'cases',st[k][0],'viol',st[k][1],'min margin %.4f'%st[k][2],st[k][3])
