# Curated by Paata Ivanisvili
# N054, Line 1: star tree with one critical point 0 of order 3 and four arcs, all angles rational (theta in {0, pi}); heights h_k free.
# Theorem 2(e) predicts dim V(E) = 2 for heights (h1,h2,h1,h2), also for four equal ones (E is then the preimage of two intervals under z^2),
# and dim V(E) = 1 for four different heights, although all angles are rational and the space NN(E) of Section 7 is infinite-dimensional.
import numpy as np
xg,wg=np.polynomial.legendre.leggauss(120); xg=(xg+1)/2; wg=wg/2
def cont(r):
    for i in range(1,len(r)):
        if abs(r[i]-r[i-1])>abs(r[i]+r[i-1]): r[i:]=-r[i:]
    return r
def Wa(c,k):                               # int_0^{a_k} F dz, F=z^3/sqrt(prod(z-c_j)), c=(a_0..a_3,b_0..b_3)
    a=c[k]; s=xg; z=a*(1-s**2); r=cont(np.sqrt(np.prod([z-c[j] for j in range(8) if j!=k],axis=0)*(-a)+0j))
    I=np.sum(wg*z**3*(2*s*a)/(s*r)); return I if I.real<0 else -I
def Wb(c,k):                               # half period int_{a_k}^{b_k} F dz along the segment (one side)
    a,b=c[k],c[k+4]; th=np.pi*xg; z=(a+b)/2-(b-a)/2*np.cos(th)
    r=cont(np.sqrt(np.prod([z-c[j] for j in range(8) if j not in (k,k+4)],axis=0)+0j))
    I=np.sum(wg*np.pi*z**3/r)*1j; return I if I.imag>0 else -I
def eqs(c,h): return np.array([Wa(c,k)+h[k] for k in range(4)]+[Wb(c,k)-1j*np.pi/4 for k in range(4)])
def newton(c,h):
    for it in range(40):
        f=eqs(c,h)
        if max(abs(f))<1e-12: break
        A=np.zeros((16,14)); e=1e-7
        for j in range(1,8):
            for q,d in enumerate((e,1j*e)):
                cc=c.copy(); cc[j]+=d; g=(eqs(cc,h)-f)/e; A[:,2*(j-1)+q]=np.r_[g.real,g.imag]
        x=np.linalg.lstsq(A,-np.r_[f.real,f.imag],rcond=None)[0]; c=c.copy(); c[1:]+=x[0::2]+1j*x[1::2]
    return c,max(abs(eqs(c,h)))
def trace(c,k,n=6000):
    f=lambda z: z**6/np.prod([z-d for d in c]); L=np.pi/4; r=f(c[k]+1e-9)*1e-9; t=1e-3*L
    z=c[k]-t*t/(4*r); F=np.sqrt(f(z)); F=-F if ((z-c[k])*np.conj(1j/F)).real<0 else F; dt=(L-2e-3*L)/n; pts=[z]
    def rhs(z,Fp):
        F=np.sqrt(f(z)); F=-F if abs(F-Fp)>abs(F+Fp) else F
        return 1j/F,F
    for i in range(n):
        k1,F1=rhs(z,F); k2,F2=rhs(z+dt*k1/2,F1); k3,F3=rhs(z+dt*k2/2,F2); k4,F4=rhs(z+dt*k3,F3)
        z=z+dt*(k1+2*k2+2*k3+k4)/6; F=F4; pts.append(z)
    return np.array(pts)
def spectrum(c,arcs):
    N=4; M=np.zeros((8,8))
    for A in arcs:
        z=(A[1:]+A[:-1])/2; dz=np.diff(A); ds=abs(dz); r=cont(np.sqrt(np.prod([z-d for d in c],axis=0)+0j)); h=1j/np.pi*(dz/ds)/r
        ph=np.array([(h*z**k).imag for k in range(N)]+[(h*z**k).real for k in range(N)]); M+=(ph*(abs(r)*ds)) @ ph.T
    d=np.diag(M); d=np.tile(d[:N]+d[N:],2); D=1/np.sqrt(d); return np.linalg.eigvalsh(D[:,None]*M*D[None,:])
# symmetric start: E = {z^4 in [A,B]}: choose A,B with the right levels
from math import cosh,sinh
c0=np.array([1.0*1j**k for k in range(4)]+[1.6*1j**k for k in range(4)],complex)
h0=-Wa(c0,0).real; per=Wb(c0,0).imag; print("start: height",round(h0,4),"half period/(pi/4)",round(per/(np.pi/4),6))
for name,h1 in (("heights (.5,.9,.5,.9)",[.5,.9,.5,.9]),("heights (.05,.6,.3,.15)",[.05,.6,.3,.15]),("heights (.02,.4,.1,.05)",[.02,.4,.1,.05]),("heights (.6,.6,.6,.6)",[.6]*4)):
    c=c0
    for t in np.linspace(0,1,81)[1:]: c,err=newton(c,(1-t)*np.full(4,h0)+t*np.array(h1))
    arcs=[trace(c,k) for k in range(4)]; gap=max(abs(arcs[k][-1]-c[k+4]) for k in range(4)); ev=spectrum(c,arcs)
    print(name,"residual %.0e, trajectories end at b_k up to %.0e; smallest eigenvalues"%(err,gap),["%.1e"%e for e in ev[:4]])
    print("    arguments of a_k/(i^k a_0):",np.round(np.angle(c[:4]/(1j**np.arange(4))/c[0]),4))
