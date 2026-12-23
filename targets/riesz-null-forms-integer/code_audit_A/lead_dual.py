# Hostile audit A, Section 7.2: search for an obstruction in dimension infinity (numerical, not a proof).
# T=(16 A^2)^{(s-d)/2} G(Y,Z), Y=prod cos A_i, Z=prod sin A_i (A_i the angles of the triangle), G a polynomial without constant term, degree <= I in Y and <= J in Z.
# On the cylinder PQ=1, C=2cos(alpha): Y=k sg^2 v-k^2, Z=sg^3 v, v=1/(2cosh t-C), k=cos(alpha), sg=sin(alpha).  Exact transforms in t; quadrature only in alpha.
# Minimizes the pairing with p_s (the value of the n=1 transform at tau=0) under: all transforms of the coefficients of C^n are >=0, normalization at n=0..3, 0.4<=tau<=3. Value 0 = obstruction.
import numpy as np, time
from math import comb, factorial
from scipy.optimize import linprog
from scipy.special import eval_gegenbauer
def Fm(a,tau,mmax,scale):
    """array F_1..F_mmax times exp(scale*tau); a in (0,pi)"""
    tau=np.asarray(tau,float); t=np.maximum(tau,1e-9); C=2*np.cos(a); s=np.sin(a); den=-np.expm1(-2*np.pi*t)
    ea=np.exp((scale-a)*t); eb=np.exp((scale-a)*t-2*(np.pi-a)*t)
    sh=(ea-eb)/den; ch=(ea+eb)/den                     # sinh((pi-a)t)/sinh(pi t), cosh(...)/sinh(pi t), times e^{scale t}
    F=[None,np.pi*sh/s, np.pi/(2*s*s)*(t*ch+np.cos(a)/s*sh)]
    for m in range(1,mmax-1): F.append(((m*m+t*t)*F[m]+m*(2*m+1)*C*F[m+1])/(m*(m+1)*(4-C*C)))
    return np.array(F[1:mmax+1])
def coefs(i,j,k,sg):
    """polynomial in v of (k sg^2 v-k^2)^i (sg^3 v)^j : list c[m]"""
    c=np.zeros(i+j+1)
    for r in range(i+1): c[j+r]=comb(i,r)*(k*sg*sg)**r*(-k*k)**(i-r)*sg**(3*j)
    return c
xg,wg=np.polynomial.legendre.leggauss(24)
def panels(p): return np.concatenate([(a+b)/2+(b-a)/2*xg for a,b in zip(p,p[1:])]),np.concatenate([(b-a)/2*wg for a,b in zip(p,p[1:])])
hp=[1e-9,.01,.02,.04,.08,.14,.22,.34,.5,.7,.95,1.25,np.pi/2]
a1,w1=panels(hp); AL=np.concatenate([a1,np.pi-a1]); WA=np.concatenate([w1,w1])
NS=list(range(0,13))+[14,15,18,19,24,25,32,33,44,45,60,61,90,91,140,141,220,221,400,401]
TA=np.concatenate([[0,.04,.08,.15,.25,.4,.6,.8],np.arange(1,8,.4),np.arange(8,30,1.6),np.arange(30,100,9),np.arange(100,301,50)])
def moments(s,cols,ns=NS,taus=TA,d=None):
    """Mhat[n,tau,col] up to a positive factor depending on (n,tau); constants: delta part [n,col]"""
    M=max(i+j for i,j in cols); k=np.cos(AL); sg=np.sin(AL); lw=(s-2)*np.log(sg)
    if d is None:
        with np.errstate(divide='ignore'): lc=np.log(np.abs(k)); sgn=np.sign(k)
        ph=[(n*lc if n else 0*lc, sgn**n) for n in ns]
    else:
        ph=[]
        for n in ns:
            p=eval_gegenbauer(n,(d-2)/2,k)/eval_gegenbauer(n,(d-2)/2,1.0); ph.append((np.log(np.abs(p)+1e-300),np.sign(p)))
    pc=np.zeros((len(cols),M+1,len(AL)))
    for q,(i,j) in enumerate(cols):
        for r in range(i+1):
            pc[q,j+r]=comb(i,r)*(k*sg*sg)**r*(-k*k)**(i-r)*sg**(3*j)
    out=np.zeros((len(ns),len(taus),len(cols))); dl=np.zeros((len(ns),len(cols)))
    F=np.zeros((M,len(AL),len(taus)))                    # times exp(min(al)*tau) handled by log weights below
    for x,a in enumerate(AL): F[:,x,:]=Fm(a,taus,max(M,2),a)[:M]
    for ni,(lp,sp) in enumerate(ph):
        base=lw+lp; dl[ni]=((np.exp(base-base.max())*sp*WA)[None,:]*pc[:,0]).sum(1)
        for ti,ta in enumerate(taus):
            e=base-AL*ta; e=e-e.max(); w=np.exp(e)*sp*WA
            out[ni,ti]=np.einsum('qmx,mx,x->q',pc[:,1:],F[:,:,ti],w)
    return out,dl
def solve_low(s,cols,d=None,ns=NS,taus=TA,bound=1e9,nlow=(0,1,2,3),trange=(.4,3.0)):
    A,dl=moments(s,cols,ns,taus,d); sc=np.abs(A).max((0,1)); A=A/sc; dl=dl/sc
    R=A.reshape(-1,len(cols)); r=np.abs(R).max(1); r[r==0]=1; Ar=R/r[:,None]; T=Ar.reshape(A.shape)
    i1=ns.index(1); c=T[i1,0]
    it=[k for k,t in enumerate(taus) if trange[0]<=t<=trange[1]]
    nrm=np.mean([T[ns.index(n)][it].mean(0) for n in nlow],0)
    ev=[k for k,n in enumerate(ns) if n%2==0]; D=dl[ev]; q=np.abs(D).max(1); q[q==0]=1
    res=linprog(c,A_ub=np.vstack([-Ar,-D/q[:,None]]),b_ub=np.zeros(len(Ar)+len(ev)),A_eq=nrm[None,:],b_eq=[1.0],bounds=[(-bound,bound)]*len(cols),method='highs',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
    return res,A,sc,T

if __name__=='__main__':
    hp=[1e-10,.0005,.001,.002,.004,.008,.015,.03,.06,.1,.16,.24,.35,.5,.7,.95,1.25,np.pi/2]
    a1,w1=panels(hp); AL=np.concatenate([a1,np.pi-a1]); WA=np.concatenate([w1,w1])
    NS2=list(range(0,12)); x=12.0
    while x<3e5: NS2+=[int(x),int(x)+1]; x*=1.35
    NS2=sorted(set(NS2)); TA2=np.concatenate([[0,.05,.1,.2,.35,.55,.8],np.arange(1.1,8,.5),np.geomspace(8,6000,26)])
    for s in (5,9,13,14,15,17,21,31,61,121):
        row=[];t0=time.time()
        for I,J in ((2,2),(3,3),(4,4),(5,5),(6,6)):
            cols=[(i,j) for i in range(I+1) for j in range(J+1) if (i,j)!=(0,0)]
            res,*_=solve_low(s,cols,ns=NS2,taus=TA2); row.append(f'{res.fun:.3e}' if res.status==0 else f'st{res.status}')
        print('s',s,'degrees 2,3,4,5,6:',row,flush=True)
