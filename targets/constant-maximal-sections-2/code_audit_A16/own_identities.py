# Curated by Paata Ivanisvili
# Hostile audit of constructor_A16.md: OWN exact derivation of all identities (sympy, exact). No line of the constructor's programs is used.
import sympy as sp, itertools
R=sp.Rational
a,b,c,t,k=sp.symbols('a b c tau kappa'); al,be,ga=sp.symbols('alpha beta gamma')
perms=list(itertools.permutations(range(4)))
def sign(p):
    s=1
    for i in range(4):
        for j in range(i+1,4):
            if p[i]>p[j]: s=-s
    return s
def vand(z):
    r=1
    for i in range(4):
        for j in range(i+1,4): r*=(z[i]-z[j])
    return r
# ---------- (i) the functional l(w)=pi(d_u)[pi(u)|u|w(u/|u|)](q), computed in the coordinates u1..u4 --------------------------------
r,s,y,z=sp.symbols('r s y z')
# u = q0*(1+r) + s*(1,-1,-1,1) + y*(0,1,-1,0), q0=(1,0,0,-1)
Br=sp.Matrix([1,0,0,-1]); Bs=sp.Matrix([1,-1,-1,1]); By=sp.Matrix([0,1,-1,0])
M=sp.Matrix.hstack(Br,Bs,By)
def direction(i,j):                    # e_i-e_j in the basis (Br,Bs,By)
    e=sp.zeros(4,1); e[i]=1; e[j]=-1
    sol=(M.T*M).inv()*M.T*e
    assert M*sol==e
    return sol
dirs=[direction(i,j) for i in range(4) for j in range(i+1,4)]
def apply_pi_partial(H):               # H polynomial in r,s,y ; product of the six directional derivatives, at r=s=y=0
    for d in dirs: H=sp.expand(d[0]*sp.diff(H,r)+d[1]*sp.diff(H,s)+d[2]*sp.diff(H,y))
    return H.subs({r:0,s:0,y:0})
def trunc(P,n):                        # keep total degree <= n in r,s,y
    P=sp.Poly(sp.expand(P),r,s,y); return sum(co*r**i*s**j*y**l for (i,j,l),co in P.terms() if i+j+l<=n)
u=[ (1+r)*Br[i]+s*Bs[i]+y*By[i] for i in range(4)]
piu=sp.expand(vand(u)); n2=sp.expand(sum(v*v for v in u))        # |u|^2 = 2(1+X), X=O(1)
X=sp.expand(n2/2-1)
def powser(e):                         # (1+X)^e up to degree 6
    S=0; T=1
    for m in range(0,7):
        S+=sp.binomial(e,m)*T; T=trunc(T*X,6)
    return trunc(S,6)
ell={}
for (i,j) in [(0,0),(2,0),(0,2),(4,0),(2,2),(0,4)]:
    e=R(1-i-j,2)
    H=trunc(piu*trunc(s**i*y**j*powser(e),6),6)
    # |u| S^i Y^j = s^i y^j |u|^{1-i-j} = 2^{(1-i-j)/2} s^i y^j (1+X)^{(1-i-j)/2};  l at q = l at q0 / sqrt2 (homogeneity of degree 1)
    ell[(i,j)]=sp.nsimplify(sp.simplify(apply_pi_partial(H)*sp.sqrt(2)**(1-i-j)/sp.sqrt(2)))
print("(i) l on 1,S^2,Y^2,S^4,S^2Y^2,Y^4 :",[ell[m] for m in [(0,0),(2,0),(0,2),(4,0),(2,2),(0,4)]])
assert [ell[m] for m in [(0,0),(2,0),(0,2),(4,0),(2,2),(0,4)]]==[R(1425,2),-51,-57,3,-3,15]
# ---------- (ii) l(f_0-f_{tau s}) in closed form ----------------------------------------------------------------------------------
# pi(u) f_t^{(u)}(x)=12/(7! pi(x)) sum det(w) sgn<x,wq> (<x,wu>-t)^7 , t=tau*s(u)=tau<sigma,u>, sigma=(1,-1,-1,1)/4; pi(d_u)<z,u>^7=7! pi(z)<z,u>
x=[a+b+c,b+c,c,sp.Integer(0)]          # translation by a multiple of (1,1,1,1) does not matter: only differences and <x,wq>, <sigma,.> occur
sig=[R(1,4),-R(1,4),-R(1,4),R(1,4)]
q0=[1,0,0,-1]
D=(a+b)*(b+c)*(a+b+c); pix=a*b*c*D
def ell_ff():
    tot=0
    for p in perms:                    # z=w^{-1}x : z_i=x_{p(i)}
        zz=[x[p[i]] for i in range(4)]; lin=zz[0]-zz[3]                  # sqrt2 <x,wq>
        eps=1 if p[0]<p[3] else -1
        z2=[zz[i]-t*sig[i] for i in range(4)]
        tot+=sign(p)*eps*lin*(vand(zz)-vand(z2))
    return sp.expand(tot)              # sqrt2 * pi(x)/12 * l(f_0-f_{tau s})
