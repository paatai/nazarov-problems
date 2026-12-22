# Curated by Paata Ivanisvili
# Several consecutive correction stages for the true incoming curve of f0=-delta^2 sin 4u (standard form F_{s,phi}); long double arithmetic
import numpy as np, sys
from mpmath import mp, mpf, taylor, tan as mtan, sin as msin, pi as mpi, asinh as masinh, exp as mexp
LD=np.longdouble; mp.dps=40
delta=mpf(sys.argv[1]); sg=int(sys.argv[2]); zeta0=LD(sys.argv[3]); NST=int(sys.argv[4]); GAP=int(sys.argv[5]); M=int(sys.argv[6]) if len(sys.argv)>6 else 256
kap=2*masinh(delta); lam=mexp(-kap); NN=30
def mK(t,s): return mtan(t/2+mpi/4)-1 if s>0 else 1-mtan(-t/2+mpi/4)
def mul(a,b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(NN+1)]
def comp(c,a):
    r=[mpf(0)]*(NN+1)
    for ck in reversed(c): r=mul(r,a); r[0]+=ck
    return r
TK={s:taylor(lambda t:mK(t,s),0,NN) for s in(1,-1)}; Tp=taylor(lambda y:delta**2*msin(4*y),0,NN)
def series(s):
    c=[mpf(0)]*(NN+1); c[1]=mpf(1)
    for k in range(2,NN+1):
        A=[c[i]*(lam**(2*i)-lam**i) for i in range(NN+1)]; B=[c[i]*(lam**i-1) for i in range(NN+1)]; L=[c[i]*lam**i for i in range(NN+1)]
        c[k]-=(comp(TK[s],A)[k]-comp(TK[s],B)[k]-comp(Tp,L)[k])/((1-lam**(k-1))*(1-lam**(k+1)))
    return c
toLD=lambda x: LD(mp.nstr(x,30))
C={s:np.array([toLD(v) for v in series(s)]) for s in(1,-1)}; DC={s:np.append(C[s][1:]*np.arange(1,NN+1),LD(0)) for s in(1,-1)}
k_=toLD(kap); d2=toLD(delta**2); PI=toLD(mpi); l_=toLD(lam)
def ev(c,z):
    r=np.zeros_like(z)
    for ck in c[::-1]: r=r*z+ck
    return r
K=lambda t,s: (np.tan(t/2+PI/4)-1) if s>0 else (1-np.tan(PI/4-t/2))
# accurate small-argument versions: tan(pi/4+a)-1 = 2 tan a/(1-tan a)
def K(t,s): a=np.tan(t/2); return 2*a/(1-a) if s>0 else 2*a/(1+a)
def Ki(p,s): return 2*np.arctan(p/(2+p)) if s>0 else 2*np.arctan(p/(2-p))
Y=lambda x,s: ev(C[s],np.exp(-k_*x))
def dY(x,s): z=np.exp(-k_*x); return -k_*z*ev(DC[s],z)
def Xi(y,s):
    z=y.copy()
    for _ in range(6): z=z-(ev(C[s],z)-y)/ev(DC[s],z)
    return -np.log(z)/k_
