# Curated by Paata Ivanisvili
# Theorem 2 for all p at once: largest generalized eigenvalue of (Gram matrix of q on [0,c], Gram matrix of p on [0,c]) in reversed time s=b-t, c=b-a, b=1; q = Tp. Must be <= 1 for every c. usage: n seed trials
import mpmath as mp, random, sys
mp.mp.dps = 60
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
n = int(sys.argv[1]); 
fact = mp.factorial
def setup(mu):
    n=len(mu)
    w=[1/mp.fprod(mu[i]-mu[j] for i in range(n) if i!=j) for j in range(n)]
    return w
def uder(mu,w,k,s):
    return mp.fsum(w[j]*(-mu[j])**k*mp.exp(-mu[j]*s) for j in range(len(mu)))
def gramF(mu,w,c):
    n=len(mu)
    E=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):
            z=mu[i]+mp.conj(mu[j])
            E[i,j]= c if z==0 else (1-mp.exp(-z*c))/z
    A=mp.matrix(n,n)  # rows k: coefficients of u^(k) in e^{-mu_j s}
    for k in range(n):
        for j in range(n): A[k,j]=w[j]*(-mu[j])**k
    return A*E*A.transpose_conj()
def hder(mu,w,b):
    n=len(mu)
    # h(t)=(n-1)! u(t) t^{-(n-1)}; derivatives up to n-1
    U=[uder(mu,w,k,b) for k in range(n)]
    R=[]  # derivatives of t^{-(n-1)}
    v=mp.mpf(1)
    for k in range(n):
        R.append(v*mp.power(b,-(n-1)-k)); v*= -(n-1)-k
    return [fact(n-1)*mp.fsum(mp.binomial(m,i)*U[i]*R[m-i] for i in range(m+1)) for m in range(n)]
def Tcoef(mu,w,b):
    n=len(mu); H=hder(mu,w,b)
    C=mp.matrix(n,n) # C[k,p]= coefficient of s^p in Phi_k(s,b)
    for k in range(n):
        for i in range(k+1):
            C[k,n-1-i]+= mp.binomial(k,i)*H[k-i]/fact(n-1-i)
    return C
def gramQ(C,c):
    n=C.rows
    H=mp.matrix(n,n)
    for i in range(n):
        for j in range(n): H[i,j]=mp.power(c,i+j+1)/(i+j+1)
    return C*H*C.transpose_conj()
def maxgen(GQ,GF):
    GF=(GF+GF.transpose_conj())/2
    for i in range(GF.rows): GF[i,i]=mp.re(GF[i,i])
    L=mp.cholesky(GF)
    Li=L**-1
    M=Li*GQ*Li.transpose_conj()
    M=(M+M.transpose_conj())/2
    return max(mp.eigh(M,eigvals_only=True))
worst=0
for trial in range(int(sys.argv[3]) if len(sys.argv)>3 else 60):
    scale=mp.mpf(random.choice([1,3,6,10,20,40]))
    damp=random.choice([0,0,1])
    mu=[mp.mpc(damp*random.random()*2, scale*(random.random()-0.5)*2) for _ in range(n)]
    w=setup(mu); b=mp.mpf(1)
    C=Tcoef(mu,w,b)
    # check Q(b)=F(b)
    for k in range(n):
        q=mp.fsum(C[k,p] for p in range(n)); assert abs(q-uder(mu,w,k,b))<1e-20
    m=0
    for c in [mp.mpf(i)/12 for i in range(1,13)]:
        g=maxgen(gramQ(C,c),gramF(mu,w,c))
        if g>m: m=g; cm=c
    if m>worst: worst=m; 
    if m>1+1e-12: print("VIOLATION", mp.nstr(m,12), "c=",mp.nstr(cm,4), [mp.nstr(x,5) for x in mu])
print("n",n,"worst ratio",mp.nstr(worst,15))
