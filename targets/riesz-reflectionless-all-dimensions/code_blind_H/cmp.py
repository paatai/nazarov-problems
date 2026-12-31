# Curated by Paata Ivanisvili
import numpy as np, subprocess
from ev import Cert, EX
rng=np.random.default_rng(7)
def run(cert,pts):
    inp='\n'.join('%d %.17g %.17g %.17g'%tuple(p) for p in pts)
    o=subprocess.run(['./t3',EX+'cert_%s.txt'%cert],input=inp,capture_output=True,text=True).stdout.split('\n')
    return np.array([[float(x) for x in l.split()] for l in o if l])
worst=0; wd=0; wh=0
for cert in 'abcd':
    C=Cert(cert); pts=[]
    for reg,(a,b) in {0:(-30,-0.7),1:(-20,-0.7),2:(-0.68,12)}.items():
        for k in range(8): pts.append((reg,rng.uniform(a,b),rng.uniform(0,3.14),rng.uniform(max(C.sm-C.hw,4/3),C.sm+C.hw)))
    R=run(cert,pts)
    for p,r in zip(pts,R):
        reg,u,t,s=p; C.setup(s,K=99); rr=np.exp(u); y1=rr*np.cos(t); rho=rr*np.sin(t); x1=y1 if reg==0 else y1-1
        N=np.exp((3-s)*u) if reg!=1 else np.exp(s/2*u); 
        if reg==0 and u<-20: continue    # numpy formula loses digits there
        F=N*C.S(x1,rho)[0]; worst=max(worst,abs(F-r[0])/max(abs(F),1e-3)); 
        if abs(F-r[0])>1e-6*max(abs(F),1e-3): print('diff',cert,p,F,r[0],r[1])
    # finite differences
    e=1e-5; Q=[]
    for p in pts:
        for i in range(3):
            for sg in (1,-1):
                q=list(p); q[1+i]+=sg*e; Q.append(q)
    RQ=run(cert,Q)
    for j,(p,r) in enumerate(zip(pts,R)):
        hid=[[5,6,7],[6,8,9],[7,9,10]]
        for i in range(3):
            up,dn=RQ[6*j+2*i],RQ[6*j+2*i+1]; g=(up[0]-dn[0])/(2*e); sc=1e-3+abs(r[0])+abs(r[2+i]); wd=max(wd,abs(g-r[2+i])/sc)
            if abs(g-r[2+i])>1e-4*sc: print('grad',cert,p,i,g,r[2+i])
            for k in range(3):
                hh=(up[2+k]-dn[2+k])/(2*e); a=r[hid[i][k]]; sc2=1e-2+abs(a); wh=max(wh,abs(hh-a)/sc2)
                if abs(hh-a)>1e-3*sc2: print('hess',cert,p,i,k,hh,a)
print('worst rel. diff value %.2e, gradient %.2e, hessian %.2e'%(worst,wd,wh))
