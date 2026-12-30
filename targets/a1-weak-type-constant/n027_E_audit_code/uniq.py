# Curated by Paata Ivanisvili
# different node sets give the same phi (uniqueness); own remark. every 2nd / 3rd node dropped
import numpy as np, subprocess
src=open('taut.py').read()
def run(fn,Q,keep):
    f=open(fn,'rb'); n=int(np.fromfile(f,np.int32,1)[0]); x=np.fromfile(f,float,n); g=np.fromfile(f,float,n*n).reshape(n,n)
    last=max(i for i in range(n) if g[i,i]>1e-10); iC=last-4; nodes=[i for i in range(1,iC+1) if i%keep==0 or i==iC]
    t,ph,sg,q0,ti=0.,np.sqrt(Q),0.5,0.,0; T=[0.];PH=[ph]
    while True:
        qmax=sg/ph; N=[i for i in nodes if i>ti]; hit=None
        if N:
            s=x[N][:,None]; b=x[1:iC+1][None,:]; G=g[np.array(N)][:,1:iC+1]; ok=b>=s; K0=ph**2-(b-s)*sg-G; A=(s-t)*(b-t); B=ph*(s-t); d=B*B-A*K0
            r=np.where(ok&(d>=0),(B-np.sqrt(np.maximum(d,0)))/A,np.inf); r=np.maximum(r,q0); m=r.min()
            if m<qmax: k=np.argwhere(r<=m*(1+1e-12))[:,0].max(); hit=N[k]; qh=m
        if hit is None: c=t+ph*ph/sg; T.append(c);PH.append(0.); return c,np.array(T),np.array(PH)
        ds=x[hit]-t; ph-=qh*ds; sg-=qh*qh*ds; t=x[hit]; ti=hit; q0=qh; T.append(t);PH.append(ph)
for fn,Q in (("g1.5.bin",1.5),("g2.bin",2.),("g4.bin",4.)):
    c1,T1,P1=run(fn,Q,1); s=np.linspace(0,min(c1,99),400)
    for k in (2,3): c2,T2,P2=run(fn,Q,k); print(fn,"every %d. node: c %.5f vs %.5f, max|phi-phi'| %.1e"%(k,c2,c1,np.max(abs(np.interp(s,T1,P1)-np.interp(s,T2,P2)))))
