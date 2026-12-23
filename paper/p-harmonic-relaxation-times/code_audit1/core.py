import numpy as np, math, random
def phi(x,p): return np.sign(x)*np.abs(x)**(p-1)
def pmean(vals,p):
    vals=np.asarray(vals,float)
    if p==2 or len(vals)<=2: return float(vals.mean())
    lo,hi=float(vals.min()),float(vals.max())
    if hi-lo<1e-300: return lo
    for _ in range(200):
        m=(lo+hi)/2
        if m<=lo or m>=hi: break
        if phi(m-vals,p).sum()>0: hi=m
        else: lo=m
    return (lo+hi)/2
class G:
    def __init__(s,n,B,edges):
        s.n=n; s.B=set(B); s.I=[v for v in range(n) if v not in s.B]
        s.N=[[] for _ in range(n)]
        for a,b in edges:
            if a in s.B and b in s.B: continue
            s.N[a].append(b); s.N[b].append(a)
        s.N=[np.array(sorted(set(x)),int) for x in s.N]
        s.EI=sum(1 for a in s.I for b in s.N[a] if b not in s.B)//2
        s.nI=len(s.I); s.D=max(1.0,2*s.EI/s.nI)
    def M(s,f,u,p): return pmean(f[s.N[u]],p)
def theta(p): return max(0.0,(3-p)/(p-1))
def solve(g,p,bval,lam=0.0,f0=None,tol=1e-13,maxit=200000,start=None):
    """solve F=MF+lam on I, F=bval on B by monotone Gauss-Seidel sweeps with extrapolation-free iteration"""
    f=np.zeros(g.n); 
    for b in g.B: f[b]=bval[b]
    if start is not None: f[:]=start
    for it in range(maxit):
        d=0.0
        for u in g.I:
            y=g.M(f,u,p)+lam; d=max(d,abs(y-f[u])); f[u]=y
        if d<tol*max(1.0,abs(f).max()): return f
    return f
