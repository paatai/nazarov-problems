# Curated by Paata Ivanisvili
# Example of the paper: w = 1 on one half, 2 on the other; cost multiplier 4; start (x,y)=(7/24,7/24), u=x+y=7/12, v=x-y=0.
from fractions import Fraction as F
import numpy as np
def g(u,v):
    if abs(u)>=1 or abs(v)>=1: return 1-2*abs(u+v)
    a,b=max(abs(u),abs(v)),min(abs(u),abs(v))
    if u*v>=0: return -a-b-a*b
    if b<=F(1,2): return (a-b)/(1-b)-2*(a-b)
    return (2*a-1)*(2*b-1)
def H(u,v): return (1 if abs(u-v)>=2 else 0)-2*abs(u+v)
N=48; L=2*N
val={(i,j):g(F(i,N),F(j,N)) for i in range(-L,L+1) for j in range(-L,L+1)}
print('axis concavity, largest second difference (exact):',max(val[i+1,j]+val[i-1,j]-2*val[i,j] for i in range(-L+1,L) for j in range(-L,L+1)),max(val[i,j+1]+val[i,j-1]-2*val[i,j] for i in range(-L,L+1) for j in range(-L+1,L)))
print('min(g-H):',min(val[i,j]-H(F(i,N),F(j,N)) for i in range(-L,L+1) for j in range(-L,L+1)))
print('symmetries:',all(val[i,j]==val[j,i]==val[-i,-j] for i in range(-L,L+1) for j in range(-L,L+1)))
a=F(7,12)
A=lambda k:g(a+k,F(0))/2+g(a-k,F(0)); B=lambda l:g(a,l)/2+g(a,-l)
gr=[F(i,2520) for i in range(-3*2520,3*2520+1)]
Am=max(map(A,gr)); Bm=max((B(l),l) for l in gr)
print('max A',Am,'on',min(k for k in gr if A(k)==Am),max(k for k in gr if A(k)==Am),'; max B on lattice',float(Bm[0]),'at',float(Bm[1]),' < -2/3:',Bm[0]<F(-2,3),' 3/4-sqrt(290)/12 =',0.75-290**.5/12)
for l in (F(1,10),F(1,3),F(2,5),F(1,2)): assert B(l)==F(3,4)-F(29,24)*(1-l)-F(10,24)/(1-l)
Pp=(F(1),F(1,12)); Pm=(F(1,6),F(-1,12)); assert (Pp[0]+Pm[0])/2==a and Pp[1]+Pm[1]==0
xy=lambda P:((P[0]+P[1])/2,(P[0]-P[1])/2)
dx=xy(Pp)[0]-xy((a,F(0)))[0]; dy=xy(Pp)[1]-xy((a,F(0)))[1]
print('P+ (phi,psi)',xy(Pp),'P-',xy(Pm),'step',dx,dy,'eps',dy/dx,' value',g(*Pp)/2+g(*Pm),'gap',g(*Pp)/2+g(*Pm)+F(2,3))
# lattice value function for signs, constant weight 1 (a lower bound for the true one): compare with g
def env(y):
    n=len(y); h=[]
    for i in range(n):
        while len(h)>=2 and (y[h[-1]]-y[h[-2]])*(i-h[-2])<=(y[i]-y[h[-2]])*(h[-1]-h[-2]): h.pop()
        h.append(i)
    return np.interp(np.arange(n),h,y[h])
for M in (24,48):
    ax=np.arange(-M,M+1)/M; U,V=np.meshgrid(ax,ax,indexing='ij'); bd=(abs(U)==1)|(abs(V)==1)
    f=np.where(bd,1-2*abs(U+V),-2*abs(U+V))
    for it in range(500):
        o=f.copy(); f=np.apply_along_axis(env,0,f); f=np.apply_along_axis(env,1,f)
        if abs(f-o).max()<1e-15: break
    G=np.array([[float(g(F(i,M),F(j,M))) for j in range(-M,M+1)] for i in range(-M,M+1)])
    print('M',M,'max|U-g| = %.1e'%abs(f-G).max())
