# Curated by Paata Ivanisvili.
# Remark 4.4 (1): best constant of the argument in Section 4, exact maximization over q (evidence only)
import numpy as np
from scipy.optimize import brentq, minimize_scalar
# exact maximization over x for given t, B=2 : maximize g(x)= -2(a+b)x - 2 b t y(x), y as small as allowed
def inner(a,b,t,B=2.0):
    # case A: constraint |p-q|<=2 active: 2x+2ty = -(3-t^2-B) =: -c , on the line, inside the disc x^2+y^2<=B
    c=3-t*t-B; best=-np.inf
    # candidates: extreme points of feasible set {x^2+y^2<=B, x>=-1, 2x+2ty>=-c}; the objective is linear -> vertices or tangent point of the circle
    cand=[]
    # tangent point on circle for direction -(a+b, b t)
    d=np.array([-(a+b),-b*t]); d/=np.linalg.norm(d); cand.append(d*np.sqrt(B))
    # line ∩ circle
    n=np.array([2,2*t]); nn=np.linalg.norm(n); dist=-c/nn
    if abs(dist)<=np.sqrt(B):
        base=n/nn*dist; perp=np.array([-n[1],n[0]])/nn; h=np.sqrt(B-dist**2); cand+= [base+h*perp, base-h*perp]
    # x=-1 ∩ line, x=-1 ∩ circle
    if t>0: cand.append(np.array([-1,(-c+2)/(2*t)]))
    cand+=[np.array([-1,np.sqrt(B-1)]),np.array([-1,-np.sqrt(B-1)])]
    for q in cand:
        if q@q<=B+1e-12 and q[0]>=-1-1e-12 and 2*q[0]+2*t*q[1]>=-c-1e-12:
            best=max(best,(a+b)**2+(b*t)**2+B-2*(a+b)*q[0]-2*b*t*q[1])
    return best
def sup2(a,b):
    T=np.linspace(0,1,2001); v=np.array([max(inner(a,b,t,B) for B in (2.0,)) for t in T]); i=v.argmax()
    lo,hi=T[max(i-1,0)],T[min(i+1,2000)]
    r=minimize_scalar(lambda t:-inner(a,b,t),bounds=(lo,hi),method='bounded',options=dict(xatol=1e-10)); return max(v[i],-r.fun),(T[i]**2+1)
print("(14/25,7/25):",sup2(.56,.28))
def val(b):
    a=brentq(lambda a:sup2(a,b)[0]-4,.5,.65,xtol=1e-9); return np.sqrt(a*a+2*a*b),a,sup2(a,b)[1]
best=max((val(b)[0],b) for b in np.linspace(.24,.30,13)); print(best)
bs=np.linspace(best[1]-.006,best[1]+.006,13); best=max((val(b)[0],b) for b in bs); print(best,val(best[1]))
