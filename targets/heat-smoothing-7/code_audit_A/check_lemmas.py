# Curated by Paata Ivanisvili. Independent numerical test of Lemmas 2, 3, 4 and Theorem C of constructor_A.md (N213).
import numpy as np
rng=np.random.default_rng(7)
def setup(n):
    N=1<<n; X=1-2*((np.arange(N)[:,None]>>np.arange(n))&1)          # points, signs
    flip=[np.arange(N)^(1<<i) for i in range(n)]
    lev=np.array([bin(k).count("1") for k in range(N)])
    H=np.array([[(-1)**bin(a&b).count("1") for b in range(N)] for a in range(N)],float)  # Walsh matrix
    return N,X,flip,lev,H
n=6; N,X,flip,lev,H=setup(n)
D=lambda i,u:(u-u[flip[i]])/2
Lap=lambda u:sum(D(i,u) for i in range(n))
def P(t,u): return H @ (np.exp(-t*lev)*(H @ u))/N
Gam=lambda u:sum(D(i,u)**2 for i in range(n))
Gam2=lambda u:Gam(u)+sum(D(i,D(j,u))**2 for i in range(n) for j in range(n) if i!=j)
def quants(f,q,t,T):
    a=q-1; u=P(t,f); g=P(T,u*u); G=P(T,Gam(u)); K=P(T,Gam2(u)); B=np.mean(g**q); w=g**q/B
    nu=Lap(g)/g; nua=Lap(g**a)/g**a; mu=a*nu+nua; th=G/g; E=lambda v:np.mean(w*v); Cov=lambda v,z:E(v*z)-E(v)*E(z)
    return dict(b=np.log(B),N=E(th),kap=E(nu),mu=mu,th=th,g=g,G=G,K=K,u=u,E=E,Cov=Cov,nu=nu,nua=nua)
bad=0; worst2=worst3=-9; derr=0; w3=w5=-9; w6=0; wC=-9
for trial in range(300):
    f=rng.normal(size=N)*(rng.random(N)<rng.choice([.1,.4,1.]))+0.0
    if trial%3==0: f=H[:,rng.integers(N,size=3)] @ rng.normal(size=3)     # sparse spectrum
    q=1+rng.random()*0.999 if trial%5 else 2.0; q=max(q,1.001); a=q-1
    t=rng.choice([0,.01,.1,.5,1.])*rng.random(); T=10**rng.uniform(-2.5,.3); c=1/np.expm1(2*T)
    s=quants(f,q,t,T)
    worst2=max(worst2,np.max(s['G']**2-s['g']*(s['K']+c*s['G']))/np.max(s['G']**2))     # Lemma 2
    g=np.exp(rng.normal(size=N)*rng.choice([.3,1,3])); w=g**q; nu=Lap(g)/g; na=Lap(g**a)/g**a; mu=a*nu+na
    worst3=max(worst3,-np.sum(w*mu*(nu-na))/np.sum(w*abs(mu*(nu-na)+1e-300)))            # Lemma 3
    h=1e-4; Ft=lambda tt,TT:quants(f,q,tt,TT)
    p1,p0=Ft(t+h,T),Ft(t,T); T1,T0=Ft(t,T+h),Ft(t,T-h); m1=Ft(t+h,T)
    dtb=(Ft(t+2*h,T)['b']-p0['b'])/(2*h) if t<h else (p1['b']-Ft(t-h,T)['b'])/(2*h)
    dTb=(T1['b']-T0['b'])/(2*h); dTN=(T1['N']-T0['N'])/(2*h); dTk=(T1['kap']-T0['kap'])/(2*h)
    if t>h:
        dtN=(p1['N']-Ft(t-h,T)['N'])/(2*h); dtk=(p1['kap']-Ft(t-h,T)['kap'])/(2*h)
        V=s['Cov']; scale=1+abs(dtN)+abs(dtk)+s['N']*c
        derr=max(derr,abs(dtb+q*s['kap']+2*q*s['N'])/(1+abs(dtb)),abs(dTb+q*s['kap'])/(1+abs(dTb)),abs(dTN+V(s['th'],s['mu']))/scale,abs(dtk-dTk+2*V(s['th'],s['mu']))/scale)
        w3=max(w3,(dTk+V(s['mu'],s['mu'])/q)/scale); w5=max(w5,(dtN+V(s['th'],s['mu'])+2*q*V(s['th'],s['th'])-2*c*s['N'])/scale)
    w6=max(w6,s['kap']/s['N'] if s['N']>1e-9 else 0)
    # Theorem C along a line
    L=10**rng.uniform(-1,1.5); t1=t; T1_=T; Q0=s['N']+(L+1)/2*s['kap']
    if Q0>1e-9:
        for dt in (.01,.1,.5,2.):
            z=quants(f,q,t1+dt,T1_+L*dt); wC=max(wC,(z['N']+(L+1)/2*z['kap'])/(Q0*(1-np.exp(-2*T1_))**(-1/L)))
print("Lemma 2 max (lhs-rhs)/max lhs %.2e | Lemma 3 max(-E mu(nu-nu_a))/norm %.2e"%(worst2,worst3))
print("Lemma 4 (i),(ii),(iv) max rel. error of finite differences %.2e | (iii) max excess %.2e | (v) max excess %.2e | (vi) max kappa/N %.3f (<=8)"%(derr,w3,w5,w6))
print("Theorem C: max Q(t)/[(1-e^{-2T1})^{-1/L}Q(t1)] = %.4f (<=1)"%wC)
