# Independent numerical checks of Lemma 5.3(b), Proposition 6.1 and Proposition 6.2, Steps 1-4 (evidence only).
import numpy as np
from scipy.integrate import quad
from numpy.polynomial import legendre as L
rng=np.random.default_rng(7)

def bump(u,a,b):
    u=np.asarray(u,float); v=np.zeros_like(u); m=(u>a)&(u<b); w=(2*u[m]-a-b)/(b-a); v[m]=np.exp(-1/(1-w*w)); return v
def dbump(u,a,b):
    u=np.asarray(u,float); v=np.zeros_like(u); m=(u>a)&(u<b); w=(2*u[m]-a-b)/(b-a); v[m]=np.exp(-1/(1-w*w))*(-2*w/(1-w*w)**2)*2/(b-a); return v
I0=quad(lambda t: float(bump(t,-1,1)),-1,1)[0]
def integ(a,b): return I0*(b-a)/2
crho=1/integ(.5,2)
rho=lambda u: crho*bump(np.abs(u),.5,2)
drho=lambda u: np.sign(u)*crho*dbump(np.abs(u),.5,2)
parts=[(.13,1.0,1.0),(.5,2.5,-0.7),(1.5,7.9,None)]
tot=sum(c*integ(a,b) for a,b,c in parts if c is not None)
parts[2]=(1.5,7.9,-tot/integ(1.5,7.9))
eta=lambda u: sum(c*bump(np.abs(u),a,b) for a,b,c in parts)
# primitive H on a grid, odd
G=np.linspace(0,12,1200001); E=eta(G); Hc=np.concatenate([[0],np.cumsum((E[1:]+E[:-1])/2)*(G[1]-G[0])])
H=lambda u: np.sign(u)*np.interp(np.abs(u),G,Hc)
print("integral of eta over (0,inf):",Hc[-1]," H on [0,1/8]:",np.abs(Hc[G<=.125]).max())
N=lambda u,v: eta(u-v)*rho(u)+drho(u)*H(u-v)
Ne=lambda q,r: (N(q,r)+N(q,-r))/2
No=lambda q,r: (N(q,r)-N(q,-r))/2
# vanishing integrals
v=np.linspace(0,11,220001); dv=v[1]-v[0]
print("int N_e(q,r)dr :",max(abs(np.trapezoid(Ne(np.full_like(v,q),v),v)) for q in (.55,.7,1,1.3,1.9)))
u=np.linspace(0,2.2,220001)
print("int N_e(q,r)dq :",max(abs(np.trapezoid(Ne(u,np.full_like(u,r)),u)) for r in (0,.05,.3,1,2.5,6,9)))
# Proposition 6.1: distance of D to the affine function
n=2000000
q=rng.uniform(.5,2,n); r=np.exp(rng.uniform(np.log(1e-3),np.log(10),n))
g=np.where(rng.random(n)<.5,rng.uniform(-1,1,n),np.sign(rng.uniform(-1,1,n))*(1-10**rng.uniform(-7,0,n)))
p=np.sqrt(np.maximum(q*q+r*r-2*q*r*g,1e-300))
D=eta(p)*rho(q)+drho(q)*H(p)*(q-r*g)/p
err=np.abs(D-Ne(q,r)-No(q,r)*g)
print("Prop 6.1: max |D-Ne-No*gamma|/(1-gamma^2) =",(err/np.maximum(1-g*g,1e-9))[1-g*g>1e-6].max())
# Lemma 5.3(b) for Gamma = N_e
chi_=lambda v: bump(np.log2(np.maximum(v,1e-300)),-1,1)
def chi0(v):
    s=sum(chi_(v*2.0**k) for k in (-1,0,1)); return np.where(s>0,chi_(v)/np.where(s>0,s,1),0)
def alpha(l,uu):
    vv=np.linspace(2.0**(-l-1),2.0**(-l+1),4001)
    return 2.0**l*np.trapezoid(chi0(2.0**l*vv)*Ne(np.full_like(vv,uu),vv),vv)
worst=0; w1=0; w2=0
for uu in (.6,.9,1.2,1.7):
    al={l:alpha(l,uu) for l in range(-4,26)}
    ap={i:sum(2.0**(i-l)*al[l] for l in range(i,26)) for i in range(-4,26)}
    Gi=lambda i,v: chi0(v)*Ne(np.full_like(v,uu),2.0**(-i)*v)-al[i]*rho(v)+ap[i]*(rho(v)-.5*rho(v/2))
    vv=np.array([1e-3,.02,.1,.4,.9,2.2,4.9,8.8,9.9])
    S=sum(Gi(i,2.0**i*vv) for i in range(-4,20))
    worst=max(worst,np.abs(S-Ne(np.full_like(vv,uu),vv)).max()); w1=max(w1,abs(ap[-4]))
    t=np.linspace(.25,4.5,40001); w2=max(w2,max(abs(np.trapezoid(Gi(i,t),t)) for i in range(-4,12)))
print("Lemma 5.3(b): sum of the pieces minus Gamma:",worst," alpha^+_{-4}:",w1," int Gamma_i dv:",w2)
# Proposition 6.2, Steps 1,2 in d=3 (P_n Legendre)
def P(n,x): c=np.zeros(n+1); c[n]=1; return L.legval(x,c)
chi=lambda u: 2.5*bump(u,.5,2)
chip=lambda u: (u-1)*2.5*bump(u,.5,2)+bump(u,.7,1.6)
m=5; tj=1.0; tk=2.0**-m
X=np.concatenate([rng.uniform(-1.2,1.2,(60,3)), rng.normal(size=(60,3))*.05])
wgt=rng.uniform(.5,1.5,len(X))
d=np.linalg.norm(X[:,None]-X[None],axis=2); M=len(X)
for nn in (1,3,5):
    W1=0;W2=0;mx=0
    for a in range(M):      # x
        for c in range(M):  # z
            qq=d[a,c]
            if not (.5*tk<qq<2*tk): continue
            y=X; pp=d[a]; rr=d[c]
            with np.errstate(all='ignore'):
                gam=((y-X[a])@(X[c]-X[a]))/(pp*qq); gam2=((y-X[c])@(X[c]-X[a]))/(rr*qq)
            t1=np.where(pp>0,chi(pp/tj)*P(nn,np.nan_to_num(gam)),0); t2=np.where(rr>0,chi(rr/tj)*P(nn,np.nan_to_num(gam2)),0)
            f=chip(qq/tk)/tk*wgt[a]*wgt[c]
            W1+=f*np.sum(wgt*t1)/tj; Psi=(t1-t2)/(2*tj); W2+=f*np.sum(wgt*Psi)
            e=(chi((pp+qq)/tj)-chi((pp-qq)/tj))/(4*tj); o=(2*chi(pp/tj)-chi((pp-qq)/tj)-chi((pp+qq)/tj))/(4*tj)
            s2=1-np.nan_to_num(gam)**2; ok=(pp>.25)&(s2>1e-6)
            mx=max(mx,(np.abs(Psi-e-o*gam)[ok]/s2[ok]).max()*2**m)
    print("n=%d: W=%.12f antisymmetrized=%.12f  max 2^m|Psi-e-o*gamma|/sin^2 = %.3f"%(nn,W1,W2,mx))
