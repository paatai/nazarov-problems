r"""Curated by Paata Ivanisvili.  Checks for constructor_A.md (laguerre-gaps, N134); evidence only, no proof uses them.
Vectors in l^2: c_k = (d_{k-m})_{m<=k}, d_i = L_i^{(-1)}(a) (coefficients of exp(-aw/(1-w))); value at the end point a = sum of the entries.
(1) Theorem 1: L_m(x)^2 <= int_0^inf e^{-s} L_m(x+s)^2 ds (= sum_{i<=m} d_i(x)^2).
(2) duality: ||r_{J,k}||^2 * dist(e_0, span{x_j : j in I})^2 = 1, I = k-([0,k)\J), x_j = (E_{j-m})_{m<=j}, E_j = L_j^{(-1)}(-a).
(3) |theta(J,k;a)| <= 1 for initial runs J = {0..p} and for one missing index; and whenever <r,L_i>_a <= 0 for all missing i < k.
(4) explicit matrix -G'(a): entries >= 0 and LDL^T pivots > 0 (k = 60 and k = 130)."""
import random
from mpmath import mp, mpf, sqrt, matrix, lu_solve, nstr
def dE(a,K):
    d=[mpf(1)]; E=[mpf(1)]
    for m in range(1,K+1):
        d.append(-a*sum(j*d[m-j] for j in range(1,m+1))/m); E.append(a*sum(j*E[m-j] for j in range(1,m+1))/m)
    return d,E
def residual(a,J,k):
    d,E=dE(a,k); vec=lambda j:[d[j-m] if m<=j else mpf(0) for m in range(k+1)]
    es=[]
    for j in J:
        w=vec(j)
        for e in es: c=sum(p*q for p,q in zip(w,e)); w=[p-c*q for p,q in zip(w,e)]
        nr=sqrt(sum(p*p for p in w)); es.append([p/nr for p in w])
    r=vec(k)
    for e in es: c=sum(p*q for p,q in zip(r,e)); r=[p-c*q for p,q in zip(r,e)]
    n2=sum(p*p for p in r); return sum(r)/sqrt(n2), n2, [sum(p*q for p,q in zip(r,vec(i))) for i in range(k) if i not in J]
def dualdist(a,I):
    _,E=dE(a,max(I)); G=lambda m,n: sum(E[m-i]*E[n-i] for i in range(min(m,n)+1))/(E[m]*E[n])
    A=matrix(len(I),len(I))
    for i,m in enumerate(I):
        for j,n in enumerate(I): A[i,j]=G(m,n)
    return 1-sum(lu_solve(A,matrix([1]*len(I))))
mp.dps=40; rnd=random.Random(7)
w=mpf(0)
for m in range(0,41):
    for x in (mpf('0.01'),mpf('0.1'),mpf(1),mpf(3),mpf(10),mpf(40),mpf(150)):
        d,_=dE(x,m); s=sum(d); w=max(w,s*s/sum(q*q for q in d))   # L_m(x) = sum_{i<=m} d_i(x)
print('(1) max of L_m(x)^2 / int e^{-s}L_m(x+s)^2 ds over m<=40 and 7 values of x:',nstr(w,12))
z=mpf(0); wr=mpf(0); wm=mpf(0); sc=0; sv=0
for t in range(400):
    k=rnd.randint(1,14); J=sorted(rnd.sample(range(k),rnd.randint(0,k))); a=mpf(rnd.choice(['0.05','0.4','1','3','8','25']))*mpf(rnd.uniform(.6,1.4))
    th,n2,sg=residual(a,J,k); I=[k-i for i in range(k) if i not in J]
    if I: z=max(z,abs(n2*dualdist(a,I)-1))
    if J==list(range(len(J))): wr=max(wr,abs(th))
    if len(I)==1: wm=max(wm,abs(th))
    if I and all(s<=0 for s in sg): sc+=1; sv+=abs(th)>1
for t in range(300):
    k=rnd.randint(2,24); a=mpf(rnd.choice(['0.05','0.4','1','3','8','25','80']))*mpf(rnd.uniform(.6,1.4))
    wr=max(wr,abs(residual(a,list(range(rnd.randint(0,k))),k)[0])); wm=max(wm,abs(residual(a,[i for i in range(k) if i!=rnd.randrange(k)],k)[0]))
print('(2) duality, max |product - 1| over 400 random (J,k,a):',nstr(z,3))
print('(3) max |theta|: initial runs',nstr(wr,10),'; one missing index',nstr(wm,10),f'; sign condition held in {sc} cases, violations {sv}')
def pivots(a,k,dps):
    mp.dps=dps; a=mpf(a); E=[mpf(1),a]
    for m in range(2,k+1): E.append(((2*(m-1)+a)*E[m-1]-(m-2)*E[m-2])/m)
    L=[mpf(1)]; S=[mpf(1)]
    for m in range(1,k+1): L.append(L[-1]+E[m]); S.append(S[-1]+E[m]**2)
    nu=[mpf(0)]+[L[m-1]/E[m] for m in range(1,k+1)]
    A=[[None]*(k+1) for _ in range(k+1)]; neg=False
    for m in range(1,k+1):
        for n in range(1,m+1):
            g=S[m]/E[m]**2 if m==n else 1+(m*nu[n]-n*nu[m])/(m-n)
            q=(1+nu[m]+nu[n])*g-(1+nu[m])*(1+nu[n]) if m==n else (m*nu[n]*(1+nu[n])-n*nu[m]*(1+nu[m]))/(m-n)
            A[m][n]=A[n][m]=q; neg|=q<=0
    ok=True
    for j in range(1,k+1):
        d=A[j][j]
        if d<=0: ok=False; break
        for i in range(j+1,k+1):
            f=A[i][j]/d
            for l in range(j+1,i+1): A[i][l]-=f*A[l][j]
            for l in range(j+1,i+1): A[l][i]=A[i][l]
    return ok,not neg
for k,dps,aa in ((60,400,('0.05','0.5','2','10','40','200')),(130,600,('0.3','1.5','5','40'))):
    print(f"(4) k={k}:",'; '.join(f'a={a}: pivots>0 {o}, entries>0 {e}' for a in aa for o,e in [pivots(a,k,dps)]),flush=True)