num=ell_ff()
Psi=(24*t*(a-c)*(2*a*b+a*c+2*b**2+2*b*c)+12*t**2*(a**2+c**2+3*a*c+6*b*(a+b+c))+12*t**3*(a-c)+3*t**4)/D
# claim: l = sqrt2 Psi  <=>  12*num/(sqrt2 pi)=sqrt2 Psi  <=> 12 num = 2 pi Psi
print("(ii) l(f_0-f_{tau s}) = sqrt2 Psi_tau identically:",sp.expand(12*num-2*sp.cancel(pix*Psi))==0)
Lk=lambda kk: sum((x[i]-x[j])*sp.prod([(1-kk/(x[i]-x[m]))*(1-kk/(x[j]-x[m])) for m in range(4) if m!=i and m!=j]) for i in range(4) for j in range(i+1,4))
print("     24(L_0-L_{tau/2}) = Psi_tau:",sp.simplify(24*(Lk(0)-Lk(t/2))-Psi)==0)
# ---------- (iii) f and the coefficient of t^2 --------------------------------------------------------------------------------------
# sum_w det(w) sgn (<x,wu>-t)^7/pi(u) for u->q0 along y: both vanish at y=0, so d/dy.  pi(u)=4 y at rho=1,s=0 + O(y^3)
def coeff_t(n):                        # coefficient of t^n of f_t^{(q0)}(x), q0=(1,0,0,-1) (norm sqrt2)
    tot=0; tot0=0
    for p in perms:
        zz=[x[p[i]] for i in range(4)]; eps=1 if p[0]<p[3] else -1
        A=zz[0]-zz[3]; B=zz[1]-zz[2]   # <x,wu>=A+yB
        # coefficient of t^n of (A+yB-t)^7 : C(7,n)(-1)^n (A+yB)^(7-n)
        cc=sp.binomial(7,n)*(-1)**n
        tot0+=sign(p)*eps*cc*A**(7-n); tot+=sign(p)*eps*cc*(7-n)*A**(6-n)*B
    assert sp.expand(tot0)==0
    lead=sp.diff(vand([1,y,-y,-1]),y).subs(y,0)
    return sp.factor(sp.cancel(sp.Integer(12)*sp.expand(tot)/(sp.factorial(7)*pix*lead)))
P=(15*a**2+25*a*b+20*a*c+20*b**2+25*b*c+15*c**2)*(a+b)*(b+c)-2*b**4
F=P/D
m0=2*b**2+3*(a*b+b*c+c*a)
print("(iii) sqrt2 f = P/(60 D):",sp.simplify(coeff_t(0)-P/(60*D))==0,"; coefficient of t^1 =",sp.simplify(coeff_t(1)),"; coefficient of t^2 = m0/(2D) for |u|=sqrt2:",sp.simplify(coeff_t(2)-m0/(2*D))==0)
# normalisation: for q=q0/sqrt2: f_t^{(q)}=(1/sqrt2) f_{sqrt2 t}^{(q0)} -> coefficient of t^2 = (1/sqrt2)*2*m0/(2D)=m0/(sqrt2 D)
# ---------- (iv) Laplacians ----------------------------------------------------------------------------------------------------------
G=sp.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])        # Gram matrix of the gap functionals
g=[a,b,c]; N=[al,be,ga]
Lap=lambda h: sp.expand(sum(G[i,j]*sp.diff(h,g[i],g[j]) for i in range(3) for j in range(3)))
Gi=G.inv(); ip=sp.expand(sum(Gi[i,j]*g[i]*N[j] for i in range(3) for j in range(3)))
print("(iv) 4<x,N> as in the text:",sp.expand(4*ip-(3*a*al+4*b*be+3*c*ga+2*(a*be+b*al)+(a*ga+c*al)+2*(b*ga+c*be)))==0,"; pi harmonic:",Lap(sp.expand(pix))==0)
m2=24*m0+2*(a**2+c**2)
print("     Lap(abc m0)=-24abc:",Lap(a*b*c*m0)==-24*a*b*c,"; Lap(abc m2) as in the text:",sp.expand(Lap(a*b*c*m2)-(-528*a*b*c-12*a*c*(a+c)-4*(a**3+c**3)))==0)
Psi1=24*(a/(a+b)-c/(b+c)+(a-c)/(a+b+c)); Phi2=(10*a**2+10*c**2-36*a*c+24*b**2)/D; Psi3=12*(a-c)/D; Psi4=3/D
print("     Psi_tau = tau Psi1+tau^2(Phi2+m2/D)+tau^3 Psi3+tau^4 Psi4:",sp.simplify(Psi-(t*Psi1+t**2*(Phi2+m2/D)+t**3*Psi3+t**4*Psi4))==0)
for nm,ph in (("Psi1",Psi1),("Phi2",Phi2),("Psi3",Psi3),("Psi4",Psi4)):
    nump=sp.cancel(pix*ph/(a*b*c)); den=sp.denom(sp.together(nump)); print("     pi*%s/(abc) polynomial:"%nm,den.is_number,end=";")
print()
H=(44+(a+c)/b+(a**3+c**3)/(3*a*b*c))/D
print("     H=-Lap_E(m2/D)/12:",sp.simplify(H+Lap(sp.expand(a*b*c*m2))/pix/12)==0)
h=sp.expand(sp.cancel(12*pix**2*H)); Ph=sp.Poly(h,a,b,c); print("     12 pi^2 H homogeneous polynomial of degree",{sum(m) for m in Ph.monoms()})
