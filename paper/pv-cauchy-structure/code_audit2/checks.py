"""Spot checks for paper audit 2: Lemma 3.2(a) (random triples), the example of Remark 10.2, Theorem 4(a) for two intervals."""
import numpy as np
rng=np.random.default_rng(0)
# Lemma 3.2(a): S>=0 for random Phi with Lipschitz constant <= 1/100
def chi(t):
    s=np.clip(t-1,0,1); f=lambda u: np.where(u>0,np.exp(-1/np.maximum(u,1e-12)),0); return f(s)/(f(s)+f(1-s))
n=4000000; d=0.01
P=rng.normal(size=(n,3,2)); P[:,1]=P[:,0]+(P[:,1]-P[:,0])*10**rng.uniform(-1.5,0.3,(n,1)); z=P[...,0]+1j*P[...,1]
side=np.stack([abs(z[:,1]-z[:,2]),abs(z[:,0]-z[:,2]),abs(z[:,0]-z[:,1])],1)
base=side[np.arange(n),rng.integers(0,3,n)]*rng.uniform(0.4,1.2,n)
Phi=np.repeat(base[:,None],3,1); 
# perturb Phi at the points within the Lipschitz condition
e=rng.uniform(-0.5,0.5,(n,3))*d*side.min(1)[:,None]; Phi=np.maximum(Phi+e,1e-9)
def k(i,j):
    r=abs(z[:,i]-z[:,j]); return chi(r/((Phi[:,i]+Phi[:,j])/2))/(z[:,i]-z[:,j])
S=(k(0,1)*np.conj(k(0,2))+k(1,0)*np.conj(k(1,2))+k(2,0)*np.conj(k(2,1))).real
scale=(abs(k(0,1)*k(0,2))+abs(k(1,0)*k(1,2))+abs(k(2,0)*k(2,1)))+1e-300
print("Lemma 3.2(a): min S/scale over %d triples: %.2e ; share with some 0<chi<1: %.2f"%(n,(S/scale).min(),np.mean((Phi.mean(1)<side.max(1))&(2*Phi.mean(1)>side.min(1)))))
# Remark 10.2: example with an atom
from scipy.integrate import quad
a,b,e0=1.0,2.0,0.5
dens=lambda x:(x*x-e0)/(np.pi*abs(x)*np.sqrt((x*x-a*a)*(b*b-x*x)))
g=lambda t:(lambda x:dens(x))((a+b)/2+(b-a)/2*np.sin(t))*(b-a)/2*np.cos(t)
m=2*quad(g,-np.pi/2,np.pi/2)[0]; print("Remark 10.2: mass of the density + e/(ab) = %.10f (claimed 1)"%(m+e0/(a*b)))
def pv(x):
    h=lambda t:((a+b)/2+(b-a)/2*np.sin(t)); t0=np.arcsin((x-(a+b)/2)/((b-a)/2))
    F=lambda t:(g(t)/(x-h(t)) if abs(t-t0)>1e-9 else 0.0); s=0
    G=lambda u:F(t0+u)+F(t0-u); L=min(np.pi/2-t0,np.pi/2+t0); s=quad(G,1e-7,L,limit=400)[0]
    s+=quad(F,-np.pi/2,t0-L,limit=200)[0] if t0-L>-np.pi/2+1e-12 else quad(F,t0+L,np.pi/2,limit=200)[0]
    s+=quad(lambda t:g(t)/(x+h(t)),-np.pi/2,np.pi/2)[0]; return s
for x in (1.2,1.7): print("   p.v. of the continuous part at x=%.1f: %.6f ; claimed -e/(abx) = %.6f"%(x,pv(x),-e0/(a*b*x)))
# Theorem 4(a) for E=[-1,0] u [1,3]: p.v. of nu_E on E and total mass
I=[(-1.,0.),(1.,3.)]; hh=lambda x:sum(np.log(abs((x-p)/(x-q))) for p,q in I); w=lambda x:2/np.pi*np.cosh(hh(x)/2)
par=lambda p,q:(lambda t:w((p+q)/2+(q-p)/2*np.sin(t))*(q-p)/2*np.cos(t))
print("Theorem 4(a): mass %.8f, |E| = 3"%sum(quad(par(p,q),-np.pi/2,np.pi/2)[0] for p,q in I))
