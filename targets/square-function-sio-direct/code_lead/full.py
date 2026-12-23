# Curated by Paata Ivanisvili
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, sys, math, time
from scipy.special import loggamma, gammasgn, gammaln
from scipy.optimize import linprog
# complete family of null forms with N_l(0)=0:  N=L_x[R lam1 + (L_y-L_z-2) lam2]
d=float(sys.argv[1]); s=float(sys.argv[2]); n=int(sys.argv[3]); lmax=int(sys.argv[4]); tau0=float(sys.argv[5]); mode=sys.argv[6]; tmax=float(sys.argv[7]) if len(sys.argv)>7 else 400
eps=float(sys.argv[8]) if len(sys.argv)>8 else 0.0
def C(c):
    if abs(c-round(c))<1e-12 and c<0.5: return 0.0
    return gammasgn(d/2-c)*gammasgn(c)*math.exp(gammaln(d/2-c)-gammaln(c))
ls=[0]+list(range(1,25))+[int(x) for x in np.unique(np.round(np.geomspace(25,lmax,16)))]
taus=np.concatenate([[0.01,0.05,0.1,0.2,0.35,0.5,0.75,1,1.25,1.5,1.75,2,2.25,2.5,2.75,3,3.5,4,4.5,5,5.5,6,7,8,9,10,12,15,18,22,27,33,40,50,65,80,100,130,180,250,400,800,1600]]); taus=taus[taus<=tmax]
LL=[(l,t) for l in ls for t in taus]
Larr=np.array([x[0] for x in LL],float); Tarr=np.array([x[1] for x in LL]); eta=Tarr/2
cache={}
def lg(b):
    k=round(b,10)
    if k not in cache: cache[k]=loggamma((Larr+s)/2-b+1j*eta)-loggamma((Larr+d-s)/2+b-1j*eta)
    return cache[k]
ref=2*np.real(lg(s/3+0.011))
def e(a,b):
    c=s-a-b
    if abs(a-b)<1e-12: return np.zeros(len(LL))
    return 2*Tarr*C(c)*np.imag(np.exp(lg(a)+np.conj(lg(b))-ref))
def fam1(a,b,c): return e(a,b)+e(b,c)+e(c,a)
def m2(a,b,c): return (a+b-2*c-2)*e(a,b)-b*e(a,b+1)+b*e(a-1,b+1)-a*e(a+1,b)+a*e(a+1,b-1)
def fam2(a,b,c): return m2(a,b,c)+m2(b,c,a)+m2(c,a,b)
cols=[];names=[]
H=(s+1)/2
if '1' in mode:
    # a=H-u, u+v+w=H, u,v,w>=-eps
    tot=H+3*eps
    for i in range(n+1):
        for j in range(i+1,n+1):
            k=n-i-j
            if k<=j: continue
            u,v,w=[-eps+x*tot/n for x in (i,j,k)]
            cols.append(fam1(H-u,H-v,H-w)); names.append((1,round(H-u,3),round(H-v,3),round(H-w,3)))
if '2' in mode:
    tot=s/2+3*eps
    for i in range(n+1):
        for j in range(i+1,n+1):
            k=n-i-j
            if k<=j: continue
            u,v,w=[-eps+x*tot/n for x in (i,j,k)]
            cols.append(fam2(s/2-u,s/2-v,s/2-w)); names.append((2,round(s/2-u,3),round(s/2-v,3),round(s/2-w,3)))
M=np.array(cols).T
keep=(Larr!=1)|(Tarr>=tau0)
R=M[keep]; 
b=2*Tarr*np.imag(np.exp(lg(0.0)+np.conj(lg(H))-ref)); b=b[keep]
rs=np.abs(R).max(axis=1)
R=R/rs[:,None]; bb=np.abs(b)/rs
bb=np.minimum(bb,1.0)
cs=np.abs(R).max(axis=0); R=R/cs
m=R.shape[1]
cv=np.zeros(m+1); cv[-1]=-1
# maximize t: R a >= t*bbn , |a|<=1 ; use bb normalised
A=np.hstack([-R,bb[:,None]])
t0=time.time()
res=linprog(cv,A_ub=A,b_ub=np.zeros(R.shape[0]),bounds=[(-1,1)]*m+[(0,None)],method='highs',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
print('d',d,'s',s,'mode',mode,'n',n,'lmax',lmax,'tau0',tau0,'cols',m,'rows',R.shape[0],'status',res.status,'t* =',-res.fun if res.status==0 else None,'min bb',bb.min(),'time',round(time.time()-t0,1),flush=True)
if res.status==0 and -res.fun>1e-9:
    x=res.x[:-1]; val=R@x-bb*res.x[-1]; idx=np.argsort(val/np.maximum(bb,1e-300))[:12]; K=[LL[i] for i in np.where(keep)[0]]
    print('  tight',[(K[i][0],float(K[i][1])) for i in idx])
    print('  coef',[(names[i],float('%.3g'%x[i])) for i in np.argsort(-abs(x))[:8]])
