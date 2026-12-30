# Curated by Paata Ivanisvili
# Audit of N054, part R5: polygons with all sides folded at the midpoints (Section 5.4).
# Triangle and quadrilateral of ARBITRARY shape: X = polygon/~ is a quotient of a torus, Z = 1/(P(w-p)-P(w0-p)), P = Weierstrass function, Z(w0) = oo.
# nu = image of (i/pi)dw on the half sides from v_j to the midpoint m_j (claim: nu(arc_j) = (i/2 pi) s_j = -(1/(2 pi i)) s_j).
import numpy as np
pi=np.pi
def reduce(o1,o2):  # Gauss reduction of the basis, so that Im(o2/o1) >= sqrt(3)/2 and few terms are needed
    while True:
        if abs(o2)<abs(o1): o1,o2=o2,o1
        k=round((o2/o1).real)
        if k==0: break
        o2-=k*o1
    return (o1,o2) if (o2/o1).imag>0 else (o1,-o2)
def wp(w,o1,o2,N=12):
    n=np.arange(-N,N+1); w=np.asarray(w,dtype=complex); a=pi/o1
    x=a*(w[...,None]-n*o2); s=np.sin(x); c=np.cos(x)
    m=np.arange(1,N+1); C=-1/3-2*(1/np.sin(a*m*o2)**2).sum()
    return a*a*(C+(1/s**2).sum(-1)), -2*a**3*(c/s**3).sum(-1)
class Poly:
    def __init__(self,v,w0):
        self.v=np.array(v,dtype=complex); m=len(v); self.s=np.roll(self.v,-1)-self.v; self.m=self.v+self.s/2
        assert (np.conj(self.v)*np.roll(self.v,-1)).imag.sum()>0   # counterclockwise
        if m==3: self.p=self.v[0]; o1,o2=self.s[0],self.s[1]
        else:    self.p=self.m[0]; o1,o2=2*(self.m[1]-self.m[0]),2*(self.m[3]-self.m[0])
        o1,o2=reduce(o1,o2); self.o=(o1,o2); self.w0=w0; self.E=wp(w0-self.p,*self.o)[0]
        self.area=abs((np.conj(self.v)*np.roll(self.v,-1)).imag.sum())/2
        self.e=np.array([wp(x/2,*self.o)[0] for x in (o1,o2,o1+o2)])
    def Z(self,w):
        P,D=wp(np.asarray(w)-self.p,*self.o); return 1/(P-self.E), -(P-self.E)**2/D     # Z(w), F = dw/dz
    def F2(self,z): return 1/(4*z*np.prod([(self.E-e)*z+1 for e in self.e],axis=0))      # derived from (P')^2 = 4 prod(P-e_k)
gx,gw=np.polynomial.legendre.leggauss(40)
def quad(f,a,b,panels=1):
    t=np.linspace(a,b,panels+1); return sum((f((t[i]+t[i+1])/2+(t[i+1]-t[i])/2*gx)*gw).sum()*(t[i+1]-t[i])/2 for i in range(panels))
def cauchy(P,z,tx=None,jx=None,r=None):
    tot=0
    for j,s in enumerate(P.s):
        f=lambda t:1/(z-P.Z(P.v[j]+t*s)[0])
        eps=1e-9
        if j==jx:
            g=lambda t:abs(P.Z(np.array([P.v[j]+t*s]))[0][0]-z)-r
            def root(a,b):
                fa=g(a)
                for _ in range(200):
                    c=(a+b)/2; fc=g(c)
                    if fa*fc<=0: b=c
                    else: a,fa=c,fc
                return (a+b)/2
            tl=root(eps,tx); tr=root(tx,.5)
            # graded panels towards tx
            for lo,hi,near in ((eps,tl,'hi'),(tr,.5,'lo')):
                L=hi-lo; d=abs((tl if near=='hi' else tr)-tx); K=int(np.ceil(np.log2(1+L/d)))+1
                br=[(d*(2.0**k-1)) for k in range(K+1)]; br=[min(x,L) for x in br]; br=sorted(set(br))
                for a,b in zip(br[:-1],br[1:]):
                    tot+=1j/pi*s*(quad(f,hi-b,hi-a,2) if near=='hi' else quad(f,lo+a,lo+b,2))
        else: tot+=1j/pi*s*quad(f,eps,.5,24)
    return tot
