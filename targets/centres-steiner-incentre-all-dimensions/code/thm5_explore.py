# Curated by Paata Ivanisvili
"""Exploration: condition for s,i in dimension d by averaging over the contact normals."""
import numpy as np
from math import *
from scipy.stats import norm
from scipy.integrate import quad
x,w=np.polynomial.legendre.leggauss(400)
def I(m,a,b,f=lambda t:1+0*t):
    if b<=a: return 0.0
    t=(a+b)/2+(b-a)/2*x; return ((b-a)/2*w*f(t)*np.sin(t)**(m-2)).sum()
def cm(m): return exp(lgamma(m/2)-lgamma((m-1)/2))/sqrt(pi)
def ER(m,a): return 1+cm(m)*(sin(a)**(m-1)/(m-1)+cos(a)*I(m,a,(pi+a)/2)-I(m,(pi+a)/2,pi))
def ED(m,a): return cm(m)*(sin(a)**(m-1)/(m-1)+cos(a)*I(m,a,a+pi/2))
def zR(m,a): return m*cm(m)*(I(m,(pi+a)/2,pi,lambda t:-np.cos(t))-I(m,(pi+a)/2,pi,lambda t:np.cos(t)**2))
def zD(m,a): return m*cm(m)*cos(a)**(m-1)/(m-1)   # extra from the ball; total gain E'(a)+zD
def mx(F,lo,hi):
    g=np.linspace(lo,hi,400); v=[F(t) for t in g]; i=int(np.argmax(v)); a,b=g[max(i-1,0)],g[min(i+1,399)]
    for _ in range(60):
        c,e=a+.382*(b-a),a+.618*(b-a)
        if F(c)<F(e): a=c
        else: b=e
    t=(a+b)/2; return (F(t),t) if F(t)>v[i] else (v[i],g[i])
def Lam(N):
    x0=norm.isf(1/N); return N*norm.pdf(x0)/sqrt(2*pi)
def m2(N):
    f=lambda u:min(1,2*N*norm.sf(sqrt(u))); return quad(f,0,60,limit=400)[0]
if __name__=="__main__":
    prev=None
    for d in list(range(7,31))+[35,40,50,60,70,80]:
        Ed,ad=mx(lambda a:ER(d,a),0,pi/2); E1,a1=mx(lambda a:ER(d-1,a),0,pi/2)
        Fd,bd=mx(lambda a:ED(d,a),0,pi/6); F1,b1=mx(lambda a:ED(d-1,a),0,pi/6)
        out=[]
        for (E,En,g0,gd) in ((E1,Ed,1+zR(d-1,a1),1+zR(d,ad)),(F1,Fd,F1+zD(d-1,b1),Fd+zD(d,bd))):
            r=(En-E)/gd; de=r/E; N=d+1; M2=m2(N); L=Lam(N)
            slack=g0*(1-.5*de*de-.5*sqrt(2*g0*de)*de)-de/2-sqrt(g0*de/2)-L-de*(1+M2)
            out.append('E=%.5f D=%.5f g=%.3f del=%.4f slack=%.3f'%(E,En-E,g0,de,slack))
        print('d=%d Lam=%.3f m2=%.2f | R: %s | D: %s'%(d,Lam(d+1),m2(d+1),*out),flush=True)
