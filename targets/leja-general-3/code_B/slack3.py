# Curated by Paata Ivanisvili
# where are the outliers of slack_check attained (dart, vertex 1, d = 0.1)?  mesh refinement q = 0.10, 0.05, 0.03
import numpy as np
from gen_check import build
c=lambda t:np.exp(1j*np.pi*t/180); dart=[0j,1.0*c(30),-1.0+0j,1.0*c(-30)]; Vv=np.array(dart); p=13.0
for q0 in (0.10,0.05,0.03):
    a,b,E,mid,L,mu,A,P=build(dart,True,q=q0,hmin=1e-4)
    for cst in (0.5,0.2):
        for dd in (0.1,0.03,0.01):
            v=Vv[1]; u=Vv[2]-v; u/=abs(u); i=np.argmin(np.abs(mid-(v+u*dd))); z=mid[i]; d=np.min(np.abs(z-Vv)); tau=(b[i]-a[i])/L[i]
            r=np.abs(mid-z); r[i]=1e-300; q=np.real(tau**2/np.where(r>1e-200,mid-z,1)**2)
            same=(E==E[i]); x=np.clip((r/d-cst/2)/(cst/2),0,1); chi=x*x*x*(10-15*x+6*x*x); chi[~same]=1; chi[i]=0
            S=d**(p-2)*(d*d+r*r)**(-p/2); dv=np.min(np.abs(mid[:,None]-Vv[None,:]),axis=1); far=(dv>2e-3)&((r>2*cst*d)|(~same))
            c1=0.05; az=d*d*np.sum(chi*(q-c1*S)*mu)/np.sum((1-chi)*mu); R=chi*(q-c1*S)-az/d**2*(1-chi)
            psi=(A @ R)/(2*np.pi)/L; s0=(A @ (chi*S))/L; ra=np.where(far,psi*d/P[i],0); rs=np.where(far,s0*d/P[i],0)
            j=np.argmin(ra); k=np.argmax(np.abs(rs))
            print('q=%.2f n=%d cst=%.1f d=%.3f: min psi d/P=%.2f at |w-v|=%.3f dv=%.4f ; max|A0 S|d/P=%.2f at |w-v|=%.3f dv=%.4f'%(q0,len(mid),cst,d,ra[j],abs(mid[j]-v),dv[j],abs(rs[k]),abs(mid[k]-v),dv[k]),flush=True)
