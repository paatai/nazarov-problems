# Curated by Paata Ivanisvili
# uniform bounds of Lemma 15(iv) and Lemma 16: max over w of |psi_z| d/P(z,w) and of |A_0[chi S_z]| d/P(z,w), for polygons with sharp convex and sharp re-entrant corners
import numpy as np
from gen_check import build
def run(name,V,closed,edges,p,ds=(0.1,0.01,0.001),cst=0.5):
    a,b,E,mid,L,mu,A,P=build(V,closed,q=0.10,hmin=1e-5); Vv=np.array(V); n=len(Vv)
    for (e,sgn) in edges:                      # start vertex e, along the edge e (sgn=+1) or the edge e-1 (sgn=-1)
        v=Vv[e]; u=(Vv[(e+sgn)%n]-v); u/=abs(u)
        for dd in ds:
            i=np.argmin(np.abs(mid-(v+u*dd))); z=mid[i]; d=np.min(np.abs(z-Vv)); tau=(b[i]-a[i])/L[i]
            r=np.abs(mid-z); r[i]=1e-300; q=np.real(tau**2/np.where(r>1e-200,mid-z,1)**2)
            x=np.clip((r/d-cst/2)/(cst/2),0,1); chi=x*x*x*(10-15*x+6*x*x); chi[i]=0
            S=d**(p-2)*(d*d+r*r)**(-p/2); far=(r>2*cst*d)
            # ignore panels closer than 1e-3 to another vertex: mesh error there
            dv=np.min(np.abs(mid[:,None]-Vv[None,:]),axis=1); far&=(dv>5e-4)
            c1=0.05; az=d*d*np.sum(chi*(q-c1*S)*mu)/np.sum((1-chi)*mu); R=chi*(q-c1*S)-az/d**2*(1-chi)
            psi=(A @ R)/(2*np.pi)/L; s0=(A @ (chi*S))/L
            print('%s vertex %d side %+d d=%.4f a_z=%.2f  psi d/P in [%.2f, %.2f]   A0[chi S] d/P in [%.2f, %.2f]  int S dmu d/mu\'=%.2f'%(name,e,sgn,d,az,(psi*d/P[i])[far].min(),(psi*d/P[i])[far].max(),(s0*d/P[i])[far].min(),(s0*d/P[i])[far].max(),np.sum(chi*S*mu)*d/(mu[i]/L[i])),flush=True)
if __name__=="__main__":
    c=lambda t:np.exp(1j*np.pi*t/180)
    # dart: re-entrant vertex 0 with exterior angle 60 degrees, sharp convex corners
    dart=[0j,1.0*c(30),-1.0+0j,1.0*c(-30)]
    run('dart',dart,True,[(0,1),(1,1),(2,1),(1,-1)],8.0)
    # zigzag arc with angles 40 degrees
    zz=[0j,1.0+0j,1.0+1.0*c(140),1.0+1.0*c(140)+1.0]
    run('zigzag arc',zz,False,[(0,1),(1,-1),(1,1),(2,1)],6.0)
