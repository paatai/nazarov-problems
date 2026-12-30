# Curated by Paata Ivanisvili
# Hostile audit, N027: the taut string of Theorem E (constraint only for b <= C') on lower bounds of g from low2.cpp, Q = 2 (illustration, not a proof).
import numpy as np, sys
x=np.array([float(l) for l in open('grid.txt')]); n=len(x); G=np.full((n,n),np.nan)
for l in open(sys.argv[1]): i,j,v=l.split(); G[int(i),int(j)]=G[int(j),int(i)]=float(v)
Q=2.; D=np.diag(G)
for Cp in [float(v) for v in sys.argv[2].split(',')]:
    M=int(np.searchsorted(x,Cp+1e-12))-1; t,ph,sg,q0,k=0.,np.sqrt(Q),.5,0.,0; K=[]
    ok=lambda q,s: np.min((ph-q*(x[s]-t))**2-(x[s:M+1]-x[s])*(sg-q*q*(x[s]-t))-G[s,s:M+1])
    while k<M:
        lo,hi=q0,sg/ph; S=range(k+1,M+1)
        if ph-hi*(x[M]-t)>0 and all(ok(hi,s)>=0 for s in S): break
        hi=min(hi,ph/(x[M]-t)*(1-1e-13))
        for _ in range(48):
            m=(lo+hi)/2
            if all(ok(m,s)>=0 for s in S): lo=m
            else: hi=m
        q=lo; v=[ok(q,s) for s in S]; s=max(s for s,w in zip(S,v) if w<1e-9*max(1,ph**2/1e-3)*1e0+2*abs(hi-lo)*50); 
        b=(ph-q*(x[s]-t))**2-(x[s:M+1]-x[s])*(sg-q*q*(x[s]-t))-G[s,s:M+1]; be=x[s+int(np.argmin(b))]
        h=x[s]-t; ph,sg,t,q0,k=ph-q*h,sg-q*q*h,x[s],q,s; K.append((t,q,be,ph,sg))
    c=t+ph*ph/sg; e1=[(kk[0],round(kk[1],4),round(kk[2],3),round(kk[4],4)) for kk in K]
    print("C'=%.4f  c=%.6f  kinks %d  sigma at the last kink %.5f (last t %.4f)  first kinks (t,slope,beta,sigma):"%(x[M],c,len(K),sg,t),e1[:2],' last:',e1[-2:])
