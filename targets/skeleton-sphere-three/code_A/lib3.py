# Curated by Paata Ivanisvili
# Floating-point sanity check (not used in the proofs).
import numpy as np
def unit(v): return v/np.linalg.norm(v)
def U(x,A): return sum(np.log(np.linalg.norm(x-a)) for a in A)
def X(x,A):
    s=np.zeros(3)
    for a in A:
        s+= (a-(x@a)*x)/(2-2*x@a)
    return s
def frame(x):
    e=np.eye(3)[np.argmin(np.abs(x))]; e1=unit(e-(e@x)*x); return e1,np.cross(x,e1)
def hess(x,A):
    # Hessian of U on the sphere at x, in frame (e1,e2); U=sum 1/2 log(2-2x.a)
    e1,e2=frame(x); E=np.array([e1,e2]); H=np.zeros((2,2))
    for a in A:
        q=1-x@a; v=E@a
        # f=1/2 log(1-x.a): Hess f = 1/2[ (x.a) I/(q) - v v^T/q^2 ]   (Hess of x.a on sphere = -(x.a) I)
        H+=0.5*((x@a)*np.eye(2)/q-np.outer(v,v)/q**2)
    return H,E
def crit(A,n=60,rng=None):
    pts=[]; 
    i=np.arange(n)+0.5; ph=np.arccos(1-2*i/n); th=np.pi*(1+5**0.5)*i
    S=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)
    for x in S:
        ok=False
        for it in range(60):
            g=-X(x,A); H,E=hess(x,A)
            try: st=np.linalg.solve(H,-(E@g))
            except Exception: break
            l=np.linalg.norm(st)
            if l>0.3: st*=0.3/l
            x=unit(x+E.T@st)
            if l<1e-13: ok=True; break
        if ok and np.linalg.norm(X(x,A))<1e-9 and min(np.linalg.norm(x-a) for a in A)>1e-6:
            if all(np.linalg.norm(x-p)>1e-7 for p in pts): pts.append(x)
    out=[]
    for p in pts:
        H,E=hess(p,A); w,V=np.linalg.eigh(H); out.append((p,w,(E.T@V)))   # columns: eigenvectors in R^3
    return out
