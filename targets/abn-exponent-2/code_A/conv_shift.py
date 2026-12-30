# Curated by Paata Ivanisvili
# S = S' u (S''+h). (Conv): second differences of A(h) = (1/2) log 1/delta. (V): U(h1+i h2) - U(h1), U = log ||(1-K(h))^{-1}|| on L2(S')+L2(S'').
# Sigma is translated by -c (c = modulation); on the real axis this is a unitary change, off the axis it matters. min over c is reported.
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def nodes(I, dens):
    x=[];w=[]
    for a,b in I:
        n=int(14+dens*(b-a)); t,v=leggauss(n); x+=list((a+b)/2+(b-a)/2*t); w+=list((b-a)/2*v)
    return np.array(x),np.array(w)
def ker(z, Sig, c):
    out=np.zeros(z.shape,complex)
    for a,b in Sig:
        a-=c;b-=c; m=(a+b)/2; d=b-a; u=d*z; s=np.where(np.abs(u)<1e-12,1,np.sin(np.pi*u)/(np.pi*np.where(np.abs(u)<1e-12,1,u)))
        out+=np.exp(2j*np.pi*m*z)*d*s
    return out
def U(S1,S2,Sig,h,c=0.,dens=9):
    H=max(abs(Sig[0][0]-c),abs(Sig[-1][1]-c))*2
    x,v=nodes(S1,dens*H/2+4); y,w=nodes(S2,dens*H/2+4); p=np.sqrt(v);q=np.sqrt(w)
    K=np.block([[p[:,None]*ker(x[:,None]-x[None,:]+0j,Sig,c)*p[None,:], p[:,None]*ker(x[:,None]-y[None,:]-h,Sig,c)*q[None,:]],
                [q[:,None]*ker(y[:,None]-x[None,:]+h,Sig,c)*p[None,:], q[:,None]*ker(y[:,None]-y[None,:]+0j,Sig,c)*q[None,:]]])
    return -np.log(np.linalg.svd(np.eye(len(K))-K,compute_uv=False)[-1])
if __name__=="__main__":
    # shapes are relative; S'=[-s1,0] (or two pieces), S''=[0,s2]
    cases=[("2|2",[(-1.4,0)],[(0,.6)],[(0,.7),(.8,1.1)]),("2|2",[(-1.,0)],[(0,1.)],[(0,.7),(1.0,1.3)]),("3|2",[(-1.2,-.7),(-.5,0)],[(0,1.)],[(0,.6),(.75,1.15)]),("2|3",[(-1.3,0)],[(0,.7)],[(0,.4),(.5,.8),(1.0,1.3)])]
    for name,S1,S2,Sg in cases:
        for r in [1.8,2.4]:
            sc=lambda I:[(a*r,b*r) for a,b in I]
            A=lambda h:U(sc(S1),sc(S2),sc(Sg),h*r)/2
            hs=np.arange(.1,2.01,.1); a=np.array([A(h) for h in hs])
            d1=np.diff(a); d2=a[2:]+a[:-2]-2*a[1:-1]; d2w=a[4:]+a[:-4]-2*a[2:-2]
            print(name,"r",r,"A(h), h=.1..2:",np.round(a,2))
            print("   max increase (step .1) %.3f, min 2nd diff step .1: %.3f, step .2: %.3f"%(d1.max(),d2.min(),d2w.min()))
            tot=Sg[-1][1]
            for h1 in [.2,.6]:
                row=[]
                for h2 in [.05,.1,.2]:
                    vals=[U(sc(S1),sc(S2),sc(Sg),(h1+1j*h2)*r,c=c*r)-2*A(h1) for c in np.linspace(0,tot,9)]
                    row.append((h2,round(min(vals),2)))
                print("   (V) h1",h1,"U(h1+i h2)-U(h1), best c:",row,flush=True)