w0=lambda y,s: K(y-Y(Xi(y,s)-1,s),s)
phi0=lambda y: d2*np.sin(4*y)
def h(t): return np.where(t>0,np.exp(-1/np.where(t>0,t,1)),0)
step=lambda t: h(t)/(h(t)+h(1-t)); wd=LD('0.8'); chi=lambda s: step((s+wd/2)/wd)-step((s-1+wd/2)/wd)
psi=lambda x: Xi(Y(x,sg),-sg); a1=lambda x: psi(x+1)-psi(x)-1
stages=[]   # each: (xs, A(k) coefficients of E, c)
kk=np.arange(1,M//2)
def Eval(st,s): 
    a,b=st['a'],st['b']; ph=2*PI*np.outer(s,kk.astype(LD)); return np.cos(ph)@a+np.sin(ph)@b
def dbh(st,s):
    t=s-1-st['m']; r=np.zeros_like(s); i=(t>st['xs']-wd/2)&(t<st['xs']+1+wd/2)
    if i.any(): tt=t[i]; r[i]=chi(tt-st['xs'])*(Eval(st,tt)+st['c'])/a1(tt+st['m'])
    return r
def beta(y):
    s=Xi(y,-sg); r=np.zeros_like(y)
    for st in stages: r+=dbh(st,s)
    return r/dY(s,-sg)
wout=lambda y: w0(y,-sg)+beta(y)
def phi(y):
    if not stages or y.min()>YMAX: return phi0(y)
    s=Xi(y,-sg); lo=min(st['xs']+st['m'] for st in stages)-1; hi=max(st['xs']+st['m'] for st in stages)+4
    i=(s>lo)&(s<hi); r=phi0(y)
    if i.any():
        yy=y[i]; z=Y(s[i]+1,-sg); der=1/l_
        for _ in range(16): z=z-(z-Ki(wout(z),-sg)-yy)/der
        r[i]=wout(z)-wout(yy)
    return r
YMAX=LD('0.3')
def orbit(t,X):
    # incoming orbit with parameter t from the saddle (pi/2,0) until x>=X (same number of steps for all)
    z=LD('0.01')*np.exp(k_*t); v=ev(C[sg],z); y=PI/2-v; p=-K(v-ev(C[sg],l_*z),-sg); n=0
    while True:
        if y.max()<LD('0.3'):
            x=Xi(y,sg)
            if x.min()>=X: return x,y,p
        p=p+phi(y); y=y+Ki(p,sg); n+=1
def sample(X):
    # rho on the nodes X+j/M
    nodes=X+np.arange(M)/LD(M); t=np.arange(M)/LD(M)
    x,y,p=orbit(t,X); off=np.round((x-nodes).astype(float)).astype(int); t=t-(x-nodes-off)
    for _ in range(4):
        x,y,p=orbit(t,X); e=x-nodes; e=e-np.round(e.astype(float)); t=t-e
    x,y,p=orbit(t,X); r=p-w0(y,sg); return nodes,r*dY(x,sg),np.abs(e).max()
def dft(f):
    j=np.arange(M).astype(LD); ph=2*PI*np.outer(kk.astype(LD),j)/M; return 2*(np.cos(ph)@f)/M,2*(np.sin(ph)@f)/M,f.mean()
X=np.ceil(-np.log(zeta0)/k_*4)/4
for j in range(NST+1):
    nodes,rho,err=sample(X); a,b,mean=dft(rho); z=np.exp(-k_*X)
    tail=np.abs(np.r_[a[-M//8:],b[-M//8:]]).max()
    print('stage %d  X=%.2f zeta=%.3e  sup|rho|=%.3e  mean=%.1e  high-frequency coefficients %.1e  (kappa zeta)^2=%.1e  node error %.0e'%(j,float(X),float(z),float(np.abs(rho).max()),float(mean),float(tail),float((k_*z)**2),float(err)),flush=True)
    if j==NST: break
    # rho(x)=sum a cos(2 pi k (x-X)) + b sin(...) -> E = primitive
    A=-b/(2*PI*kk); B=a/(2*PI*kk); ph=2*PI*kk*X   # shift phase so that Eval uses absolute x
    Aa=A*np.cos(ph)-B*np.sin(ph); Bb=A*np.sin(ph)+B*np.cos(ph)
    st=dict(xs=X+LD('0.5'),m=GAP,a=Aa,b=Bb,c=LD(0))
    s=st['xs']-wd/2+np.arange(4001)*(1+wd)/4000; w=chi(s-st['xs'])/a1(s+GAP); st['c']=-(w*Eval(st,s)).sum()/w.sum(); stages.append(st); X=X+GAP+3
np.save('ms_%s_%d.npy'%(sys.argv[1],sg),np.array([0]))
