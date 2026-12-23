# Curated by Paata Ivanisvili
# Independent numerical control of the elementary inequalities (as printed in main.tex)
import numpy as np
rng=np.random.default_rng(20261222)
N=400000
def pts(n):
    a=rng.random(n); k=rng.integers(0,4,n)
    u=10.0**(-rng.uniform(0,12,n))
    p=np.where(k==0,a,np.where(k==1,u*0.5,np.where(k==2,1-0.5*u,0.5+0.5*(a-0.5)*u)))
    return np.clip(p,0,1)
th=lambda p:np.arcsin(np.sqrt(p))
v=lambda p:p*(1-p)
def theta_from(p):  # accurate near 1
    return np.arctan2(np.sqrt(p),np.sqrt(1-p))
def rep(name,bad,extra=''):
    print(f"{name:58s} violations {int(np.sum(bad))} {extra}")
p=pts(N); y=pts(N)
mix=rng.random(N)<0.5
y=np.where(mix,np.clip(p+v(p)*rng.normal(size=N)*10.0**(-rng.uniform(0,6,N)),0,1),y)
s=np.abs(theta_from(p)-theta_from(y)); d=np.abs(p-y); tol=1e-9
rep("(2.1) lower",(4/np.pi**2)*s*np.maximum(s,np.sqrt(v(p)))>d*(1+1e-6)+1e-15)
rep("(2.1) upper",d>s*(2*np.sqrt(v(p))+s)*(1+1e-6)+1e-15)
rep("(2.1) |p-y|<=sigma",d>s*(1+1e-6)+1e-15)
n=2.0**rng.integers(0,40,N)
D=np.maximum(np.sqrt(v(p)/n),1/n)
sc=s*np.sqrt(n)
rep("(a) |y-p|<=(2s+s^2)Delta",d>(2*sc+sc**2)*D*(1+1e-6)+1e-15)
A=np.maximum(1,d/D); rep("(b) sigma<=3A n^-1/2",s>3*A/np.sqrt(n)*(1+1e-6)+1e-12)
m=s<=np.sqrt(v(p))/8
rep("(c) |y-p|<=0.27 v",(d>0.27*v(p)*(1+1e-6)+1e-15)&m,f"tested {m.sum()}")
rep("(c) |sqrt v - sqrt v|<=sigma",np.abs(np.sqrt(v(y))-np.sqrt(v(p)))>s*(1+1e-6)+1e-12)
# entropy with high precision via log1p
ok=(y>0)&(y<1)&(y>1e-12)&(1-y>1e-12)
P,Y=p[ok],y[ok]
def KL(P,Y):
    t1=np.where(P>0,P*np.log(np.where(P>0,P,1)/Y),0); t2=np.where(P<1,(1-P)*np.log(np.where(P<1,1-P,1)/(1-Y)),0)
    return t1+t2
K=KL(P,Y); S=s[ok]
rep("(2.2) sigma^2<=D",S**2>K+1e-12+1e-9*S**2); rep("(2.2) D<=(p-y)^2/v(y)",K>(P-Y)**2/v(Y)*(1+1e-7)+1e-12)
# Lemma 2.1(a)
lp=rng.uniform(-14,14,N); l=np.where(rng.random(N)<.5,rng.normal(size=N)*3,rng.uniform(-14,14,N)); ly=lp-l
sig=lambda t:1/(1+np.exp(-t)); B=lambda t:np.logaddexp(0,t)
pp,yy=sig(lp),sig(ly)
DD=B(ly)-B(lp)-pp*(ly-lp)
t=np.minimum(1,1/np.maximum(np.abs(l),1e-300))
Kt=(B(lp+t*l)-B(lp))-t*(B(lp)-B(ly))     # log E_p Lambda^t
good=np.abs(l)>1e-3
rep("L2.1(a) K(t)<=9 t D",(Kt>9*t*DD*(1+1e-6)+1e-13)&good,f"max ratio K/(tD) {np.max((Kt/(t*DD))[good]):.3f}")
rep("L2.1(a) D>=t l^2 v/(2e)",(DD<t*l**2*pp*sig(-lp)/(2*np.e)*(1-1e-6)-1e-13)&good)
# Lemma 2.1(b)
P=pts(N); P=np.clip(P,1e-12,1-1e-12); h=v(P)*rng.uniform(-1,1,N)
z=(2*h+(1-2*P)*h**2/v(P))/(1+h**2/v(P))
rep("L2.1(b) |z-p|<=3|h|",np.abs(z)>3*np.abs(h)*(1+1e-12)); rep("L2.1(b) z in [0,1]",(P+z<-1e-15)|(P+z>1+1e-15))
# Lemma 2.2 claim
P=pts(N); nn=np.floor(2.0**rng.uniform(0,30,N)); De=np.maximum(np.sqrt(v(P)/nn),1/nn); r=4*De
ph=rng.uniform(0,2*np.pi,N); rad=r*np.sqrt(rng.random(N)); rad=np.where(rng.random(N)<.5,r,rad)
zz=P+rad*np.exp(1j*ph); ss=np.abs(zz)+np.abs(1-zz)
rep("L2.2 s^N<=e^64",nn*np.log(ss)>64); rep("L2.2 ||z|/s-p|<=3rho",np.abs(np.abs(zz)/ss-P)>3*r*(1+1e-9)+1e-15,f"max N log s {np.max(nn*np.log(ss)):.2f}")
# Lemma 3.4 case 1: L<=36 D
t0=-10.0**rng.uniform(-3,1.5,N); t1=t0+1+10.0**rng.uniform(-6,1.5,N); pr=sig(t0)
L=B(t1)-B(t0); DD=B(t1)-B(t0)-pr*(t1-t0)
rep("L3.4 L<=36D",L>36*DD,f"max L/D {np.max(L/DD):.2f}")
# (1-3p/4)<=(1-p)^(1/2)
q=np.linspace(0,.5,100001); rep("L7.1(b) 1-3p/4<=sqrt(1-p)",1-.75*q>np.sqrt(1-q)+1e-15)
print("sum_{k>=1}(4+k)^-2 =",np.pi**2/6-sum(1/k**2 for k in range(1,5)))
