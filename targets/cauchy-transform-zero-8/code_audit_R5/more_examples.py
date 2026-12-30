# Curated by Paata Ivanisvili
# (1) two DIFFERENT sides glued by a half-turn: the quadrilateral cut along a diagonal, the sheet of one triangle exchanged (claim: nu(diagonal arc) = +-(1/2 pi i)(sum of the two side vectors))
# (2) regular pentagon and heptagon: nu on m segments against F = (z^{m-4}/(z^m-1))^{1/2}, principal values
# (3) three arcs: the star of a triangle (4 odd points, genus 1) against three disjoint arcs (6 odd points, genus 2)
import numpy as np
from folded_polygons import Poly,quad,gx,gw
pi=np.pi
def pieces(P):   # (start, vector, tmax, sign): nu' = sum sign*(i/pi)*vector dt on [0,tmax]
    v=P.v; s=P.s
    return [(v[0],s[0],.5,1),(v[1],s[1],.5,1),(v[2],s[2],.5,-1),(v[3],s[3],.5,-1),(v[2],v[0]-v[2],1.,1)]
def C(P,L,z,jx=None,tx=None,r=None):
    tot=0
    for j,(a,s,tm,c) in enumerate(L):
        f=lambda t:1/(z-P.Z(a+t*s)[0]); e=1e-9
        if j!=jx: tot+=c*1j/pi*s*quad(f,e,tm-e,40); continue
        g=lambda t:abs(P.Z(np.array([a+t*s]))[0][0]-z)-r
        def root(lo,hi):
            fl=g(lo)
            for _ in range(100):
                m=(lo+hi)/2; fm=g(m)
                if fl*fm<=0: hi=m
                else: lo,fl=m,fm
            return (lo+hi)/2
        tl,tr=root(e,tx),root(tx,tm-e)
        for side in (0,1):
            d=(tx-tl) if side==0 else (tr-tx); Lg=(tl-e) if side==0 else (tm-e-tr); k=0; x0=0
            while x0<Lg-1e-15:
                x1=min(Lg,d*(2.0**(k+1)-1)); k+=1
                tot+=c*1j/pi*s*(quad(f,tl-x1,tl-x0,2) if side==0 else quad(f,tr+x0,tr+x1,2)); x0=x1
    return tot
for name,v,w0 in (('square',[0,2,2+2j,2j],1.45+.6j),('irregular quadrilateral',[0,3,3.4+1.7j,.5+2.2j],1.9+.5j)):
    P=Poly(v,w0); L=pieces(P); print('== (1)',name,'cut along v2v0; total mass %.1e; nu(diagonal) = (i/pi)(v0-v2) = (i/2pi)*2d'%abs(sum(c*1j/pi*s*tm for a,s,tm,c in L)))
    for tri,sg in (((0,1,2),1),((0,2,3),-1)):
        w=np.array([(.5*P.v[tri[0]]+.2*P.v[tri[1]]+.3*P.v[tri[2]]),(.2*P.v[tri[0]]+.3*P.v[tri[1]]+.5*P.v[tri[2]])]); z,F=P.Z(w)
        print('   triangle',tri,': |C nu\' - (%+d)F|/|F| ='%sg,['%.1e'%(abs(C(P,L,z[i])-sg*F[i])/abs(F[i])) for i in range(2)])
    T=np.linspace(1e-6,1-1e-6,1501); arcs=[P.Z(a+T*tm*s)[0] for a,s,tm,c in L]
    for j in (0,2,4):
        a,s,tm,c=L[j]; x,F=[q[0] for q in P.Z(np.array([a+.37*tm*s]))]; d0=min([abs(arcs[k]-x).min() for k in range(5) if k!=j]+[abs(arcs[j][0]-x),abs(arcs[j][-1]-x)])
        print('   piece',j,'(diagonal)' if j==4 else '','|C_r nu\'(x)|/|F(x)|, r/d = .5,.05,.005,.0005:',['%.1e'%(abs(C(P,L,x,j,.37*tm,r*d0))/abs(F)) for r in (.5,.05,.005,.0005)])
print('== (2) regular m-gons: nu = om^{-k}(1/pi)(t^{m-4}/(1-t^m))^{1/2}dt on [0,om^k]')
for m in (3,4,5,7):
    om=np.exp(2j*pi/m); K=np.arange(m)
    # t = (sin^2 th)^{1/m}: (t^{m-4}/(1-t^m))^{1/2} dt = (2/m) t^{-1} ... ds with s = t^m
    N=20000; th=(np.arange(N)+.5)*pi/2/N; t=np.sin(th)**(2/m); wt=(2/m)*np.sin(th)**(2/m*(m-4)/2+2/m-1)*np.ones(N)*(pi/2/N)
    if m==3: pass
    F=lambda z:sum(om**(-k)*(wt/(z-om**k*t)).sum() for k in K)/pi
    for z in (.5*np.exp(.9j/m*2),1.7*np.exp(2.3j),.8*np.exp(1j*pi/m)):
        q=z**(m-4)/(z**m-1); print('   m=%d z=%.3f%+.3fi: |(C nu)^2/F^2-1| = %.1e'%(m,z.real,z.imag,abs(F(z)**2/q-1)),end='')
    print()
print('== (3) genus of the double cover of the sphere branched at the odd points of F^2: (number of odd points)/2 - 1')
print('   triangle star, F^2 = 1/(z^4-z): odd points 0, 1, om, om^2 -> genus',4//2-1,'; three disjoint arcs, F^2 = P^2/prod_6, deg P <= 1: 6 odd points -> genus',6//2-1,'; pentagon star, z/(z^5-1): 6 odd points -> genus',6//2-1)
