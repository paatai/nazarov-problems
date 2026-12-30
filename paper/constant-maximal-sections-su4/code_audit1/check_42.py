# Curated by Paata Ivanisvili
# Own test of (4.2), Pi(u) A_f(u,0) = (6/5) c_E int_t f Pi |<x,u>|^5 dx, for the weights f = exp(-|x|^2/2) p(x), p = 1, tr x^4, (tr x^3)^2 in place of 1_K.
# Left side: Gaussian mean over u^perp in E (Monte Carlo with Hermitian matrices). Right side: integral over t = R^3 (polar coordinates, product rule).
import numpy as np
from numpy.polynomial.legendre import leggauss
P=lambda a,b,c:(a*a-b*b)*(a*a-c*c)*(b*b-c*c)
ev=lambda a,b,c:np.array([(a+b+c)/2,(a-b-c)/2,(-a+b-c)/2,(-a-b+c)/2])
ps=[lambda e:1+0*e[0],lambda e:(e**4).sum(0),lambda e:(e**3).sum(0)**2]; deg=[0,4,6]
z,wz=leggauss(400); n=1600; t=(np.arange(n)+.5)*2*np.pi/n; ZZ,TT=np.meshgrid(z,t,indexing='ij'); s=np.sqrt(1-ZZ**2); O=(s*np.cos(TT),s*np.sin(TT),ZZ); W=wz[:,None]*2*np.pi/n
from math import gamma,pi
rad=lambda k:2**((k-1)/2)*gamma((k+1)/2)                       # int_0^infty r^k exp(-r^2/2) dr
cE=(2*pi)**7.5/(rad(14)*(W*P(*O)**2).sum())
rng=np.random.default_rng(1); D=np.array([[1,-1,0,0],[1,1,-2,0],[1,1,1,-3]])/np.sqrt([[2],[6],[12]])
def sample(N):
    M=np.zeros((N,4,4),complex)
    for i in range(4):
        for j in range(i+1,4): M[:,i,j]=(rng.normal(size=N)+1j*rng.normal(size=N))/np.sqrt(2); M[:,j,i]=M[:,i,j].conj()
    d=rng.normal(size=(N,3)) @ D
    for i in range(4): M[:,i,i]=d[:,i]
    return M
print('c_E = %.6e'%cE)
for u in ([.8,.5,.2],[.75,.6,-.1],[.9,.4,0]):
    u=np.array(u)/np.linalg.norm(u); U=np.diag(ev(*u)); M=np.concatenate([(lambda x:np.linalg.eigvalsh(x-np.einsum('kij,ji->k',x,U).real[:,None,None]*U))(sample(200000)) for _ in range(5)]).T
    for k,(p,dg) in enumerate(zip(ps,deg)):
        v=p(M); L=P(*u)*(2*pi)**7*v.mean(); err=P(*u)*(2*pi)**7*v.std()/len(v)**.5
        R=1.2*cE*rad(2+6+5+dg)*(W*p(ev(*O))*P(*O)*abs(sum(a*b for a,b in zip(O,u)))**5).sum()
        print('u = (%.3f, %.3f, %.3f), weight %d: left %.5e +- %.1e, right %.5e, ratio %.5f'%(*u,k,L,err,R,L/R))
