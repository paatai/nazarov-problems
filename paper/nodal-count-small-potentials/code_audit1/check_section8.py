# Curated by Paata Ivanisvili
# independent checks of the formulas of Section 8 (numerical, random points)
import numpy as np
from math import comb
rng=np.random.default_rng(7)
def frame(w):
    a=np.eye(3)[np.argmin(abs(w))]; u=np.cross(w,a); u/=np.linalg.norm(u); return u,np.cross(w,u)
th=(np.arange(4096)+.5)*2*np.pi/4096
def circ(w): u,v=frame(w); return np.outer(np.cos(th),u)+np.outer(np.sin(th),v)
def mean(f,w): return f(circ(w)).mean()
def rnd(): x=rng.normal(size=3); return x/np.linalg.norm(x)
# Remark 8.4: g_k
def g(k,s): return -.5 if k==0 else comb(2*k,k)/4**k*(1-s)**(k-1)*((2*k+1)*s-1)/(2*k+2)
e=0
for k in range(6):
    for _ in range(20):
        w=rnd(); e=max(e,abs(mean(lambda x:(x[:,0]**2-x[:,2]**2)*x[:,1]**(2*k),w)-(w[0]**2-w[2]**2)*g(k,w[1]**2)))
print('g_k error',e)
e=max(abs(mean(lambda x:8/3*(x[:,2]**4-x[:,0]**4),w)-(w[0]**2-w[2]**2)*(1+w[1]**2)) for w in (rnd() for _ in range(50))); print('V_0 for p=2, error',e)
# (8.4) mean of q + eps x1^4
d=np.array([-.3,.5,1.7]); eps=.4
Vb=lambda w:.5*(d.sum()-(d*w**2).sum(-1))+3*eps/8*(1-w[...,0]**2)**2
e=max(abs(mean(lambda x:(d*x**2).sum(1)+eps*x[:,0]**4,w)-Vb(w)) for w in (rnd() for _ in range(50))); print('(8.4) error',e)
# Lemma 8.2: slopes of b_inf along C_x at the four points
e=e2=0
for _ in range(200):
    x=rnd(); E=rng.uniform(-.95,.95); al=.5*np.arccos(E)
    for ph in (al,-al,np.pi+al,np.pi-al):
        # point of C_x with longitude ph : tan(th0) from x.w=0
        h=x[0]*np.cos(ph)+x[2]*np.sin(ph); t=np.arctan2(x[1],-h); t=t if t>0 else t+np.pi
        w=np.array([np.sin(t)*np.cos(ph),np.cos(t),np.sin(t)*np.sin(ph)]); assert abs(w@x)<1e-12
        tau=np.cross(x,w); b=lambda w:(w[0]**2-w[2]**2)/(w[0]**2+w[2]**2); s=1e-5
        num=abs(b(w*np.cos(s)+tau*np.sin(s))-b(w*np.cos(s)-tau*np.sin(s)))/(2*s)
        e=max(e,abs(num-2*np.sqrt(1-E*E)/abs(x[1])*(x[1]**2+h*h))/(1+num))
print('Lemma 8.2 slope formula, relative error',e)
# Lemma 8.6: Fourier coefficients of F on C_x in the basis f1,f2
e=0
for _ in range(100):
    x=rnd(); r=1-x[0]**2; f1=(np.eye(3)[0]-x[0]*x)/np.sqrt(r); f2=np.cross(x,np.eye(3)[0])/np.sqrt(r)
    c=np.outer(np.cos(th),f1)+np.outer(np.sin(th),f2); F=Vb(c)
    q=(d*x**2).sum()
    P=-.25*(d[0]-2*d[0]*x[0]**2+x[0]**2*q-d[1]*x[2]**2-d[2]*x[1]**2)+3*eps/8*(r**3/2-r**2)
    a1,a2,a3=P/r,-.5*(d[2]-d[1])*x.prod()/r,3*eps*r*r/64
    co=[2*(F*np.cos(2*th)).mean(),2*(F*np.sin(2*th)).mean(),2*(F*np.cos(4*th)).mean(),2*(F*np.sin(4*th)).mean()]
    e=max(e,abs(co[0]-a1),abs(co[1]-a2),abs(co[2]-a3),abs(co[3]))
print('Lemma 8.6 coefficients, error',e, ' P(e2)=',.25*(d[2]-d[0])-3*eps/16)
# Lemma 8.6 conclusion: slopes at the two zeros mod pi differ unless x in Z ; and the elimination identity
import itertools
bad=0;tot=0;mn=9
for _ in range(3000):
    x=rnd(); r=1-x[0]**2; f1=(np.eye(3)[0]-x[0]*x)/np.sqrt(r); f2=np.cross(x,np.eye(3)[0])/np.sqrt(r)
    c=np.outer(np.cos(th),f1)+np.outer(np.sin(th),f2); F=Vb(c); E=rng.uniform(F.min(),F.max())
    s=np.nonzero((F[:2048]-E)*(np.roll(F,-1)[:2048]-E)<0)[0]
    if len(s)!=2: continue
    dF=np.gradient(F,th[1]-th[0]); tot+=1; q=abs(abs(dF[s[0]])-abs(dF[s[1]])); mn=min(mn,q)
print('two-zero cases',tot,' smallest difference of |slopes|',mn)
