# Curated by Paata Ivanisvili
# m = 4, bodies without smoothness (S_3-invariant polygons in the plane of diagonal matrices).
# Taylor coefficients (order 0, 2, 4 in eps) of P_K(u_eps) and A_K(u_eps) from the section formula (1.1), and the relation l_4(P_K-A_K) = 0:
#      w0 - (28/81) w2 + (8/243) w4 = 0 .
# P_K: f_eps(N) = E|<u_eps,gN>| = 90/(ab(a+b))^3 int int W (x+y) Psi, Psi = k/2 + c^2/k - c^4/(6k^3) + O-term (total O(|eps|^5)), k=(x+y)R, c = 2 l u2 + l(x-y).
import sympy as sp, numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.spatial import ConvexHull
x,y,a,b,e=sp.symbols('x y a b e',positive=True); l,R,eta,z=sp.symbols('l R eta z')
W=sp.expand(x*y*(a-x)*(a+y)*(b+x)*(b-y))
def poly_int(f): return sp.integrate(sp.integrate(sp.expand(f),(x,0,a)),(y,0,b))
def rat_int(num):               # int int num/(x+y)^2, num polynomial divisible by xy; logs vanish or are kept
    X=sp.Symbol('X',positive=True); p=sp.Poly(sp.expand(num.subs(x,X-y)),X); pol=0; lg=0
    for (k,),c in p.terms():
        q=k-2
        if q==-1: lg+=c
        else: pol+=c*((a+y)**(q+1)-y**(q+1))/(q+1)
    P=sum(c*y**(k+1)/(k+1) for (k,),c in sp.Poly(sp.expand(lg),y).terms()) if lg!=0 else sp.Integer(0)
    rest=sp.cancel(sp.together(pol-P*(1/(a+y)-1/y)))
    q,r=sp.div(sp.Poly(sp.numer(rest),y),sp.Poly(sp.denom(rest),y)); fr=sp.cancel(r.as_expr()/sp.denom(rest)); cc=sp.simplify(fr*(a+y))
    assert not cc.has(y)
    return sp.integrate(sp.expand(q.as_expr()),(y,0,b))+sp.expand(P.subs(y,b))*sp.log((a+b)/b)+cc*sp.log((a+b)/a)
u2=sp.Symbol('u2'); c=2*l*u2+l*(x-y)
F1=poly_int(W*(x+y)**2)*R/2; F2=poly_int(W*sp.expand(c**2))/R
F3=0
pc=sp.Poly(sp.expand((2*u2+x-y)**4),u2)
for (k,),co in pc.terms(): F3+=u2**k*rat_int(sp.expand(W*co))
f=(F1+F2-l**4*F3/(6*R**3))*90/(a*b*(a+b))**3
sub={a:sp.cos(e)/sp.sqrt(2)-3*sp.sin(e)/sp.sqrt(6),b:sp.cos(e)/sp.sqrt(2)+3*sp.sin(e)/sp.sqrt(6),u2:2*sp.sin(e)/sp.sqrt(6)}
def ser(expr):
    s=sp.series(expr.subs(sub),e,0,5).removeO(); return [sp.nsimplify(sp.simplify(s.coeff(e,k))) for k in range(5)]
# coefficients of R, l^2/R, l^4/R^3
cR=ser((F1/R)*90/(a*b*(a+b))**3); c2=ser((F2*R/l**2).expand()*90/(a*b*(a+b))**3); c4=ser(-F3/6*90/(a*b*(a+b))**3)
print('f_eps = R*[..]+l^2/R*[..]+l^4/R^3*[..]; Taylor coefficients in eps:'); print('  R     :',cR); print('  l^2/R :',c2); print('  l^4/R^3:',c4,flush=True)
cR,c2,c4=[np.array([float(v) for v in q]) for q in (cR,c2,c4)]
# A_K(u_eps): C1 * { cos^-3 int [ z^6/384 (2(a+b)^2+ab)/144 + z^5/160 (l^2 ab/18 - l T (a-b)/18 - T^2/12) ] d eta + 2 eps^4 int (2eta)^4/24 (z/2)^4/4 d eta }, T = 2 eta sin eps
ab=sp.cos(2*e)-sp.Rational(1,2); apb=sp.sqrt(2)*sp.cos(e); amb=-sp.sqrt(6)*sp.sin(e); T=2*sp.sin(e)      # T/eta
g6=ser((2*apb**2+ab)/144/384/sp.cos(e)**3); g5=ser((sp.Rational(3,2)*ab/18-sp.sqrt(sp.Rational(3,2))*T*amb/18-T**2/12)/160/sp.cos(e)**3)
print('A_K: coefficients of int z^6 :',g6,' of int z^5 eta^2:',g5,flush=True)
g6,g5=[np.array([float(v) for v in q]) for q in (g6,g5)]
CW=1.0; U=1.5*CW; C1=960*U
G,wG=leggauss(20); rng=np.random.default_rng(11)
def clip(p0,p1):
    lo,hi=0.0,1.0
    for sg in (1,-1):
        f0=p0[0]-sg*np.sqrt(3)*p0[1]; f1=p1[0]-sg*np.sqrt(3)*p1[1]
        if f0<=1e-13 and f1<=1e-13: return None
        if f0<-1e-13 and f1>0: lo=max(lo,f0/(f0-f1))
        if f1<-1e-13 and f0>0: hi=min(hi,f0/(f0-f1))
    if hi-lo<1e-13: return None
    return p0+(p1-p0)*lo,p0+(p1-p0)*hi
mx=0
for it in range(8):
    k=rng.integers(1,6); ps=np.pi/6*(2*rng.random(k)-1); r=1+[0.1,0.5,0.9][it%3]*(rng.random(k)-0.5); P=[]
    for q,rr in zip(ps,r):
        for j in range(3):
            for ang in (q,np.pi/3-q): P.append((rr*np.cos(ang+2*np.pi*j/3),rr*np.sin(ang+2*np.pi*j/3)))
    P=np.array(P); V=P[ConvexHull(P).vertices]; Pk=np.zeros(5); Ak=np.zeros(5)
    for i in range(len(V)):
        seg=clip(V[i],V[(i+1)%len(V)])
        if seg is None: continue
        A,B=seg
        if A[0]<0 or B[0]<0: continue
        L=np.hypot(*(B-A)); 
        if L<1e-12: continue
        N=np.array([B[1]-A[1],-(B[0]-A[0])])/L        # outer normal for counterclockwise orientation
        X=A[0]+(B[0]-A[0])*(G+1)/2; E=A[1]+(B[1]-A[1])*(G+1)/2; zz=X*X-3*E*E; pi4=(X*zz)**4
        RN=N[0]/np.sqrt(2); lN=np.sqrt(1.5)*N[1]
        Pk+=0.5*CW*(pi4*wG).sum()*L/2*(cR*RN+c2*lN**2/RN+c4*lN**4/RN**3)
        de=(B[1]-A[1])/2*wG; Ak+=C1*(g6*(zz**6*de).sum()+g5*(zz**5*E*E*de).sum()); Ak[4]+=C1*2/24/64*((2*E)**4*zz**4*de).sum()
    w=Pk-Ak; rel=w[0]-28/81*w[2]+8/243*w[4]
    print('polygon',it,'vertices',len(V),'(P-A)(q)=%.6e  w2=%.6e w4=%.6e  odd coefficients %.1e %.1e  relation: %.2e'%(w[0],w[2],w[4],abs(w[1]),abs(w[3]),rel/abs(w[0])),flush=True)
