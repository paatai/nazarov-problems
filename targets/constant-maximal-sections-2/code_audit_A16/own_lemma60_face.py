# Curated by Paata Ivanisvili
# Hostile audit of constructor_A16.md: exact test of Lemma 60 for bodies whose boundary consists of faces with SINGULAR normals:
#   L1 = {x in E : x_max - x_min <= 1}   (normal N = q direction, gaps (1,0,1)),   L2 = {x : x_max <= 1} (normal gaps (1,0,0)),
#   L3 = {x : x_1+x_2-x_3-x_4 <= 1} (normal gaps (0,1,0)),   L4 = L1 intersected with {3x_1 <= 2}  (two families of faces).
# In the chamber these are polytopes in the gap coordinates; all integrals are integrals of polynomials over simplices (rational numbers).
import sympy as sp, itertools
a,b,c,t=sp.symbols('a b c tau'); g=(a,b,c)
D=(a+b)*(b+c)*(a+b+c); pi=a*b*c*D
P=(15*a**2+25*a*b+20*a*c+20*b**2+25*b*c+15*c**2)*(a+b)*(b+c)-2*b**4
Pp=lambda x,y,z: P.subs({a:x,b:y,c:z},simultaneous=True); Dp=lambda x,y,z: D.subs({a:x,b:y,c:z},simultaneous=True)
G=sp.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]]); Gi=G.inv()
Lap=lambda h: sp.expand(sum(G[i,j]*sp.diff(h,g[i],g[j]) for i in range(3) for j in range(3)))
Psi1=24*(a/(a+b)-c/(b+c)+(a-c)/(a+b+c)); Phi2=(10*a**2+10*c**2-36*a*c+24*b**2)/D; Psi3=12*(a-c)/D; Psi4=3/D
H=(44+(a+c)/b+(a**3+c**3)/(3*a*b*c))/D
Psi=(24*t*(a-c)*(2*a*b+a*c+2*b**2+2*b*c)+12*t**2*(a**2+c**2+3*a*c+6*b*(a+b+c))+12*t**3*(a-c)+3*t**4)/D
def simplex_int(poly,V):            # integral of a polynomial over the simplex with vertices V in R^3 (dimension 2 or 3), w.r.t. (area/volume normalised to 1)
    k=len(V)-1; la=sp.symbols('l0:%d'%(k+1)); sub={g[i]:sum(la[j]*V[j][i] for j in range(k+1)) for i in range(3)}
    q=sp.Poly(sp.expand(poly.subs(sub,simultaneous=True)),*la); r=0
    for e,co in q.terms():
        num=sp.factorial(k)
        for x in e: num*=sp.factorial(x)
        r+=co*num/sp.factorial(k+sum(e))
    return sp.expand(r)
volpoly=sp.expand(sp.cancel(pi*Lap(sp.expand(sp.cancel(pi*Psi)))))          # pi^2 Lap_E Psi_tau
def surf(N):                                                                  # pi^2 I_tau(x,N) , N given by gaps
    dN=lambda f: sum(sp.diff(f,g[i])*N[i] for i in range(3)); ip=sum(Gi[i,j]*g[i]*N[j] for i in range(3) for j in range(3))
    # F(N): limit for singular N (D(N)=0): F is linear on the chamber? no; use F as continuous function: F(N)=lim
    e=sp.symbols('e',positive=True); FN=sp.limit(sp.cancel((P/D).subs({a:N[0]+e,b:N[1]+e*sp.Rational(1,3),c:N[2]+e*sp.Rational(1,7)},simultaneous=True)),e,0)
    I=sp.Rational(95,16)*(FN-dN(P/D))-dN(t*Psi1+t**2*Phi2+t**3*Psi3+t**4*Psi4)+t**2*H*ip
    A=sp.Rational(95,16)*(FN-dN(P/D))
    return sp.expand(sp.cancel(pi**2*I)),sp.expand(sp.cancel(pi**2*A)),sp.expand(sp.cancel(pi**2*(I-t**2*ip/D)))
def test(name,faces,cells):
    # faces: list of (normal gaps N, normal functional n (coefficients w.r.t. gaps), triangle vertices); cells: simplices filling the region from the origin
    # Divergence theorem in linear coordinates: int_region div X = sum_faces int_face n(X)/|...| ; for a cone over the face with apex 0: vol = h*area/3 .
    lhsA=0; vol=0; srf=0; low=0
    for N,n,V in faces:
        cell=[(0,0,0)]+V; vv=abs(sp.Matrix(V).det())/6                       # coordinate volume of the cone over the face
        # plane n(x)=h ; for the field X the flux through the face (coordinates a,b,c) is int n(X) dA' with  vv = h*A'/3 => A'=3 vv/h, A' = measure such that int_region div X = int_face n(X) dA'
        h=sum(n[i]*V[0][i] for i in range(3)); Ap=3*vv/h
        # n(X)=<X,nu>, X=pi^2 grad phi: n(grad phi)=sum G_ij n_i d_j phi = d_N phi with N = G n  (gaps of the vector dual to n)
        NN=[sum(G[i,j]*n[j] for j in range(3)) for i in range(3)]; assert [sp.Rational(x) for x in NN]==[sp.Rational(x) for x in N],(NN,N)
        I,A,Low=surf(N); srf+=Ap*simplex_int(I,V); lhsA+=Ap*simplex_int(A,V); low+=Ap*simplex_int(Low,V); vol+=vv*simplex_int(volpoly,cell)
    d=sp.expand(lhsA-vol-srf); print(name,": (95/16)A - int Lap Psi = int I_tau exactly:",d==0,"; int I_tau =",[sp.nsimplify(x) for x in sp.Poly(srf,t).all_coeffs()][::-1])
    q=sp.Poly(low,t); rts=[r for r in q.nroots(n=30,maxsteps=200) if abs(sp.im(r))<1e-20 and abs(r)>1e-12]; print("     int(I_tau - tau^2<x,N>/D): real roots tau!=0:",rts,"; value at 0:",sp.N(q.eval(0),8),"; positive at +-1:",q.eval(1)>0,q.eval(-1)>0)
A_,B_,C_=(1,0,0),(0,1,0),(0,0,1)
R=sp.Rational
# x_1-x_4=a+b+c ; x_1=(3a+2b+c)/4 ; x_1+x_2-x_3-x_4=(2a+4b+2c)/2=a+2b+c
test("L1 {x1-x4<=1}",[((1,0,1),(1,1,1),[A_,B_,C_])],None)
test("L2 {x1<=1}",[((1,0,0),(R(3,4),R(2,4),R(1,4)),[(R(4,3),0,0),(0,2,0),(0,0,4)])],None)
test("L3 {x1+x2-x3-x4<=1}",[((0,2,0),(1,2,1),[A_,(0,R(1,2),0),C_])],None)
# L4: a+b+c<=1 and 3a+2b+c<=2 : in the chamber; the faces: polygon pieces triangulated.  edge of intersection: 2a+b=1, a+b+c=1: points (1/2,0,1/2),(0,1,0)
E1=(R(1,2),0,R(1,2))
test("L4 {x1-x4<=1, x1<=1/2}",[((1,0,1),(1,1,1),[E1,B_,C_]),((R(2),0,0),(R(3,2),1,R(1,2)),[(R(2,3),0,0),B_,E1])],None)
