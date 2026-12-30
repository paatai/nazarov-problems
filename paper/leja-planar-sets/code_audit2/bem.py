# Curated by Paata Ivanisvili
# Potentials on polygons and polygonal arcs: panels with constant density, exact logarithmic integrals, geometric refinement at the vertices.
import numpy as np
from scipy.linalg import lu_factor, lu_solve
def avlog(z,a,b):
    # mean of log|z-Y| over the segment [a,b]
    L=b-a; l=np.abs(L); u=(z-a)/L*l          # coordinates: segment = [0,l] on the real axis
    x=u.real; y=np.abs(u.imag)
    def F(s):  # primitive of log sqrt(s^2+y^2)
        r2=s*s+y*y
        with np.errstate(divide='ignore',invalid='ignore'):
            v=np.where(r2>0,0.5*s*np.log(np.where(r2>0,r2,1)),0)-s+np.where(y>0,y*np.arctan2(s,np.where(y>0,y,1)),0)
        return v
    return (F(l-x)-F(-x))/l
class Curve:
    def __init__(s,verts,closed,nper=44,ratio=0.62,mid=40):
        s.v=np.array(verts,complex); s.closed=closed; m=len(s.v); A=[];B=[];S=[]
        for i in range(m if closed else m-1):
            p,q=s.v[i],s.v[(i+1)%m]
            g=0.12*ratio**np.arange(nper,-1,-1); t=np.concatenate([[0],g,np.linspace(.12,.88,mid)[1:-1],1-g[::-1],[1]])
            P=p+(q-p)*t; A.append(P[:-1]);B.append(P[1:]);S+= [i]*(len(t)-1)
        s.a=np.concatenate(A);s.b=np.concatenate(B);s.side=np.array(S);s.c=(s.a+s.b)/2;N=len(s.c);s.N=N
        M=np.zeros((N+1,N+1)); M[:N,:N]=avlog(s.c[:,None],s.a[None],s.b[None]); M[:N,N]=1; M[N,:N]=1
        s.lu=lu_factor(M)
        r=np.zeros(N+1); r[N]=1; sol=lu_solve(s.lu,r); s.mu=sol[:N]; s.logcap=-sol[N]
    def pot(s,m,z):
        z=np.atleast_1d(z); return avlog(z[:,None],s.a[None],s.b[None]) @ m
    def g(s,z): return s.pot(s.mu,z)-s.logcap
    def hm(s,q):  # harmonic measure at q (masses of the panels) and the constant c: int log|x-Y| dw_q + c = log|x-q|
        r=np.append(np.log(np.abs(s.c-q)),1.0); sol=lu_solve(s.lu,r); return sol[:s.N],sol[s.N]
if __name__=='__main__':
    sq=Curve(np.array([0,1,1+1j,1j]),True); print('square: panels',sq.N,'cap',np.exp(sq.logcap),'exact 0.5901702995')
    tr=Curve(np.array([0,1,.5+np.sqrt(3)/2*1j]),True); print('triangle cap',np.exp(tr.logcap),'exact 0.4217539')
    be=Curve(np.array([np.exp(1j*np.pi/3),0,1]),False); print('bent segment 60 deg: cap',np.exp(be.logcap))
    for C,nm in ((sq,'square'),(tr,'triangle'),(be,'bent')):
        for q in (-.3+.2j,.4-1e-3j,1.7+1.1j)+((.4+.1j,) if C.closed else ()):
            m,c=C.hm(q); print(nm,'q',q,'constant %.8f  g(q) %.8f  min mass %.2e'%(c,C.g(q)[0],m.min()))
