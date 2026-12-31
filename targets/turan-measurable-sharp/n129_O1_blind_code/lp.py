# Curated by Paata Ivanisvili
"""N129 O1 blind reconstruction: C_N(L,beta) by linear programming (d=2 pi).  For a set E (union of arcs) and a point t: maximum of R(t) over the real
trigonometric polynomials R with frequencies N/2, N/2-1, ... , |R|<=1 on a grid of E."""
import numpy as np, sys
from scipy.optimize import linprog
from numpy.polynomial.chebyshev import Chebyshev
rng=np.random.default_rng(1); pi=np.pi
T=lambda N,x: np.cosh(N*np.arccosh(np.maximum(x,1)))
def basis(N,y): f=np.arange(N/2,-1e-9,-1); return np.concatenate([[np.cos(k*y) for k in f],[np.sin(k*y) for k in f if k>0]]).T
def sup(N,arcs,t,n=160):
    y=np.concatenate([ (a+b)/2+(b-a)/2*np.cos(np.linspace(0,pi,n)) for a,b in arcs]); A=basis(N,y); r=linprog(-basis(N,np.array([t]))[0],A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(y)),bounds=(None,None),method='highs'); return -r.fun
def const(N,L,b):
    if L<=2*pi: return T(N,np.sin((2*L-b)/4)/np.sin(b/4)) if b>=2*L-2*pi else T(N,1/np.sin(b/4))
def randset(L,b,m):
    """m gaps of total length L-b, random positions in [0,L]"""
    g=rng.dirichlet(np.ones(m)*rng.choice([.3,1,3]))*(L-b); e=rng.dirichlet(np.ones(m+1)*rng.choice([.3,1,3]))*b; x=0; A=[]
    for i in range(m+1): A.append((x,x+e[i])); x+=e[i]+(g[i] if i<m else 0)
    return [(a,c) for a,c in A if c-a>1e-3],[(A[i][1],A[i+1][0]) for i in range(m)]
if __name__=="__main__":
    worst={}
    for N in (1,2,3,4):
        w=0
        for k in range(700):
            L=rng.uniform(.3,2*pi); b=L*rng.uniform(.08,.98); A,G=randset(L,b,rng.integers(1,4)); b=sum(c-a for a,c in A); C=const(N,L,b)
            for (a,c) in G:
                for t in np.linspace(a,c,7):
                    v=sup(N,A,t,60)/C
                    if v>w: w=v; arg=(L,b,A,t)
        print("N=%d: largest quotient sup|p|/T_N(...) over 700 random sets: %.6f at L=%.3f beta=%.3f t=%.3f"%(N,w,arg[0],arg[1],arg[3]),[tuple(round(z,3) for z in q) for q in arg[2]],flush=True)
