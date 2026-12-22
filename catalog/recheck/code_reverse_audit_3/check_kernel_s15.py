# Curated by Paata Ivanisvili
# Independent test of positivity of the LP solution (s=15, K=1): multipliers b_l(tau) computed from the kernel by quadrature (Funk-Hecke in R^d and Fourier transform in t), not from the Gamma formulas.
import os,sys; here=os.path.dirname(os.path.abspath(__file__)); sys.argv=['x']
import numpy as np
exec(open(os.path.join(here,'lp_homog.py')).read().split("for spec in sys.argv")[0])
from scipy.special import eval_gegenbauer
H,K=8,1; s=2*H-1
def solve(extra):
    F=forms(H,K,extra); rows=[r[1:] for r in matrix(H,None,K,P,F)]; Q,T=orth([[arb(0)]+r for r in rows]); m=len(Q); N=len(rows)
    A=np.array([[float(q[i].mid()) for q in Q] for i in range(N)])*np.sqrt(N); w=np.array([float(p[0]!=1) for p in P])
    r=linprog(np.r_[np.zeros(m),-1.0],A_ub=np.c_[-A,w],b_ub=np.zeros(N),bounds=[(-1,1)]*m+[(None,None)],method='highs-ds'); x=r.x[:-1]
    co=[sum((arb(float(x[j])*np.sqrt(N))*T[j][i] for j in range(m)),arb(0)) for i in range(len(F))]; co=[Fr(float(c.mid())) for c in co]; mx=max(abs(c) for c in co); L={}
    for c,f in zip(co,F): L=lp_add(L,f,c/mx)
    return Vx(L,H),-r.fun
B,mar=solve([1,3]); print('margin',mar)
from mpmath import mp, mpf
mp.dps=60; rng=np.random.default_rng(1); f=lambda q,a,b,c: sum(mpf(Fr(v).numerator)/Fr(v).denominator*mpf(a)**k[0]*mpf(b)**k[1]*mpf(c)**k[2] for k,v in q.items())
S,T1,T3=symsum(B),symsum(Tm(H,1)),symsum(Tm(H,3)); M=[]
for _ in range(5):
    z=rng.normal(size=(3,3)); a,b,c=[float(((z[i]-z[j])**2).sum()) for i,j in ((0,1),(0,2),(1,2))]; M.append([f(T1,a,b,c),f(T3,a,b,c),f(S,a,b,c)])
D=M[0][0]*M[1][1]-M[0][1]*M[1][0]; c1=(M[0][2]*M[1][1]-M[0][1]*M[1][2])/D; c3=(M[0][0]*M[1][2]-M[0][2]*M[1][0])/D
print('vertex sum = c1*(kernel cos) + c3*(kernel cos^3): c1=%s c3=%s; relative residuals at three other triangles:'%(mp.nstr(c1,8),mp.nstr(c3,8)),[mp.nstr((c1*u+c3*v-w_)/w_,3) for u,v,w_ in M[2:]])
items=[(k[0]-k[1],k[2]-H,arb(flint.fmpq(v.numerator,v.denominator))) for k,v in B.items()]; gs=sorted(set(g for _,g,_ in items)); ds=sorted(set(a for a,_,_ in items))
gt,gw=np.polynomial.legendre.leggauss(12); seg=[0,.05,.1,.2,.35,.5,.75,1,1.5,2,3,4,6,9,14]; tt=np.concatenate([(b-a)/2*gt+(a+b)/2 for a,b in zip(seg,seg[1:])]); tw=np.concatenate([(b-a)/2*gw for a,b in zip(seg,seg[1:])])
cx,cw=np.polynomial.legendre.leggauss(110); V=np.zeros((len(tt),len(cx)))
for i,t in enumerate(tt):
    e=arb(float(t)).exp(); E={a:e**a for a in ds}; by={g:sum((v*E[a] for a,g2,v in items if g2==g),arb(0)) for g in gs}; ch=e+1/e
    for j,c in enumerate(cx):
        R=ch-2*arb(float(c)); V[i,j]=float(sum((by[g]*R**g for g in gs),arb(0)).mid())
for d in (18,20,30):
    for l in (0,1,2,3,4,5):
        g=eval_gegenbauer(l,(d-2)/2,cx)/eval_gegenbauer(l,(d-2)/2,1.0)*(1-cx**2)**((d-3)/2); f=V@(cw*g); print(f'd={d} l={l}: b_l(tau)/int|beta_l| for tau=.5,1,2,4,8:',np.round([2*np.sum(tw*np.cos(tau*tt)*f)/(2*np.sum(tw*abs(f))) for tau in (.5,1,2,4,8)],4),flush=True)
