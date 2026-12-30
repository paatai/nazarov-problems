# Curated by Paata Ivanisvili
"""M(phi) = sup of <centroid,v> for the regular contact triangle, v = cos(phi) n + sin(phi) e (e in the plane of P). No D-constraint."""
import numpy as np, sys
from multiprocessing import Pool
from tri_opt import *
REG=[0,2*np.pi/3,4*np.pi/3]
def init(T,g,d,v,se):
    # planes through the vertices touching the curve <q,v> = ((d+1)g-s_j)/d on the sphere
    z=np.linspace(0.3,0.99999,1500); ph=np.linspace(0,2*np.pi,721)[:-1]
    Z,PH=np.meshgrid(z,ph,indexing='ij'); r=np.sqrt(1-Z*Z); q=np.stack([(r*np.cos(PH)).ravel(),(r*np.sin(PH)).ravel(),Z.ravel()],1)
    qv=q @ v; s=T.P @ v[:2]; sig=np.zeros(len(T.th)); 
    for j in range(3):
        idx=np.where(np.argmax(T.e @ T.P.T,1)==j)[0]; ok=qv>=((d+1)*g-s[j])/d; Q=q[ok]
        for i in idx: sig[i]=((Q[:,:2] @ T.e[i]-T.h[i])/Q[:,2]).max()
    ed=np.isclose(T.h,0.5); sig[ed]=np.minimum(sig[ed],se+ (T.e[ed] @ v[:2])/v[2])
    return sig
def job(a):
    d,phi,al,nph,nz,nth=a
    v2=np.sin(phi)*np.array([np.cos(al),np.sin(al)]); T=Tri(REG,d,a=v2,nph=nph,nz=nz,nth=nth,useD=False)
    best=(-1,None)
    for se in (0.0,-0.1,-0.2):
        g=T.val(np.full(len(T.th),-0.2))[0]
        for _ in range(3): g=T.val(init(T,g,d,T.v,se))[0]
        r=T.opt(init(T,g,d,T.v,se),it=250)
        if r[0]>best[0]: best=r
    return d,phi,al,best[0]
if __name__=="__main__":
    ds=[int(x) for x in sys.argv[1:]]; L=[]
    for d in ds:
        for phi in (0,0.05,0.1,0.2,0.4):
            for al in ((0,np.pi) if phi>0 else (0,)): L.append((d,phi,al,240,100,96))
    with Pool(8) as p:
        R=p.map(job,L,chunksize=1)
    base={r[0]:r[3] for r in R if r[1]==0}
    for d,phi,al,g in R: print("d=%d phi=%.2f al=%.2f M=%.6f  (M/M0-1)=%.2e  /phi^2: %.4f"%(d,phi,al,g,g/base[d]-1,(g/base[d]-1)/max(phi,1e-9)**2 if phi>0 else 0),flush=True)
