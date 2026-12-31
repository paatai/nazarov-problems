# Curated by Paata Ivanisvili
# Small numerical tests of lemmas and formulas (random points; try to refute). 
import numpy as np
from mpmath import mp, mpf, quad, log
rng=np.random.default_rng(3); l=np.log(2); Ks=np.log2(np.e*l); lg=np.log2
# Lemma 2.2: 2E1(z)-E1(z+)-Z_q(z-)>=0 for vertical and horizontal jumps, and (2.9)
def E1(u,v): 
    with np.errstate(divide='ignore',invalid='ignore'): r=u*v*((1-u)*-lg(v)-lg(u))
    return np.where((u<=0)|(v<=0),0,r)
def Zq(u,v,q):
    with np.errstate(divide='ignore',invalid='ignore'):
        a=np.where(u>0,u*v*-lg(np.where(u>0,u,1)),0)
        return np.where(u<=q*l,a+q*(1-u)*(1-v),np.where(u*v<=q*l,a+(1-u)*(q+u*v*lg(np.where(u>0,u,1)/(np.e*q*l))),E1(u,v)))
n=2000000; u=rng.random(n)**3; vp=rng.random(n)**2; vm=vp*rng.random(n)**2; m1=2*E1(u,(vp+vm)/2)-E1(u,vp)-Zq(u,vm,u*vp); up=rng.random(n)**2; um=up*rng.random(n)**2; v=rng.random(n)**3; m2=2*E1((up+um)/2,v)-E1(up,v)-Zq(um,v,up*v)-.5*v*-lg(v)*(up-um)**2
print('Lemma 2.2: min vertical %.2e, horizontal with the gain (2.9) %.2e'%((m1/(u*vp)).min(),(m2/(up*v)).min()))
# Lemma 5.5
phi=lambda x:x*np.log(x)-x+1; phs=lambda x:x-1-np.log(x); x=1+np.exp(rng.uniform(-6,12,n)); lim=l*(np.sqrt(x)-1)**2; xi=1+(x-1)*rng.random(n); ok=phs(xi)<=lim; s=1+(xi-1)*rng.random(n); d=.5*phi(x)+.5*phi(s)-phi((x+s)/2)-.5*(phi(s)-phi(xi)-(s-xi)*np.log(xi)); print('Lemma 5.5: min of the difference / (1+x) %.2e over %d triples; largest xi/x at the bound'%((d/(1+x))[ok].min(),ok.sum()))
# (5.1), (5.2): second differences of G
def Gs(u,nu):
    s=np.sqrt(2*nu); g=(u-u**4)/12; return np.where(2*nu<=u*u,g-u*(1-u)*nu+(1-u)*nu**2,np.where(s<=1,u/12*(1-s)**3*(1+3*s),0))
for eps in (.05,.01):
    la=(1+eps)**6/(1-eps); mu=(1+eps)**3/(1-eps); us=eps**2/8
    G=lambda u,nu: la*Gs(u,nu/mu)+eps/2*(1-u)*np.maximum(2/eps*np.minimum(u,us)-nu,0)**2
    h=1e-5; u=rng.random(n)*(1-4*h)+2*h; nu=rng.random(n)**2*1.3+2*h; a=(G(u,nu+h)-2*G(u,nu)+G(u,nu-h))/h**2-(2-eps)*(1-u); b=(G(u+h,nu)-2*G(u,nu)+G(u-h,nu))/h**2-4/eps*(u<us+h); print('(5.2) eps=%.2f: max of G_nunu-(2-eps)(1-u) %.2e, of G_uu-(4/eps)1_{u<u*} %.2e; min G %.1e'%(eps,a.max(),b.max(),G(u,nu).min()))
# (5.8), (5.9)
dl=.01; u=rng.random(n); z=rng.random(n)**4*.9; g1=(u-u**4)/12; N=-u*z-(1-u)*z*z/(1+z)+dl**2*Gs(u,z/dl); Nb=-u*z+dl**2*g1-dl*u*(1-u)*z; L=(Nb-N)/(1-u)+dl*u*z; z0=np.minimum(z,.5*dl*u*u); F=lambda t:(z*t-t*t/2)-u*np.sqrt(dl/2)*(2*z*np.sqrt(t)-2/3*t**1.5); low=dl*u*z-z**3+2*(F(z)-F(z0)); print('(5.9): min of L - bound, relative to delta z + z^2: %.2e'%(((L-low)/(dl*z+z*z))[z>1e-6].min()))
# (5.19) for p=0 and the last sentence of Lemma 5.11
mp.dps=40
def test(k,kp,u,La,p=0):
    La=mpf(La); de=2**(-La); ka=de/La; S=lambda t: La*t*(1-t)+k(t); Sp=lambda t: La*(1-2*t)+kp(t); f=(1-ka*p)**mpf('.5')-quad(lambda t:(1+ka*Sp(t))**mpf('.5'),[u,(1+u)/2,1]); tau=u+ka*S(u); v=mpf(0); Lu=ka*p+f*f-(u-v)*tau; Nb=de**2*(u-u**4)/12; eta=u*u/2; K=quad(k,[u,1]); q=quad(lambda t:kp(t)**2,[u,1])/(4*La); return (Lu-Nb-ka*de*(u*(K+q)+k(u)*eta+p/de*(1-u)))/(ka*de/La),de
for La in (20,40):
    for u in (mpf('.3'),mpf('.01'),mpf('1e-4')):
        r1,de=test(lambda t:3*(1-t),lambda t:mpf(-3),u,La); r2,_=test(lambda t:3*t*(1-t),lambda t:3-6*t,u,La); print('Lemma 5.11, p=0, Lambda=%d, u=%s: error Lambda/(kappa delta A(u)) for k=3(1-t): %.3g; for k=3A(t): %.3g'%(La,mp.nstr(u,3),float(r1/(u*(1-u))),float(r2/(u*(1-u)))))
