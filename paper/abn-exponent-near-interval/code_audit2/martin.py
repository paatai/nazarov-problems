# Curated by Paata Ivanisvili
# Martin function u_E of a finite union E = U[a_j,b_j] (hyperelliptic formula).
# On E: u' = P/sqrt|D| up to sign, P monic of degree N with one zero in every component,
# D = prod (w-a_j)(w-b_j); condition: integral over every component vanishes.
import numpy as np
from numpy.polynomial.legendre import leggauss
GX,GW=leggauss(160)
def gc(n):
    k=np.arange(1,n+1); return np.cos((2*k-1)*np.pi/(2*n)), np.pi/n
class Martin:
    def __init__(s,E,n=400):
        s.E=np.array(sorted([tuple(e) for e in E]),float); s.N=len(s.E)
        s.ends=s.E.flatten(); N=s.N
        s.c=0.5*(s.ends[0]+s.ends[-1]); s.L=0.5*(s.ends[-1]-s.ends[0])
        x,w=gc(n)
        # basis: P(w)=prod_j (w-c_j) + sum_k q_k prod_{j!=k}(w-c_j), c_j the centres
        s.cen=s.E.mean(axis=1)
        A=np.zeros((N,N)); rhs=np.zeros(N)
        for g in range(N):
            a,b=s.E[g]; t=0.5*(a+b)+0.5*(b-a)*x
            f=1/np.sqrt(np.prod([np.abs(t-e)/s.L for i,e in enumerate(s.ends) if i not in (2*g,2*g+1)],axis=0)) if N>1 else np.ones_like(t)
            for k in range(N): A[g,k]=np.sum(f*s.basis(t,k))*w
            rhs[g]=-np.sum(f*s.basis(t,-1))*w
        s.q=np.linalg.solve(A,rhs)
    def basis(s,t,k):
        r=np.ones_like(t)
        for j in range(s.N):
            if j!=k: r=r*(t-s.cen[j])/s.L
        return r
    def P(s,t):
        r=s.basis(t,-1)
        for k in range(s.N): r=r+s.q[k]*s.basis(t,k)
        return r
    def u(s,xx):
        xx=np.atleast_1d(np.asarray(xx,float)); out=np.zeros(len(xx))
        th=0.5*(GX+1); wt=0.5*GW
        for i,xv in enumerate(xx):
            for j in range(s.N):
                a,b=s.E[j]
                if a<xv<b:
                    e0=a if xv-a<=b-xv else b; ie=2*j if e0==a else 2*j+1
                    h=xv-e0; w=e0+h*th**2
                    d=np.prod([np.abs(w-e)/s.L for i2,e in enumerate(s.ends) if i2!=ie],axis=0)
                    out[i]=abs(np.sum(wt*2*h*s.P(w)/(np.sqrt(d)*np.sqrt(abs(h)/s.L))))
        return out
    def comp_max(s,j):
        a,b=s.E[j]; g=lambda x:s.u(x)[0]
        lo,hi=a,b
        for _ in range(70):
            m1=lo+(hi-lo)*0.382; m2=lo+(hi-lo)*0.618
            if g(m1)<g(m2): lo=m1
            else: hi=m2
        x=0.5*(lo+hi); return g(x),x
    def max(s): return max(s.comp_max(j) for j in range(s.N))
    def m(s): return s.max()[0]
    def d(s): return float(np.sum(s.E[:,1]-s.E[:,0])-2*s.m())
    def uz(s,z):
        """value at complex z (via Poisson integral of the values on E)"""
        z=complex(z); y=abs(z.imag)
        if not hasattr(s,"nodes"):
            T=[];V=[]; x,w=gc(300)
            for a,b in s.E:
                t=0.5*(a+b)+0.5*(b-a)*x; T.append(t); V.append(w*s.u(t)*np.sqrt(np.maximum((t-a)*(b-t),0)))
            s.nodes=np.concatenate(T); s.vals=np.concatenate(V)
        tot=np.sum(s.vals*y/np.pi/((s.nodes-z.real)**2+y*y))
        return y+tot
if __name__=="__main__":
    M=Martin([(-.5,.5)]); print(M.u([0,.3]),[.5,.4])
    M=Martin([(-1,-.2),(.2,1)]); print(M.u([.6,.9,-.6,.3])); print(M.max(), M.d())
    M=Martin([(-.5,.5),(.51,.52),(.7,.71),(3,3.05)]); print(M.max(), M.d(), [M.comp_max(j) for j in range(4)])
    z=0.3+0.2j; K=Martin([(-.5,.5)]); print(K.uz(z), ((.25-z*z)**.5).real)
