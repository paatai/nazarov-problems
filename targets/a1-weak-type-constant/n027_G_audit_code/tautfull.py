# Curated by Paata Ivanisvili
# construction of Theorem E, Step 1, on lower grid values of g (own code). usage: taut.py file Q certified
import numpy as np, sys
f=open(sys.argv[1],'rb'); n=int(np.fromfile(f,np.int32,1)[0]); x=np.fromfile(f,float,n); g=np.fromfile(f,float,n*n).reshape(n,n); Q=float(sys.argv[2]); cert=float(sys.argv[3])
D=np.diag(g); last=max(i for i in range(n) if D[i]>1e-10); print("Q %.2f  last grid point with D>0: %.5f   certified C >= %.6f"%(Q,x[last],cert))
def taut(iC):
    S=np.arange(1,iC+1); t,ph,sg,q0=0.,np.sqrt(Q),0.5,0.; it=0; K=[]; C1=x[iC]
    while True:
        qmax=sg/ph; qh=qmax; hit=None
        if it<iC:
            s=x[it+1:iC+1][:,None]; b=x[1:n][None,:]; G=g[it+1:iC+1,1:n]; ok=(b>=s)
            K0=ph**2-(b-s)*sg-G; A=(s-t)*(b-t); B=ph*(s-t); disc=B*B-A*K0-1e-8*B*B
            with np.errstate(invalid='ignore',divide='ignore'): r=np.where(ok&(disc>=0),(B-np.sqrt(np.maximum(disc,0)))/A,np.inf)
            r=np.maximum(r,q0); m=r.min()
            if m<qmax: qh=m; w=np.argwhere(r<=m*(1+1e-12)); k=w[:,0].max(); j=w[w[:,0]==k][0,1]; hit=(it+1+k,1+j)
        if hit is None: c=t+ph*ph/sg; K.append((t,ph,sg,qmax,None)); return c,K
        i=hit[0]; ds=x[i]-t; K.append((t,ph,sg,qh,x[hit[1]])); ph-=qh*ds; sg-=qh*qh*ds; t=x[i]; it=i; q0=qh
prev=None
for back in (24,16,8,4,2,1,0):
    iC=last-back; c,K=taut(iC); # K: segments (start, phi, sigma, slope, anchor of the next kink)
    T=np.array([k[0] for k in K]+[c]); q=np.array([k[3] for k in K]); L=np.diff(T); m1=(q*L).sum()/c; m2=(q*q*L).sum()/c; Var=m2-m1*m1
    anc=[(K[i+1][0],K[i][4]) for i in range(len(K)-1)]; dg=sum(1 for a,b in anc if abs(a-b)<1e-12)
    ok=C_ok=(x[iC]<c)
    print("  C'=%.5f  c_M=%.6f  c_M-cert %+.1e  kinks %3d (anchor on diagonal: %d)  sigma at last kink %.4f  2Q+2c^2Var-c %.1e  q0 %.4f q_last %.4f"%(x[iC],c,c-cert,len(anc),dg,K[-1][2],2*Q+2*c*c*Var-c,q[0],q[-1]))
np.save(sys.argv[1]+'.full.npy',np.array([(k[0],k[1],k[2],k[3],k[4] if k[4] else -1) for k in K]))
