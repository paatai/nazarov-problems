# Curated by Paata Ivanisvili
"""N131 paper audit 2: numerical test of Proposition 5.1 (D>0), of the ODEs of Section 5 and of the identity (6.2), from the definitions."""
import numpy as np
from numpy.polynomial.legendre import leggauss
pi=np.pi; e=lambda z: np.exp(2j*pi*z)
def prol(c,be,n=80):
    x,w=leggauss(n); t=c*x; wt=c*w; y=be*x; wy=be*w; K=np.exp(-2j*pi*np.outer(y,t)); A=(np.sqrt(wy)[:,None]*K*np.sqrt(wt)[None,:]); U,S,V=np.linalg.svd(A); f=(V[0].conj()/np.sqrt(wt)); f=(f/f[n//2]).real; lam=S[0]**2
    Psi=(K @ (wt*f)).real; psi=lambda s: (np.exp(2j*pi*np.multiply.outer(s,y)) @ (wy*Psi)).real/lam; return lam,psi,y,wy,Psi
class Obj:
    def __init__(s,c,be):
        s.c,s.be=c,be; s.lam,s.psi,s.y,s.wy,s.Psi=prol(c,be); x,w=leggauss(500); s.t=c*(x+1)/2; s.w=c*w/2; s.pt=s.psi(s.t)
    def b(s,z): return np.exp(-2j*pi*np.multiply.outer(z,s.t)) @ (s.w*s.pt)
    def bt(s,z):
        """formula of the proof of Lemma 4.1: G(z)=int (g(y')-g(z))/(z-y') dy' + g(z) log((z+be)/(z-be)), from below; g entire, extended by its integral formula"""
        z=np.asarray(z,complex); x,w=leggauss(120); T=s.c*x; W=s.c*w; g=lambda v: (np.exp(-2j*pi*np.multiply.outer(v,T)) @ (W*s.psi(T)))*e(s.c*v)
        gz=g(z); gy=g(s.y+0j); I=np.array([np.sum(s.wy*(gy-q)/(v-s.y)) for q,v in zip(gz,z)]); L=np.log((z+s.be)/(z-s.be)+0j); L=np.where((abs(z.imag)<1e-14)&(abs(z.real)<s.be),np.log(abs((z.real+s.be)/(z.real-s.be)))+1j*pi,L)
        return e(-s.c*z)/(2j*pi*s.lam)*(I+gz*L)
    def D(s,y): return s.lam-(abs(y)<s.be)+2*s.lam*(s.bt(y)/s.b(y)).real
if __name__=="__main__":
    for c,be in ((.5,.3),(.5,1.),(1.,1.2),(.7,3.)):
        o=Obj(c,be); yi=np.linspace(1e-3,be-1e-6,400)+1.234e-7; yo=be+np.linspace(1e-6,12/c,4000)+1.1e-7; r=o.D(yi)-(1-o.lam)
        print("c=%.2f beta=%.2f lambda=%.10f: min of D-(1-lambda) inside I %.2e, min of D outside %.3e, max|Re b_t-(1/lam-1)X| %.1e"%(c,be,o.lam,r.min(),o.D(yo).min(),abs(o.bt(yi).real-(1/o.lam-1)*o.b(yi).real).max()))
