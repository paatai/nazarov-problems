# Curated by Paata Ivanisvili
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, sys, math, time
from scipy.special import eval_gegenbauer, gammaln
from scipy.optimize import linprog
# find a (free, bounded by A), c>=0:  sum_j a_j Sym E1[g_j] - sum c_{l,tau} Sym E_{l,tau} - sign*p_s >= 0 on triangles
d=float(sys.argv[1]); s=float(sys.argv[2]); L=int(sys.argv[3]); dt=float(sys.argv[4]); Tmax=float(sys.argv[5]); ang=float(sys.argv[6]); step=float(sys.argv[7])
w=float(sys.argv[8]) if len(sys.argv)>8 else 0.25   # width of tents for l=1
T1=float(sys.argv[9]) if len(sys.argv)>9 else Tmax
eqmode=len(sys.argv)>10 and sys.argv[10]=='eq'
taus=np.arange(0,Tmax+1e-9,dt); t1=np.arange(0,T1+1e-9,w)
def G(l,c):
    if d==2: return np.cos(l*np.arccos(np.clip(c,-1,1)))
    lam=(d-2)/2
    return eval_gegenbauer(l,lam,c)/math.exp(gammaln(l+2*lam)-gammaln(l+1)-gammaln(2*lam))
def tris(ang,step,shift=0.0):
    T=[]
    # geometric grid in smallest angle
    C=ang*(1+shift*0.3)
    Cs=[]
    while C<math.pi/3:
        Cs.append(C); C=C+min(step,0.35*C)
    Cs.append(math.pi/3)
    for C in Cs:
        m=int(((math.pi-C)/2-C)/step)+2
        Bs=np.linspace(C,(math.pi-C)/2,m)
        # refine near B=C (collinear, isosceles) fine
        for B in Bs:
            T.append((math.pi-B-C,B,C))
    # collinear triples handled as small angles limit: add explicitly near-collinear with ratio
    return np.array(T)
def prep(T):
    A,Bn,C=T.T
    r,q,p=np.sin(A),np.sin(Bn),np.sin(C)   # r opposite to vertex x (angle A)
    nrm=(p*q*r)**(1/3.); p,q,r=p/nrm,q/nrm,r/nrm
    scale=1/((p*q)**(-s)+(p*r)**(-s)+(q*r)**(-s))
    def sym(l,g):
        return ((p*q)**(-s)*g(np.log(p/q))*G(l,np.cos(A))+(p*r)**(-s)*g(np.log(p/r))*G(l,np.cos(Bn))+(q*r)**(-s)*g(np.log(q/r))*G(l,np.cos(C)))*scale
    return sym
T=tris(ang,step); sym=prep(T)
ps=sym(1,lambda t:np.ones_like(t))
cols=[];names=[]
for l in range(L):
    if l==1: continue
    for tau in taus:
        cols.append(sym(l,lambda t:np.cos(tau*t))); names.append((l,round(tau,3)))
ncone=len(cols)
def tent(tau):
    return lambda t: np.sinc(w*t/(2*np.pi))**2*np.cos(tau*t)*w
for tau in t1:
    cols.append(sym(1,tent(tau))); names.append((1,round(tau,3)))
M=np.array(cols).T
nc=ncone; na=M.shape[1]-nc
# variables: c (nc)>=0, a (na) free |a|<=A, A>=0 ; minimize A
cvec=np.zeros(nc+na+1); cvec[-1]=1
# constraint: M_a a - M_c c - ps >=0  -> -M_a a + M_c c <= -ps
Aub=np.hstack([M[:,:nc],-M[:,nc:],np.zeros((len(T),1))]); bub=-ps
Aeq=None;beq=None
if eqmode: Aeq=Aub; beq=bub; Aub=np.zeros((0,nc+na+1)); bub=np.zeros(0)
I=np.eye(na)
Aub=np.vstack([Aub,np.hstack([np.zeros((na,nc)),I,-np.ones((na,1))]),np.hstack([np.zeros((na,nc)),-I,-np.ones((na,1))])]); bub=np.concatenate([bub,np.zeros(2*na)])
bounds=[(0,None)]*nc+[(None,None)]*na+[(0,None)]
t0=time.time()
res=linprog(cvec,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=bounds,method='highs')
print('d',d,'s',s,'L',L,'dt',dt,'Tmax',Tmax,'ang',ang,'tri',len(T),'vars',nc,na,'w',w,'status',res.status,'A=',res.fun,'time',round(time.time()-t0,1),flush=True)
if res.status==0:
    x=res.x; c=x[:nc]; a=x[nc:nc+na]
    top=np.argsort(-c)[:14]
    print(' c:',[(names[i],round(c[i],4)) for i in top if c[i]>1e-7])
    print(' a:',np.round(a,3)[:40])
