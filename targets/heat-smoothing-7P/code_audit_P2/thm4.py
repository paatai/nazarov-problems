# Curated by Paata Ivanisvili
# Theorem 4 (b),(c): derivatives of M_f at 0 for random reversible chains, maximization by Newton in multiprecision; Theorem 4(a): convexity for f >= 0
from mpmath import mp, mpf, matrix, diag, expm, sqrt, log, lu_solve
import random
mp.dps=60; random.seed(8)
def chain(K,cube=None):
    pi=[mpf(random.random())+mpf(1)/5 for _ in range(K)]; s=sum(pi); pi=[x/s for x in pi]
    W=[[0]*K for _ in range(K)]
    for i in range(K):
        for j in range(i): W[i][j]=W[j][i]=mpf(random.random())
    N=matrix(K,K)
    for i in range(K):
        for j in range(K):
            if i!=j: N[i,j]=-W[i][j]/pi[i]; N[i,i]+=W[i][j]/pi[i]
    return pi,W,N
def Mf(f,pi,N,al,sig,start):
    # stationary point of  log E f (Pu)^al Pv - al/2 log E u^2 - 1/2 log E v^2 by fixed point: v ~ P(f (Pu)^al), u ~ P(f (Pu)^(al-1) Pv); then accelerate by iteration
    K=len(pi); P=expm(-sig*N) if sig else mp.eye(K); u=start[:]
    mul=lambda A,x:[sum(A[i,j]*x[j] for j in range(K)) for i in range(K)]
    nr=lambda x:[t/sqrt(sum(pi[i]*x[i]**2 for i in range(K))) for t in x]
    old=None
    for it in range(4000):
        Pu=mul(P,u); v=nr(mul(P,[f[i]*Pu[i]**al for i in range(K)])); Pv=mul(P,v); w=nr(mul(P,[f[i]*Pu[i]**(al-1)*Pv[i] for i in range(K)])); 
        d=max(abs(w[i]-u[i]) for i in range(K)); u=[(w[i]+u[i])/2 for i in range(K)] if al>mpf(7)/10 else w
        if d<mpf(10)**(-48): break
    u=nr(u); Pu=mul(P,u); v=nr(mul(P,[f[i]*Pu[i]**al for i in range(K)])); Pv=mul(P,v)
    return log(sum(pi[i]*f[i]*Pu[i]**al*Pv[i] for i in range(K))),it
def derivs(f,pi,N,al):
    p=2/(1-al); K=len(pi); r=[abs(x)**(p/2) for x in f]; nn=sqrt(sum(pi[i]*r[i]**2 for i in range(K))); r=[x/nn for x in r]
    h=mpf(1)/2000; v=[Mf(f,pi,N,al,k*h,r)[0] for k in range(0,7)]
    # one-sided finite differences of high order through polynomial interpolation
    A=matrix(7,7); b=matrix(7,1)
    for k in range(7):
        b[k]=v[k]
        for j in range(7): A[k,j]=(mpf(k))**j
    c=lu_solve(A,b); return c[1]/h,2*c[2]/h**2,6*c[3]/h**3,r
print("(b): alpha, M'(0) numerical / formula, M''(0) numerical / formula")
for t in range(5):
    K=random.choice([2,3,4]); al=mpf(random.choice(['.2','.5','.65'])); pi,W,N=chain(K); f=[mpf(random.choice([-1,1]))*mpf(random.random()+.3) for _ in range(K)]
    d1,d2,d3,r=derivs(f,pi,N,al); s=[1 if x>0 else -1 for x in f]
    Nr=[sum(N[i,j]*r[j] for j in range(K)) for i in range(K)]; Ns=[s[i]*sum(N[i,j]*s[j]*r[j] for j in range(K)) for i in range(K)]
    e=[(al*Nr[i]+Ns[i])/r[i] for i in range(K)]; m=sum(pi[i]*r[i]**2*e[i] for i in range(K)); var=sum(pi[i]*r[i]**2*e[i]**2 for i in range(K))-m*m
    print(K,mp.nstr(al,3),mp.nstr(d1,12),mp.nstr(-m,12),"|",mp.nstr(d2,10),mp.nstr(2*var/(1-al),10))
print("(c): constant local energy (f chosen so that e is constant: ground state of alpha N + N_s)")
import mpmath
for t in range(5):
    K=random.choice([3,4,5]); al=mpf(random.choice(['.2','.5','.65'])); pi,W,N=chain(K); s=[random.choice([-1,1]) for _ in range(K)]; s[0]=1; s[1]=-1
    # r>0 with alpha N r + s N (s r) = e r. Off-diagonal entries: -J(alpha + s s'), >0 allowed only for opposite signs... use the symmetric form and take the eigenvector if positive
    S=matrix(K,K)
    for i in range(K):
        for j in range(K): S[i,j]=(al*N[i,j]+s[i]*N[i,j]*s[j])*sqrt(pi[i]/pi[j])
    E,Q=mpmath.eigsy(S); ok=False
    for k in range(K):
        r=[Q[i,k]/sqrt(pi[i]) for i in range(K)]
        if all(x>0 for x in r) or all(x<0 for x in r): r=[abs(x) for x in r]; ok=True; break
    if not ok: print("no positive eigenvector, skipped"); continue
    f=[s[i]*r[i]**(1-al) for i in range(K)]; d1,d2,d3,r=derivs(f,pi,N,al); A=[sum(N[i,j]*r[j] for j in range(K))/r[i] for i in range(K)]
    form=al*sum(W[i][j]*r[i]*r[j]*(1+al*s[i]*s[j])*(A[i]-A[j])**2 for i in range(K) for j in range(K) if i!=j)
    print(K,mp.nstr(al,3),"signs",s,"M'' ",mp.nstr(d2,5),"M''' numerical",mp.nstr(d3,10),"formula",mp.nstr(form,10))
