# Curated by Paata Ivanisvili
# O(2)-symmetric certificate of degree <= 4. Elements are pairs (Re,Im) of polynomials in x (0..9) and xi (10..13).
from poly import *; import numpy as np, scipy.sparse as sp, time, sys
from fractions import Fraction as Fr
def setup(one, two=None):
    """builds all constraint polynomials and symmetric bases with exact small integers/fractions (coefficients of type(one))"""
    conv=lambda f: one*f if not isinstance(one,float) else float(f)
    X=[Pol.var(i,one) for i in range(NV)]; XI=[Pol.var(10+i,one) for i in range(4)]
    return X,XI
F1=Fr(1)
X=[Pol.var(i,F1) for i in range(NV)]; XI=[Pol.var(10+i,F1) for i in range(4)]
ZERO=Pol(); ONE=Pol({():F1})
T=X[0]; p=X[1:4]; Dm=[[X[IDX[min(i,j),max(i,j)]] for j in range(3)] for i in range(3)]
kap=-T-(Dm[0][0]+Dm[1][1]+Dm[2][2]); z=ONE-T; w=ONE*Fr(7)-z-kap
B=[[None]*4 for _ in range(4)]; B[0][0]=z
for i in range(3):
    B[0][i+1]=p[i]; B[i+1][0]=p[i]
    for j in range(3): B[i+1][j+1]=(ONE*Fr(2) if i==j else ZERO)-Dm[i][j]
pp=p[0]*p[0]+p[1]*p[1]+p[2]*p[2]; q4=kap*z-pp*Fr(1,2)
nrm=T*T+pp+sum((Dm[i][j]*Dm[i][j] for i in range(3) for j in range(3)),Pol())
# complex elements: (spin, Re, Im)
def cmul(a,b): return (a[0]+b[0],a[1]*b[1]-a[2]*b[2],a[1]*b[2]+a[2]*b[1])
def conj(a): return (-a[0],a[1],-a[2])
sc=[(0,T,ZERO),(0,p[0],ZERO),(0,Dm[0][0],ZERO),(0,(Dm[1][1]+Dm[2][2])*Fr(1,2),ZERO)]
pc=(1,p[1],p[2]); dc=(1,Dm[0][1],Dm[0][2]); ec=(2,(Dm[1][1]-Dm[2][2])*Fr(1,2),Dm[1][2]); one_=(0,ONE,ZERO)
deg1=sc+[pc,dc,ec]
def split(els):
    """group elements by irreducible type: 't','s',1,2,..  ; negative spins are conjugated"""
    G={}
    for e in els:
        k=e[0]
        if k<0: e=conj(e); k=-k
        if k==0:
            if e[1].d: G.setdefault('t',[]).append((e[1],ZERO))
            if e[2].d: G.setdefault('s',[]).append((e[2],ZERO))
        else: G.setdefault(k,[]).append((e[1],e[2]))
    return G
kc=(0,kap,ZERO)
good=[sc[0],kc,sc[1],pc]; other=[sc[2],dc,ec]; lin7=good+other
deg2g=[]
for i in range(len(lin7)):
    for j in range(i,len(lin7)):
        if i>=len(good) and j>=len(good): continue
        a,b=lin7[i],lin7[j]; deg2g.append(cmul(a,b))
        if a[0]>0 and b[0]>0:
            e=cmul(a,conj(b)); deg2g.append(e if e[0]>=0 else conj(e))
deg2=[]
for i in range(len(deg1)):
    for j in range(i,len(deg1)):
        a,b=deg1[i],deg1[j]
        deg2.append(cmul(a,b))
        if a[0]>0 and b[0]>0: 
            e=cmul(a,conj(b)); deg2.append(e if e[0]>=0 else conj(e))
xi=[(0,XI[0],ZERO),(0,XI[1],ZERO),(1,XI[2],XI[3])]
def tensor(els):
    r=[]
    for a in xi:
        for b in els:
            r.append(cmul(a,b))
            if a[0]>0 and b[0]>0: r.append(cmul(a,conj(b)))
    return r
def subst(P):
    """xi_a xi_b -> B_ab"""
    r=Pol()
    for k,v in P.d.items():
        a=[i-10 for i in k if i>=10]; b=tuple(i for i in k if i<10)
        r=r+(B[a[0]][a[1]] if a else ONE)*Pol({b:v})
    return r
def clean(P): return Pol({k:v for k,v in P.d.items() if v!=0})
def make_blocks(level=4,wedge=False):
    """list of (name, multiplier Pol, dict of bases, uses xi)"""
    x1=[one_]+deg1; L=[]
    L.append(('kap',kap,split(x1),False)); L.append(('z',z,split(deg1),False)); L.append(('w',w,split(deg1),False))
    L.append(('B',ONE,split(tensor(deg1)),True)); L.append(('kB',kap,split(tensor(x1 if level>=4 else [one_])),True))
    if level>=4:
        L.append(('0',ONE,split(deg1+(deg2 if wedge else deg2g)),False))
        L.append(('kz',kap*z,split(x1),False)); L.append(('kw',kap*w,split(x1),False)); L.append(('zw',z*w,split(deg1),False)); L.append(('q4',q4,split(x1),False))
        L.append(('zB',z,split(tensor(deg1)),True)); L.append(('wB',w,split(tensor(deg1)),True))
    else: L.append(('0',ONE,split(deg1),False))
    S=[q4*z,q4*kap,q4*w,kap*z*w]+([] if level>=4 else [q4,kap*z,kap*w])
    return L,[clean(s) for s in S]
def assemble(L,S):
    """columns: for every block/irrep the upper triangular entries (i<=j), then the scalars, then delta. Exact."""
    mons={}; rows=[];cols=[];vals=[]; col=0; info=[]
    def put(P,f=1):
        for k,v in P.d.items():
            if v!=0:
                if k not in mons: mons[k]=len(mons)
                rows.append(mons[k]); cols.append(col); vals.append(v*f)
    for name,mult,G,ux in L:
        for irr,els in G.items():
            n=len(els); start=col
            for i in range(n):
                for j in range(i,n):
                    P=els[i][0]*els[j][0]+els[i][1]*els[j][1]
                    if ux: P=subst(P)
                    put(clean(mult*P),1 if i==j else 2); col+=1
            info.append((name,irr,n,start))
    sst=col
    for P in S: put(P); col+=1
    return mons,rows,cols,vals,info,sst,col
if __name__=='__main__':
    t0=time.time(); L,S=make_blocks(4); mons,rows,cols,vals,info,sst,ncol=assemble(L,S)
    print('mons',len(mons),'cols',ncol,'time %.1f'%(time.time()-t0)); print([(a,b,n) for a,b,n,_ in info])
