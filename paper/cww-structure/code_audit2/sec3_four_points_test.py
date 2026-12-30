# Curated by Paata Ivanisvili
# own numerical test of Theorem 3.1, Lemma 3.2, Lemma 3.3 (mixed derivatives computed by nested Taylor/automatic differentiation in mpmath)
import numpy as np, random
from mpmath import mp, mpf, sqrt, log, exp, erfc, pi, diff
rng=np.random.default_rng(5)
s3=np.sqrt(3)
def M(a,b): return (a+b)/np.sqrt(4+(b-a)**2)
# Theorem 3.1 on random and structured quadruples, long double
ld=np.longdouble
y=np.sort(rng.uniform(1,s3,size=(4000000,4)).astype(ld),axis=1)
# add clustered quadruples
k=1000000
c=rng.uniform(1,s3,size=(k,1)); e=10**rng.uniform(-2.5,-.3,size=(k,4))*rng.uniform(-1,1,size=(k,4))
y=np.concatenate([y,np.sort(np.clip(c+e,1,s3).astype(ld),axis=1)])
Y=[y[:,i] for i in range(4)]
m=lambda i,j:M(Y[i-1],Y[j-1])
L=M(m(1,4),m(2,3)); A=L-M(m(1,2),m(3,4)); B=L-M(m(1,3),m(2,4))
print("min (a), (b):",A.min(),B.min())
g=np.diff(y,axis=1); Dl=(y[:,3]-y[:,0])
print("min (a)/(gapprod-ish):",(A/( (g[:,0]*g[:,1]+g[:,1]*g[:,2]+g[:,0]*g[:,2])*Dl**2+1e-30))[Dl>.05].min())
# Lemma 3.2
def par(a,b):
    mu=(a+b)/2;h=(b-a)/2;d=1+h*h;return mu,h,d,mu/np.sqrt(d),1+b*h,1-a*h
ph=lambda x:np.exp(-x*x/2)
def P(a,b): 
    mu,h,d,mm,U,V=par(a,b); return np.log(U)-1.5*np.log(d)+(a*a-mm*mm)/2
def R(a,b):
    mu,h,d,mm,U,V=par(a,b); return np.log(V)-1.5*np.log(d)+(b*b-mm*mm)/2
def Pa(a,b):
    mu,h,d,mm,U,V=par(a,b);q=mu*mu-d; return h*h/2*(mu*(3-mu*mu+h*h)/(d*U)+h*q/d*(1/U+1/d))
def Rb(a,b):
    mu,h,d,mm,U,V=par(a,b);q=mu*mu-d; return h*h/2*(mu*(3-mu*mu+h*h)/(d*V)-h*q/d*(1/V+1/d))
def w(p,q):
    mu,h,d,mm,U,V=par(p,q); return ph(mm)*h*h*mu*(3-mu*mu+3*h*h)/(4*d**3.5*ph(p)*ph(q))
z=y[(y[:,3]-y[:,0])>1e-3][:3000000].astype(float); z1,z2,z3,z4=z.T
m14=M(z1,z4); n=M(z2,z3); w14=w(z1,z4)
S=np.where(n>=m14, .5*np.exp(P(m14,n))*Pa(m14,n)/ph(m14), .5*np.exp(R(n,m14))*Rb(n,m14)/ph(m14))
Q=np.where(n>=m14,P(m14,n),R(n,m14))
base=.5*np.exp(Q)*w14-.25*S*np.exp(P(z1,z4)+R(z1,z4))
K1=base-.25*w(M(z1,z2),M(z3,z4))*np.exp(P(z1,z2)+R(z3,z4)); K2=base-.25*w(M(z1,z3),M(z2,z4))*np.exp(P(z1,z3)+R(z2,z4))
print("max S/w14 (claimed <=0.79):",(S/w14).max(),"min K1/w14, K2/w14 (claimed >=0.027):",(K1/w14).min(),(K2/w14).min())
