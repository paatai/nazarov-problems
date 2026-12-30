# Curated by Paata Ivanisvili
"""Exact rational certificate: Conjecture 5 fails on X={-1,1}^2 for alpha=1.

f = x1x2 - (3(x1+x2)+1)/1000.  M(s) = log max_{u>=0} ||P_s f P_s u||/||u||, P_s = e^{-sN}, r = e^{-s}.
For r_- r_+ = r_0^2 (s_0 is the midpoint of s_-, s_+) we verify in exact arithmetic
  (1) an explicit u >= 0 with ||T_0 u||^2 >= L0 ||u||^2,
  (2) L I - T^2 = S + Nn with S positive semidefinite, Nn entrywise >= 0, for r_- (L = Lm) and r_+ (L = Lp); so
      ||T u||^2 <= L ||u||^2 for all u >= 0,
  (3) Lm * Lp < L0^2.
Hence 2 M(s_0) > M(s_-) + M(s_+), so M is not convex."""
from fractions import Fraction as F
import itertools, math
pts=[(1,1),(-1,1),(1,-1),(-1,-1)]
eps=F(1,1000)
f=[F(a*b)-eps*(3*(a+b)+1) for a,b in pts]
def P(r):   # kernel of e^{-sN}, product of (1+r)/2, (1-r)/2
    k=lambda a,b:(1+r)/2 if a==b else (1-r)/2
    return [[k(p[0],q[0])*k(p[1],q[1]) for q in pts] for p in pts]
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def Tsq(r):
    p=P(r); T=mul(mul(p,[[f[i] if i==j else F(0) for j in range(4)] for i in range(4)]),p); return mul(T,T)
def psd(S):  # exact LDL^T without pivoting; all pivots > 0 (positive definite)
    S=[row[:] for row in S]; n=len(S)
    for k in range(n):
        if S[k][k]<=0: return False
        for i in range(k+1,n):
            c=S[i][k]/S[k][k]
            for j in range(k,n): S[i][j]-=c*S[k][j]
    return True
def quad(A,u): return sum(u[i]*A[i][j]*u[j] for i in range(4) for j in range(4))
rm,r0,rp=F(7,25),F(4,15),F(16,63)
assert rm*rp==r0*r0
if __name__=="__main__":
    import numpy as np
    out={}
    for name,r in (("minus",rm),("zero",r0),("plus",rp)):
        A=Tsq(r); An=np.array([[float(x) for x in row] for row in A])
        best=(-1,None)
        for k in range(1,5):
            for S in itertools.combinations(range(4),k):
                w,V=np.linalg.eigh(An[np.ix_(S,S)])
                for j in range(k):
                    v=V[:,j]*(1 if V[:,j].sum()>0 else -1)
                    if v.min()>-1e-12 and w[j]>best[0]:
                        u=np.zeros(4); u[list(S)]=v; best=(w[j],u)
        out[name]=(r,A,best)
    # (1)
    r,A,(lam,u)=out["zero"]; ur=[F(int(round(x*10**6)),10**6) for x in u]; assert min(ur)>=0
    L0=quad(A,ur)/sum(x*x for x in ur)
    print("u =",[str(x) for x in ur]," ||T_0u||^2/||u||^2 = L0 =",float(L0)," float max",lam)
    # (2)
    L={}
    for name in ("minus","plus"):
        r,A,(lam,u)=out[name]
        Lr=F(int(math.ceil(lam*10**10))+20,10**10)
        B=[[ (Lr if i==j else F(0))-A[i][j] for j in range(4)] for i in range(4)]
        # index 0 = point (1,1) where u=0.  S_{0j}: j=1,2 keep B; S_{03} lowered so that S_0. is orthogonal to u
        ur=[F(int(round(x*10**6)),10**6) for x in u]
        s03=-(B[0][1]*ur[1]+B[0][2]*ur[2])/ur[3]
        Nn=[[F(0)]*4 for _ in range(4)]; Nn[0][3]=Nn[3][0]=B[0][3]-s03
        S=[[B[i][j]-Nn[i][j] for j in range(4)] for i in range(4)]
        order=[0,1,2,3]
        ok=psd(S); print(name,"r =",r,"L =",Lr,"float max",lam,"| B03 =",float(B[0][3]),"Nn03 =",float(Nn[0][3]),"nonneg:",Nn[0][3]>=0,"S positive definite:",ok)
        assert ok and Nn[0][3]>=0
        L[name]=Lr
    # (3)
    d=L["minus"]*L["plus"]-L0*L0
    print("Lm*Lp - L0^2 =",float(d)," negative:",d<0)
    assert d<0
    print("bound: M(s_-)+M(s_+)-2M(s_0) <=",0.5*math.log(float(L["minus"]*L["plus"]/(L0*L0))),"; s_-,s_0,s_+ =",[-math.log(float(x)) for x in (rm,r0,rp)])
    print("CERTIFIED: M_f is not convex for alpha=1 on {-1,1}^2")
