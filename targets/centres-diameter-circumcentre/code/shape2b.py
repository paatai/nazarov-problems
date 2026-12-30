# Curated by Paata Ivanisvili
"""As shape2.py, but the optimization starts at conv(P u cap_eta) cut by planes through the edges."""
import numpy as np, sys
from tri_opt import *
def start(T,g,d,se=None):
    eta=min((d+1)/d*g,0.98); r=np.sqrt(1-eta*eta); s=(r-T.h)/eta
    if se is not None: s=np.minimum(s,np.where(np.isclose(T.h,0.5),se,9))
    return s
def best(d,nph=240,nz=120,nth=120,useD=False):
    reg=[0,2*np.pi/3,4*np.pi/3]; T=Tri(reg,d,nph=nph,nz=nz,nth=nth,useD=useD)
    g0=T.val(np.full(len(T.th),-0.2))[0]; out=[]
    for se in (0.1,0.0,-0.1,-0.2,-0.3):
        g=g0
        for _ in range(3): g=T.val(start(T,g,d,se))[0]
        r=T.opt(start(T,g,d,se),it=400); out.append((r[0],se,r[1])); print("   start se=%.1f: initial %.6f -> %.6f"%(se,g,r[0]),flush=True)
    return T,max(out,key=lambda x:x[0])
def shape(T,g,sig,d):
    e=T.e; eta=(d+1)/d*g; print("d=%d g=%.6f g/D=%.6f eta=%.5f"%(d,g,g/np.sqrt(3),eta))
    for ph in np.linspace(0,np.pi/3,13):
        ts=np.linspace(0.3,0.99999,40001); r=np.sqrt(1-ts*ts); c=np.array([np.cos(ph),np.sin(ph)]) @ e.T
        viol=(r[:,None]*c[None,:]-T.h[None,:]-ts[:,None]*sig[None,:]); bad=np.where(viol.max(1)>0)[0]
        idx=min(bad.max()+1,len(ts)-1) if len(bad) else 0; act=np.argmax(viol[max(idx-1,0)])
        print("  phi=%5.1f: height %.5f  active normal %6.2f, sigma %.4f"%(np.degrees(ph),ts[idx],np.degrees(T.th[act]),sig[act]))
if __name__=="__main__":
    for d in [int(x) for x in sys.argv[1:]]:
        T,(g,se,sig)=best(d); shape(T,g,sig,d)
