# Curated by Paata Ivanisvili
# one light layer among heavy ones, L layers per vertical period, d = 2; Newton with eps = first coefficient of h_0
import numpy as np
from multi import field, th, M
def run(w,eps,k0,s=1.5,mh=4,ms=4,it=12):
    L=len(w); w=np.array(w,float)
    def unpack(u):
        k=u[0]; p=np.arange(L)*1.0; p[1:]+=u[1:L]; H=u[L:L+L*mh].reshape(L,mh).copy(); Sg=u[L+L*mh:].reshape(L,ms); H[0,0]=eps; return k,p,H,Sg
    def res(u):
        k,p,H,Sg=unpack(u); Fx,Fy=field(k,p,H,Sg,w,s); a=2*Fy @ np.cos(np.outer(np.arange(0,mh+1),th)).T/M; c=2*Fx @ np.sin(np.outer(np.arange(1,ms+1),th)).T/M
        return np.concatenate([(a*w[:,None]).ravel()[1:],c.ravel(),[u[L]-eps]]),max(abs(Fx).max(),abs(Fy).max())
    u=np.zeros(L+L*(mh+ms)); u[0]=k0; u[L]=eps
    for n in range(it):
        r,mx=res(u); print("  it",n,"mode residual %.1e max|F| %.1e k %.6f"%(abs(r).max(),mx,u[0]),flush=True)
        if abs(r).max()<1e-10: break
        J=np.zeros((len(r),len(u)))
        for i in range(len(u)): d=np.zeros(len(u)); d[i]=1e-5; J[:,i]=(res(u+d)[0]-res(u-d)[0])/2e-5
        st=np.linalg.solve(J,r); st*=min(1,.4/abs(st[0])) if abs(st[0])>.4 else 1; u=u-st
    return unpack(u)
if __name__=="__main__":
    np.set_printoptions(precision=6,suppress=True,linewidth=150)
    for w in ((0.2,1,1),(0.2,1.2,0.9)):
        for eps in (0.01,0.03):
            print("w",w,"eps",eps); k,p,H,S=run(w,eps,5.0); print("  k",k,"p",p,"first harmonics of h:",H[:,0],"second of sigma:",S[:,1])
