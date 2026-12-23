# Curated by Paata Ivanisvili
"""Extended integer null forms. Alternants a(u,v,w), u+v+w=H, integers (negative allowed), times S in sum_k ((e1^2-4e2)/e3)^k Sym_{H-3+k}."""
from fractions import Fraction as Fr
import numpy as np, itertools, math
from polys import padd, pmul, ev
def norm(t):
    # alternant a(t): sort with sign
    t=list(t); s=1
    for i in range(3):
        for j in range(2-i):
            if t[j]>t[j+1]: t[j],t[j+1]=t[j+1],t[j]; s=-s
    if t[0]==t[1] or t[1]==t[2]: return None,0
    return tuple(t),s
def mult(comb,mono):
    """comb: dict triple->coef; mono: list of (exponent shift, coef) = symmetric function written as sum of monomials"""
    r={}
    for t,c in comb.items():
        for m,k in mono:
            u,s=norm((t[0]+m[0],t[1]+m[1],t[2]+m[2]))
            if s: r[u]=r.get(u,0)+s*c*k
    return {k:v for k,v in r.items() if v!=0}
e1=[((1,0,0),1),((0,1,0),1),((0,0,1),1)]
e2=[((1,1,0),1),((0,1,1),1),((1,0,1),1)]
e3=[((1,1,1),1)]; e3i=[((-1,-1,-1),1)]
D4=[((2,0,0),1),((0,2,0),1),((0,0,2),1),((1,1,0),-2),((0,1,1),-2),((1,0,1),-2)]  # e1^2-4e2
V={(0,1,2):1}
def basis(H,K):
    """list of (label, comb) for S = (D4/e3)^k e1^a e2^b, a+2b=H-3+k, and for k=0 also e3 powers"""
    out=[]
    for k in range(K+1):
        deg=H-3+k
        for c in range((deg//3 if k==0 else 0)+1):
            for b in range((deg-3*c)//2+1):
                a=deg-3*c-2*b; q=dict(V)
                for _ in range(a): q=mult(q,e1)
                for _ in range(b): q=mult(q,e2)
                for _ in range(c): q=mult(q,e3)
                for _ in range(k): q=mult(mult(q,D4),e3i)
                assert all(sum(t)==H for t in q)
                out.append(((k,a,b,c),q))
    return out
class Ext:
    """values of E(u,v)/(|G_{-K}|^2 eta c(H)) at given l,e ; d=None means d=infinity (n=l)"""
    def __init__(self,H,d,K):
        self.H,self.K=H,K; self.d=None if d is None else Fr(d)
        self.dl=None if d is None else Fr(d)/2
    def ratio(self,n):
        H=self.H
        if n<2: return Fr(0)
        v=Fr(1)
        for k in range(n,H): v*=(k-1)*(1 if self.d is None else (self.dl-k))
        for k in range(H,n): v/=(k-1)*(1 if self.d is None else (self.dl-k))
        return v
    def table(self,l,e):
        """dict of E(u,v) for -K<=u<v<=H+2K"""
        H,K=self.H,self.K; x=Fr(l-1,2); e=Fr(e); top=H+2*K
        def a(j):
            if self.d is None: return x+j,Fr(1)
            y=x+self.dl+1
            return (x+j)*(y-j-1)+e, (y-j-1)-(x+j)
        A={j:a(j) for j in range(-K,top)}
        ab={j:A[j][0]**2+e*A[j][1]**2 for j in A}
        res={}; pre=Fr(1)
        for u in range(-K,top):
            re,im=Fr(1),Fr(0)
            for v in range(u+1,top+1):
                ar,ai=A[v-1]; re,im=re*ar-e*im*ai, re*ai+im*ar
                if u+v<=H+K: res[(u,v)]=pre*im*self.ratio(u+v)
            pre*=ab[u]
        return res
    def N(self,tab,comb):
        s=Fr(0)
        for (u,v,w),c in comb.items(): s+=c*(tab[(u,v)]+tab[(v,w)]-tab[(u,w)])
        return s
if __name__=="__main__":
    # check of growth condition: F=(RC-1) S R^{1-H} = O(1/T)
    import sympy as sp
    T,C,h=sp.symbols('T C h'); R=T-C
    for H in (4,5,6):
        for (k,a,b,c),q in basis(H,2):
            E1=T+R;E2=1+R*T;E3=R
            S=((E1**2-4*E2)/E3)**k*E1**a*E2**b*E3**c
            f=sp.cancel(((R*C-1)*S*R**(1-H)).subs(T,1/h))
            assert sp.limit(f,h,0)==0
    print("growth ok")