if __name__=='__main__':
    ex={'square (side 2.6220575543)':([0,2.622057554292119,2.622057554292119*(1+1j),2.622057554292119j],2.622057554292119*(1+1j)/2),
        'scalene triangle 0, 3, 0.7+1.9i':([0,3,.7+1.9j],1.1+.6j),
        'equilateral triangle, side 1':([0,1,.5+np.sqrt(3)/2*1j],.5+np.sqrt(3)/6*1j),
        'irregular quadrilateral 0, 3, 3.4+1.7i, 0.5+2.2i':([0,3,3.4+1.7j,.5+2.2j],1.6+1j),
        'nonconvex quadrilateral 0, 3, 1+0.8i, 0.4+2.5i':([0,3,1+.8j,.4+2.5j],.7+.6j)}
    for name,(v,w0) in ex.items():
        P=Poly(v,w0); print('==',name)
        zv=[P.Z(np.array([x+1e-7*np.exp(1j*(np.angle(P.s[j])+1e-3))]))[0][0] for j,x in enumerate(P.v)]
        print('  images of the vertices agree up to %.1e;  tips:'%max(abs(np.array(zv)-zv[0])), np.round(P.Z(P.m+1e-9*1j*P.s)[0],5))
        rng=np.random.default_rng(0); wi=[]
        while len(wi)<6:   # random interior points (convex combinations near w0)
            lam=rng.dirichlet(np.ones(3)); k=rng.integers(len(v)); w=lam[0]*P.v[k]+lam[1]*P.v[(k+1)%len(v)]+lam[2]*w0; wi.append(w)
        wi=np.array(wi); z,F=P.Z(wi); 
        print('  F^2 against the rational function 1/(4z prod((E-e_k)z+1)): max rel. error %.1e'%max(abs(F**2/P.F2(z)-1)))
        print('  Cauchy transform of nu at 6 interior points against F = dw/dz: max rel. error %.1e'%max(abs(cauchy(P,z[i])/F[i]-1) for i in range(6)))
        print('  half-turn symmetry Z(m_j+a) = Z(m_j-a): %.1e'%max(abs(P.Z(np.array([P.m[j]+.2*P.s[j]]))[0]-P.Z(np.array([P.m[j]-.2*P.s[j]]))[0])[0] for j in range(len(v))))
        print('  nu(arc_j) = (i/2pi)s_j, sum = %.1e;  total variation = perimeter/(2 pi) = %.5f;  area %.5f'%(abs((1j/2/pi*P.s).sum()),abs(P.s).sum()/2/pi,P.area))
        T=np.linspace(1e-6,.5-1e-6,2001); arcs=[P.Z(P.v[j]+T*P.s[j])[0] for j in range(len(v))]
        for j in range(len(v)):
            out=[]
            for t in (.07,.23,.41):
                x,Fx=[q[0] for q in P.Z(np.array([P.v[j]+t*P.s[j]]))]
                # r below half the distance to the other arcs and to the two ends of the own arc: B(x,r) meets only arc j, in one piece around x
                d0=min([abs(arcs[k]-x).min() for k in range(len(v)) if k!=j]+[abs(arcs[j][0]-x),abs(arcs[j][-1]-x)])
                out.append(' '.join('%.1e'%(abs(cauchy(P,x,t,j,r*d0))/abs(Fx)) for r in (.5,.05,.005,.0005)))
            print('  arc %d: |C_r nu(x)|/|F(x)| for r/d(x) = .5, .05, .005, .0005 at t = .07 | .23 | .41:  '%j,'  |  '.join(out))
