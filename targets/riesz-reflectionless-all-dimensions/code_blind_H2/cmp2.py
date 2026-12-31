# Curated by Paata Ivanisvili
import numpy as np, subprocess, sys
from ev2 import Cert, EX
rng=np.random.default_rng(3)
def run(name,pts,K=99):
    inp='\n'.join('%d %.17g %.17g %.17g'%tuple(p) for p in pts)
    o=subprocess.run(['./t3',EX+name+'.txt',str(K)],input=inp,capture_output=True,text=True).stdout.split('\n')
    return np.array([[float(x) for x in l.split()] for l in o if l])
worst=wd=wh=0
for name in ['B2_0','B2_a','B2_b','B2_i','B3_0','B3_a','B3_b','B3_i']:
    C=Cert(name); pts=[]; r1=3 if name.endswith('_0') else 1
    for reg,(a,b) in {0:(-18,-0.7),r1:(-18,-0.7),2:(-0.68,12)}.items():
        for k in range(5): pts.append((reg,rng.uniform(a,b),rng.uniform(0,3.14),rng.uniform(C.sm-C.hw,C.sm+C.hw)))
    R=run(name,pts)
    for p,r in zip(pts,R):
        reg,u,t,s=p; C.setup(s); rr=np.exp(u); y1=rr*np.cos(t); rho=rr*np.sin(t); x1=y1 if reg==0 else y1-1
        N=np.exp({0:3-s,1:s/2,2:3-s,3:s-1}[reg]*u); F=N*C.S(x1,rho)[0]; d=abs(F-r[0])/max(abs(F),1e-2); worst=max(worst,d)
        if d>1e-5: print('diff',name,p,F,r[0],r[1])
    e=1e-5; Q=[]
    for p in pts:
        for i in range(3):
            for sg in (1,-1): q=list(p); q[1+i]+=sg*e; Q.append(q)
    RQ=run(name,Q)
    for j,(p,r) in enumerate(zip(pts,R)):
        hid=[[5,6,7],[6,8,9],[7,9,10]]
        for i in range(3):
            up,dn=RQ[6*j+2*i],RQ[6*j+2*i+1]; g=(up[0]-dn[0])/(2*e); sc=1e-2+abs(r[0])+abs(r[2+i]); wd=max(wd,abs(g-r[2+i])/sc)
            if abs(g-r[2+i])>1e-4*sc: print('grad',name,p,i,g,r[2+i])
            for k in range(3):
                hh=(up[2+k]-dn[2+k])/(2*e); a=r[hid[i][k]]; sc2=1e-1+abs(a)+abs(r[0]); wh=max(wh,abs(hh-a)/sc2)
                if abs(hh-a)>1e-3*sc2: print('hess',name,p,i,k,hh,a)
print('worst rel. diff: value %.2e, gradient %.2e, Hessian %.2e'%(worst,wd,wh))
