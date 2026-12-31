# Curated by Paata Ivanisvili
# Two holes K1, K2: univalent maps F2 o R o F1, F1 univalent off K1, R = Riemann map of the outside of F1(K2), F2 chain.
import numpy as np
from slitdisc import disc
from test_disc1_lib import slitmap, jinv, jmul, add, sc
from scipy.optimize import minimize
Z=[1.0,-1.5+1j]; Rr=[.5,.8]
c,R,e=disc(Z,Rr,N=40); R=R.real; print('centre',np.round(c,7),'radius',round(R,7),'residual %.1e'%e)
print('discs of the single holes:',[ (np.round(disc([z],[r],N=60)[0],5),round(disc([z],[r],N=60)[1].real,5)) for z,r in zip(Z,Rr)])
def chain(z,par):
    n=len(par)//2-1
    for k in range(n): z=slitmap(z,par[2*k],abs(par[2*k+1]))
    b=np.tanh(abs(par[2*n]))*np.exp(1j*par[2*n+1]); return add(z,sc(jinv(z),b))
def comp(z0,r,par,w): return chain(add(sc(w,1/r),(-z0/r,0,0)),par)
def psi_a(u): 
    s=np.sqrt(u*u-4+0j); return np.where(abs(u+s)>abs(u-s),(u+s)/2,(u-s)/2)
def chain_a(z,par):
    n=len(par)//2-1
    for k in range(n):
        ee=np.exp(1j*par[2*k]); h=abs(par[2*k+1]); y=z/ee; u=y+1/y; s=h*h/(1+h); z=psi_a((u+2)*(4+s)/4-2)*ee
    b=np.tanh(abs(par[2*n]))*np.exp(1j*par[2*n+1]); return z+b/z
th=2*np.pi*(np.arange(400)+.5)/400
def cval2(par,first,L=24):
    m=len(par)//2; p1,p2=par[:m],par[m:]; a,b=(0,1) if first==0 else (1,0)
    G=chain_a((Z[b]+Rr[b]*np.exp(1j*th)-Z[a])/Rr[a],p1); g0=chain_a(np.array([(Z[b]-Z[a])/Rr[a]]),p1)[0]
    # log|R| = log|z-g0| + Re sum b_n (z-g0)^-n - const = 0 on G ; scaled
    rho=abs(G-g0).max(); y=(G-g0)/rho; q=y[:,None]**(-np.arange(1,L+1)[None,:]); q=q*abs(y).min()**np.arange(1,L+1)
    A=np.hstack([q.real,-q.imag,-np.ones((len(y),1))]); x,_,_,_=np.linalg.lstsq(A,-np.log(abs(y)),rcond=1e-12)
    er=abs(A @ x+np.log(abs(y))).max(); bn=(x[:L]+1j*x[L:2*L])*abs(y).min()**np.arange(1,L+1); k=x[-1]
    w=comp(Z[a],Rr[a],p1,(0,1,0)); Y=add(sc(w,1/rho),(-g0/rho,0,0)); I=jinv(Y); s=(0,0,0); pw=(1,0,0)
    for n in range(L): pw=jmul(pw,I); s=add(s,sc(pw,bn[n]))
    E0=np.exp(s[0]); E=(E0,E0*s[1],E0*(s[2]+s[1]**2/2)); RY=sc(jmul(Y,E),np.exp(-k))
    f=chain(RY,p2); return f[2]/f[1],er
rng=np.random.default_rng(3); mx=0; cnt=0
def rp(n):
    x=np.empty(2*n+2); x[0:2*n:2]=rng.uniform(0,6.28,n); x[1:2*n:2]=rng.exponential(.5,n); x[2*n]=rng.exponential(1.); x[2*n+1]=rng.uniform(0,6.28); return x
for i in range(3000):
    n=rng.integers(0,4); v,er=cval2(np.concatenate([rp(n),rp(n)]),i%2)
    if er<1e-4: mx=max(mx,abs(v-c)/R); cnt+=1
print('random maps used',cnt,' max |c-centre|/radius = %.6f'%mx)
for t in np.arange(4)*np.pi/2:
    best=-9
    for tr in range(6):
        n=3; f=lambda x:(lambda v:-(np.exp(-1j*t)*(v[0]-c)).real/R if v[1]<1e-5 else 5)(cval2(x,tr%2))
        r=minimize(f,np.concatenate([rp(n),rp(n)]),method='Nelder-Mead',options={'maxiter':2500,'maxfev':2500,'adaptive':True}); best=max(best,-r.fun)
    print('direction %.3f best support/radius %.6f'%(t,best))
