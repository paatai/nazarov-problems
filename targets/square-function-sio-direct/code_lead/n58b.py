# Curated by Paata Ivanisvili
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
import numpy as np, sys, math, time
from scipy.special import loggamma, gammasgn, gammaln
from scipy.optimize import linprog
# pure null form N>= t*W for all l != 1 and for l=1, tau>=T  (b irrelevant, by homogeneity)
d=float(sys.argv[1]); s=float(sys.argv[2]); n=int(sys.argv[3]); lmax=int(sys.argv[4]); tmax=float(sys.argv[5]); T=float(sys.argv[6]); eps1=float(sys.argv[7]) if len(sys.argv)>7 else 0.0; eps2=float(sys.argv[8]) if len(sys.argv)>8 else 0.0
def Cs(c):
    if abs(c-round(c))<1e-12 and c<0.5: return 0.0,0.0
    return gammasgn(d/2-c)*gammasgn(c),(gammaln(d/2-c)-gammaln(c))
ls=[0]+list(range(1,40))+[int(x) for x in np.unique(np.round(np.geomspace(40,lmax,18)))]
taus=np.concatenate([[0.01],np.arange(0.1,2,0.1),np.arange(2,12,0.25),np.arange(12,30,1),np.geomspace(30,tmax,18)])
LL=[(l,t) for l in ls for t in taus if (l!=1 or t>=T)]
Larr=np.array([x[0] for x in LL],float); Tarr=np.array([x[1] for x in LL]); eta=Tarr/2
cache={}
def lg(b):
    k=round(b,10)
    if k not in cache: cache[k]=loggamma((Larr+s)/2-b+1j*eta)-loggamma((Larr+d-s)/2+b-1j*eta)
    return cache[k]
H=(s+1)/2
ref=np.real(lg(0.0)+lg(H)); C0=Cs(max((s-1)/2,0.3))[1]
def e(a,b):
    c=s-a-b
    if abs(a-b)<1e-12: return np.zeros(len(LL))
    sg,lc=Cs(c)
    if sg==0: return np.zeros(len(LL))
    return 2*Tarr*sg*np.imag(np.exp(lg(a)+np.conj(lg(b))-ref+lc-C0))
def fam1(a,b,c): return e(a,b)+e(b,c)+e(c,a)
def m2(a,b,c): return (a+b-2*c-2)*e(a,b)-b*e(a,b+1)+b*e(a-1,b+1)-a*e(a+1,b)+a*e(a+1,b-1)
def fam2(a,b,c): return m2(a,b,c)+m2(b,c,a)+m2(c,a,b)
cols=[]
def tri(tot,eps):
    for i in range(n+1):
        for j in range(i+1,n+1):
            k=n-i-j
            if k>j: yield [-eps+x*(tot+3*eps)/n for x in (i,j,k)]
for u,v,w in tri(H,eps1): cols.append(fam1(H-u,H-v,H-w))
for u,v,w in tri(s/2,eps2): cols.append(fam2(s/2-u,s/2-v,s/2-w))
M=np.array(cols).T; M=M/np.abs(M).max(axis=0)
rs=np.sqrt((M**2).sum(axis=1)); R=M/rs[:,None]
cs=np.sqrt((R**2).sum(axis=0)); R=R/cs
U,S,Vt=np.linalg.svd(R,full_matrices=False)
r=(S>1e-10*S[0]).sum(); U=U[:,:r]*np.sqrt(len(LL))
W=np.abs(U).max(axis=1)
A=U/W[:,None]
t0=time.time()
res=linprog(np.r_[np.zeros(r),-1],A_ub=np.hstack([-A,np.ones((len(LL),1))]),b_ub=np.zeros(len(LL)),bounds=[(-1,1)]*r+[(None,None)],method='highs')
print('d',d,'s',s,'n',n,'T',T,'cols',M.shape[1],'rank',r,'t* = %.5g'%(-res.fun),'time',round(time.time()-t0,1),flush=True)
val=A@res.x[:-1]; idx=np.argsort(val)[:10]
print('  tight',[(LL[i][0],round(float(LL[i][1]),3)) for i in idx])
