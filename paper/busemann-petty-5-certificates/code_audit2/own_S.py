# Curated by Paata Ivanisvili
"""Paper audit 2: own test of condition (S), written from the text of the paper only.  Exact arithmetic with integers.
   l = 4, 6, ..., L: Sylvester's criterion for M_l (row and column 0 multiplied by the denominator of nu_l).
   l > L: lambda_l^-1 M_l = T1 + p1 (e tau^T + tau e^T) - Z p2 e e^T + mu (T0 + p1 (e sigma^T + sigma e^T) + eta p2 e e^T),
   p1 = nu_l in [-|nu_L|,|nu_L|], p2 = nu_l^2 in [0,nu_L^2], mu = 1/lambda_l in [0,1/lambda_L].  The matrix is affine in (p1,p2) and affine in mu;
   the cone of the positive definite matrices is convex; so it is enough to test the 8 vertices of the box.     Usage: own_S.py certs_nN.txt"""
import sys
from fractions import Fraction as F
tok=[x for line in open(sys.argv[1]) if not line.startswith('#') for x in line.split()]
pos=0
def nxt():
    global pos; pos+=1; return tok[pos-1]
fl=lambda:F(float(nxt()))                       # float() rounds the decimal number to the nearest binary64 number
def minors(M):                                   # leading principal minors by fraction-free elimination (Bareiss)
    n=len(M); M=[r[:] for r in M]; prev=1; out=[]
    for k in range(n):
        out.append(M[k][k])
        if M[k][k]<=0: return out
        for i in range(k+1,n):
            for j in range(k+1,n): M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])/prev
        prev=M[k][k]
    return out
pd=lambda M:all(x>0 for x in minors(M)) and len(minors(M))==len(M)
def sub(M,k): return [[M[i][j] for j in range(4) if j!=k] for i in range(4) if i!=k]
good=N=0; Ls={}
while pos<len(tok):
    n,_,e,ni,nj,nm=(int(nxt()) for _ in range(6)); c1,c2,r,R=(fl() for _ in range(4)); a=[int(nxt()) for _ in range(4)]
    T0=[[fl() for _ in range(4)] for _ in range(4)]; T1=[[fl() for _ in range(4)] for _ in range(4)]; sg=[fl() for _ in range(4)]; ta=[fl() for _ in range(4)]; eta,Z,_,_,_,_=(fl() for _ in range(6))
    om=[(fl(),fl(),fl())[2] for _ in range(ni)]; [fl() for _ in range(2*nj)]; [nxt() for _ in range(3*nm)]
    ok=all(T0[i][j]==T0[j][i] and T1[i][j]==T1[j][i] for i in range(4) for j in range(4)) and Z>0 and min(om+[F(0)])>=0
    def M(l,nu):
        lam=l*(l+n-2); A=[[T0[i][j]+lam*T1[i][j] for j in range(4)] for i in range(4)]
        for j in range(4):
            x=nu*(sg[j]+lam*ta[j]); A[0][j]+=x; A[j][0]+=x
        A[0][0]+=(eta-Z*lam)*nu*nu; return A
    nu=F(-1,n-1); A=M(2,nu); A[0][0]+=sum(om,F(0)); ok=ok and pd(sub(A,1)) and pd(sub(T0,0))
    l=2; L=32; done=False
    while ok and not done and L<=65536:
        while l<L and ok:
            nu=-nu*F(l+1,l+n-1); l+=2; ok=pd(M(l,nu))
        lam=F(L*(L+n-2)); done=True
        for mu in (F(0),1/lam):
            for p1 in (abs(nu),-abs(nu)):
                for p2 in (F(0),nu*nu):
                    A=[[T1[i][j]+mu*T0[i][j] for j in range(4)] for i in range(4)]
                    for j in range(4):
                        x=p1*(ta[j]+mu*sg[j]); A[0][j]+=x; A[j][0]+=x
                    A[0][0]+=p2*(mu*eta-Z); done=done and pd(A)
        if not done: L*=2
    N+=1; good+=ok and done; Ls[L]=Ls.get(L,0)+1
    if not(ok and done): print('set',N,'FAILED, l =',l)
print('n =',n,': condition (S) proved for',good,'of',N,'sets; number of sets for each L:',dict(sorted(Ls.items())))
