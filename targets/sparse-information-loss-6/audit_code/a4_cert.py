# Curated by Paata Ivanisvili
# Independent verification of Lemma 4 of constructor_A4.md (n = m = 2). The quadratic form is built from the
# coordinate-free formula (3.2) by differentiating Phi, Psi, h as functions of (P, V); nothing of (4.1)-(4.3) is used.
import sympy as sp
P,V1,V2,c,s=sp.symbols('P V1 V2 c s',real=True)
T,d11,d22,d12,p1,p2=sp.symbols('T d11 d22 d12 p1 p2',real=True)
F=sp.sqrt(P**2+V1**2+V2**2); q=sp.Rational(1,2)
x=P/F
phi=lambda y:1000+38*y+340*y**2-164*y**3
psi=lambda y:237+215*y-847*y**2+543*y**3
eta=lambda y:y*(382+269*y-360*y**2)
mu=188-232*c+122*c**2; nu=178-373*c+196*c**2
Phi=F**q*phi(x); Psi=F**(q-2)*psi(x); h=F**(q-1)*eta(x)
V=sp.Matrix([V1,V2])
at=lambda e: sp.simplify(e.subs({P:c,V1:s,V2:0}).subs(s,sp.sqrt(1-c**2)))
# first and second derivatives at |F|=1, V=(s,0)
def D1(f,a): return sp.diff(f,a)
def ev(e):
    e=e.subs({V2:0}); e=e.subs({P:c,V1:s}); e=sp.simplify(e.subs(s**2,1-c**2))
    return e
def clean(e):
    # evaluate at P=c, V=(s,0), c^2+s^2=1; result polynomial in c and s (s^2=1-c^2)
    e=e.subs(V2,0)
    e=sp.together(e)
    R=sp.symbols('R',positive=True)
    e=e.subs(sp.sqrt(P**2+V1**2),R)
    e=e.subs({P:c,V1:s}).subs(sp.sqrt(c**2+s**2),1).subs(R,1)
    e=sp.expand(sp.simplify(e))
    e=sp.simplify(e.subs(c**2+s**2,1)) if e.has(sp.Pow(c**2+s**2,-1)) else e
    return red(e)
def red(e):
    e=sp.expand(e)
    p=sp.Poly(e,s) 
    out=0
    for (k,),co in p.terms():
        out+=co*(1-c**2)**(k//2)*s**(k%2)
    return sp.expand(out)
def val(e):
    # exact evaluation using rational functions: put V=(s,0), |F|=1
    e=e.subs(V2,0)
    e=e.subs(P,c).subs(V1,s)
    e=sp.powsimp(e)
    e=e.replace(lambda t:isinstance(t,sp.Pow) and sp.expand(t.base-(c**2+s**2))==0, lambda t:sp.Integer(1))
    return red(e)
PP=val(sp.diff(Phi,P)); PPP=val(sp.diff(Phi,P,2))
PV=[val(sp.diff(Phi,P,v)) for v in (V1,V2)]
VV=[[val(sp.diff(Phi,a,b)) for b in (V1,V2)] for a in (V1,V2)]
Ps=val(Psi); PsP=val(sp.diff(Psi,P)); PsV=[val(sp.diff(Psi,v)) for v in (V1,V2)]
H=val(h); hP=val(sp.diff(h,P)); hV=[val(sp.diff(h,v)) for v in (V1,V2)]
# data (t=1, P=c, |F|=1): P_t = cT, grad P = c p, D = c d, Q = c kappa, S = c*SS
kap=-T-d11-d22
gP=sp.Matrix([c*p1,c*p2]); D=c*sp.Matrix([[d11,d12],[d12,d22]]); Pt=c*T; Q=c*kap; dV=D.trace()
V0=sp.Matrix([s,0])
SSlow=sp.Rational(1,2)*(p1**2+p2**2)
VVm=sp.Matrix(VV); PVm=sp.Matrix(PV); PsVm=sp.Matrix(PsV)
gradPsi=PsP*gP+D*PsVm
brace=PPP*(gP.dot(gP)-Pt*dV)+sum((VVm[i,j]*(gP[i]*gP[j]-Pt*D[i,j])) for i in range(2) for j in range(2)) \
  +PVm.dot(D*gP-dV*gP)-Ps*(dV**2-sum(D[i,j]**2 for i in range(2) for j in range(2)))-gradPsi.dot(V0*dV-D*V0)
form=PP*Q-H*(Q-c*SSlow)-Q*(hP*Pt+sum(hV[i]*gP[i] for i in range(2)))+brace
form=sp.expand(form)
# subtract the multipliers: mu*kappa*(4+T-kappa), nu*kappa*(2-d11) with weight P=c and c (as P|F|^{-1/2} c)
form2=sp.expand(form-c*(c*mu*kap*(4+T-kap)+c*nu*kap*(2-d11)))
# the part linear in kappa (non-quadratic) and the quadratic part
z=[T,d11,d22,p1,p2,d12]
lin=sum(sp.diff(form2,v).subs({w:0 for w in z})*v for v in z)
quad=sp.expand(form2-lin)
Lc=sp.expand(sp.diff(lin,T)*(-1))      # lin = L*c*kappa -> coefficient of T is -c L
assert sp.expand(lin-Lc*kap)==0
L=sp.cancel(Lc/c)
M=sp.zeros(6,6)
for i in range(6):
    for j in range(6):
        M[i,j]=red(sp.diff(quad,z[i],z[j])/2)
M=M.applyfunc(lambda e: red(sp.cancel(e/c**2)))
print("L =",sp.factor(L))
print("coupling blocks (rows T,d11,d22,p1 with p2,d12) zero:",all(M[i,j]==0 for i in range(4) for j in (4,5)))
def nroots(p):
    p=sp.Poly(sp.expand(p),c); return p.count_roots(0,1), p.eval(sp.Rational(1,2)), p.degree()
names=[("L",L),("eta_1",382+269*c-360*c**2),("mu",mu),("nu",nu),("y-eta",sp.expand(PP-H))]
for n,p in names: print(n,"roots in [0,1]:",nroots(p)[0]," value at 1/2:",sp.N(nroots(p)[1],6))
M1=M[:4,:4]; M2=M[4:,4:]
for name,MM in (("M1",M1),("M2",M2)):
    for k in range(1,MM.shape[0]+1):
        d=red(MM[:k,:k].det(method='berkowitz'))
        assert not d.has(s)
        r,v,deg=nroots(d)
        lo=min(sp.N(sp.Poly(d,c).eval(sp.Rational(i,400)),8) for i in range(401))
        print(name,"minor",k,"deg",deg,"roots in [0,1]:",r," value at 1/2: %.6g"%float(v)," grid min: %.5g"%float(lo))
