# Curated by Paata Ivanisvili
# independent check of Lemma 3.1 (integer flow) and of the exchange step on a finite window
import numpy as np
rng=np.random.default_rng(7); N=420
z=(rng.normal(size=N)+1j*rng.normal(size=N))/np.sqrt(2)
from math import lgamma
lf=np.array([0.5*lgamma(n+1) for n in range(N)])
def F(w):
    w=np.asarray(w,complex); r=np.abs(w); a=np.angle(w)
    with np.errstate(divide='ignore'): lr=np.where(r>0,np.log(np.maximum(r,1e-300)),-1e3)
    n=np.arange(N)
    return (z*np.exp(n*lr[...,None]-lf-r[...,None]**2/2+1j*n*a[...,None])).sum(-1)   # F e^{-|w|^2/2}
q=np.exp(-np.pi)
def sig(w):                                       # sigma e^{-|w|^2/2}, by reduction to the cell and (2.5)
    s=np.sqrt(np.pi); w=np.asarray(w,complex); a=np.round(w.real/s); b=np.round(w.imag/s); om=s*(a+1j*b); u=w-om
    v=np.pi*u/s; th=sum(2*(-1)**n*q**((n+.5)**2)*np.sin((2*n+1)*v) for n in range(6)); th1=sum(2*(-1)**n*q**((n+.5)**2)*(2*n+1) for n in range(6))
    s0=s/np.pi*np.exp(u*u/2)*th/th1; eps=np.where((a%2==0)&(b%2==0),1,-1)
    return eps*s0*np.exp(np.conj(om)*u+abs(om)**2/2-abs(w)**2/2)
s=np.sqrt(np.pi); L=5; m=400
def M(w): return F(w)/sig(w)
def side(a,b):
    t=np.linspace(0,1,m+1); w=a+(b-a)*t; v=M(w); return np.angle(v[1:]/v[:-1]).sum()/(2*np.pi), (np.angle(v[0])/(2*np.pi))%1,(np.angle(v[-1])/(2*np.pi))%1
g={}
for i in range(-L,L+1):
    for j in range(-L,L+1):
        c=s*(i+1j*j); h=s/2
        ends={(1,0):(h-1j*h,h+1j*h),(0,1):(h+1j*h,-h+1j*h),(-1,0):(-h+1j*h,-h-1j*h),(0,-1):(-h-1j*h,h-1j*h)}
        for d,(a,b) in ends.items():
            f,h1,h2=side(c+a,c+b); g[i,j,d]=f-h2+h1
err=max(abs(x-round(x)) for x in g.values())
anti=max(abs(g[i,j,d]+g[i+d[0],j+d[1],(-d[0],-d[1])]) for (i,j,d) in g if (i+d[0],j+d[1],(-d[0],-d[1])) in g)
# zeros by Newton from a fine grid (independent of the argument principle)
def newton(w):
    for _ in range(60):
        e=1e-6; P=lambda x: F(x)*np.exp(np.abs(x)**2/2-np.conj(w0)*x+abs(w0)**2/2)
        w0=w; f0=P(w); d=(P(w+e)-P(w-e))/(2*e); st=f0/d; st=np.where(abs(st)>.3,.3*st/np.maximum(abs(st),1e-300),st); w=w-st
    return w
R=(L+.5)*s; x=np.arange(-R,R,0.22); G=(x[:,None]+1j*x[None,:]).ravel(); w=newton(G); ok=(np.abs(F(w))<1e-8)&(abs(w.real)<R)&(abs(w.imag)<R); w=w[ok]
Z=[]
for a in w:
    if all(abs(a-b)>1e-4 for b in Z): Z.append(a)
n={}
for a in Z: k=(int(np.round(a.real/s)),int(np.round(a.imag/s))); n[k]=n.get(k,0)+1
bad=[k for k in [(i,j) for i in range(-L,L+1) for j in range(-L,L+1)] if round(sum(g[k[0],k[1],d] for d in [(1,0),(0,1),(-1,0),(0,-1)]))!=n.get(k,0)-1]
print("cells",(2*L+1)**2,"zeros found",len(Z)); print("max distance of g to integers %.1e, antisymmetry defect %.1e"%(err,anti)); print("cells violating (3.2):",len(bad)); print("mean |g| per edge %.3f, max %d"%(np.mean([abs(round(x)) for x in g.values()]),max(abs(round(x)) for x in g.values())))
