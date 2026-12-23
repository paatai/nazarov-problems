"""Numerical check (not part of the proof) of Lemma 3, (3.1) and of the numbers Delta_0, w for the tree of Section 3.
Unit: l_s = 1, l_* = 1000.  By symmetry it is enough to take t on the edges of one path from the root to a leaf end."""
import numpy as np
RHO,LS,LSTAR=0.6,1.0,1000.0
def tree(K):
    edges=[]            # (start,end,generation,is_macro,on_path)
    def grow(o,a,k,path):
        L=RHO**(-(K-k))*LSTAR; e=o+L*np.exp(1j*a); edges.append((o,e,k,1,path))
        if k<K:
            for s in(1,-1):
                b=e+LS*np.exp(1j*(a+s*np.pi/3)); q=path and s==1
                edges.append((e,b,k,0,q)); grow(b,a+s*np.pi/2,k+1,q)
    grow(0j,0.0,0,True); return edges
def dist(t,A,B):        # distances: points t (n) to segments (m)
    u=B-A; s=np.clip(((t[:,None]-A)*u.conj()).real/abs(u)**2,0,1); return abs(t[:,None]-A-s*u)
for K in(0,1,2,3,5,8,11):
    E=tree(K); A=np.array([e[0] for e in E]); B=np.array([e[1] for e in E]); G=np.array([e[2] for e in E])
    g1=g2=g3=np.inf
    for i,(a,b,k,mac,path) in enumerate(E):
        if not path: continue
        l=abs(b-a); s=np.unique(np.concatenate([np.linspace(0,1,1201),np.geomspace(1e-7,.5,300),1-np.geomspace(1e-7,.5,300)])); t=a+s*(b-a); de=l*np.minimum(s,1-s)
        D=dist(t,A,B); D[:,i]=np.inf; m=D.min(1); q=de>1e-9*l
        if len(E)>1: g2=min(g2,(m[q]/de[q]).min())
        for k1 in range(0,k-1):
            g1=min(g1,D[:,G==k1].min()/(RHO**(-(K-k1-1))*LSTAR))
        same=np.minimum(np.minimum(abs(A-a),abs(A-b)),np.minimum(abs(B-a),abs(B-b)))<1e-6
        if (~same).any(): g3=min(g3,D[:,~same].min())
    P=np.concatenate([A,B]); X=[0]*(K+3); Y=[0]*(K+3)
    for k in range(K,-1,-1):
        L=RHO**(-(K-k))*LSTAR; X[k]=L+(LS/2+Y[k+1] if k<K else 0); Y[k]=(np.sqrt(3)/2*LS+X[k+1] if k<K else 0)
    r=max(X[k]/(RHO**(-(K-k))*LSTAR) for k in range(K+1)); r2=max(Y[k]/(RHO**(-(K-k))*LSTAR) for k in range(K+1))
    ext=(P.real.max()<=X[0]+1e-6)and(P.real.min()>=-1e-6)and(abs(P.imag).max()<=Y[0]+1e-6)
    print(f"K={K:2d} edges={len(E):5d}  min dist/L_(k'+1) (G1, >=0.4): {g1:7.4f}  min dist/d_e (G2, >=0.4): {g2:7.4f}  (G3, >=0.1 l_s): {g3:9.4f}  X/L<=1.57: {r:6.4f}  Y/L<=0.95: {r2:6.4f}  box {ext}")
    assert (K<2 or g1>=.4) and g2>=.4 and g3>=.1 and r<=1.57 and r2<=.95 and ext
# drop of V along one edge (Delta_0) from the slope functions on the axis
from check_local import types,TAU,P as PV
x=np.linspace(1e-9,4000,2000001); dx=x[1]-x[0]; best=0
for ty in('Y','bend+','root'):
    th=types[ty][0]; R=x-np.exp(1j*th)*PV(np.exp(1j*th)*x,ty); I1=abs(R.real[x<=2*TAU+600]).sum()*dx
    print(f"int_0 |Re R| (axis, up to {2*TAU+600:.0f}) type {ty}: {I1:9.2f}"); best=max(best,I1)
print("Delta_0 about",round(best,1),"; w with exp(4 w^2 Delta_0)=1.1: w =",round(float(np.sqrt(np.log(1.1)/(4*best))),5))
