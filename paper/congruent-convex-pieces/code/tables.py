# Curated by Paata Ivanisvili
"""Exact check of the two tables in Section 10 of the paper (angles that are multiples of 20 or of 15 degrees).

A quadrilateral with the angles (a_1,...,a_4) has the sides s_1,...,s_4 (s_j joins the corners j and j+1) with the directions
th_1 = 0, th_{j+1} = th_j + 180 - a_{j+1}.  A(s) = (2/sqrt3) sum_{i<j} s_i s_j sin(th_j - th_i).  All arithmetic is exact: polynomials
modulo c^3-3c-1 (c = 2 cos 20), respectively modulo X^2-2, Y^2-3, z^4+1 (X = sqrt2, Y = sqrt3, z = primitive 8th root of unity)."""
from sympy import symbols, Rational as Q, Poly, expand, reduced, resultant, factorint, Matrix
c,X,Y,z,P,R=symbols('c X Y z P R')

# ---------------------------------------------------------------- Table 1: multiples of 20 degrees, field Q(c)
f=c**3-3*c-1
def red(e): return Poly(e,c).rem(Poly(f,c)).as_expr()
def norm(e): return resultant(Poly(f,c),Poly(red(e),c)) if red(e)!=0 else 0
def inv(e):
    a,b,g=symbols('a b g'); from sympy import solve
    s=solve(Poly(red((a+b*c+g*c**2)*e)-1,c).coeffs(),[a,b,g],dict=True)[0]; return (a+b*c+g*c**2).subs(s)
def cs(m):                                              # cos(20m), sin(20m)/sin(60)
    c0,c1=2,c; u0,u1=0,1
    for _ in range(m%18): c0,c1=c1,red(c*c1-c0); u0,u1=u1,red(c*u1-u0)
    return red(c0*Q(1,2)),red(u0*inv(c**2-1))
def directions(al,half):
    th=[0]
    for j in range(1,4): th.append((th[-1]+half-al[j])%(2*half))
    return th
print('Table 1. l(v) = 0, A(v) = -2; v is proportional to the vector of the 3x3 minors of (closing equations, l)')
for al,v in [((1,4,6,7),(1-c,2-c**2,c,1-c**2)),((1,4,7,6),(c-1,c**2-c-3,c,c**2-c-2)),((1,6,4,7),(c**2-c-2,2-c**2,3+c-c**2,1-c**2))]:
    th=directions(al,9); eta=[(-1)**t for t in th]; M=Matrix([[cs(t)[0] for t in th],[cs(t)[1] for t in th],eta])
    assert all(red(sum(M[i,j]*v[j] for j in range(4)))==0 for i in range(3))
    A=red(sum(v[i]*v[j]*(cs(th[j]-th[i])[1] if th[j]>=th[i] else -cs(th[i]-th[j])[1]) for i in range(4) for j in range(i+1,4)))
    minors=[red((-1)**j*M[:,[i for i in range(4) if i!=j]].det()) for j in range(4)]
    j0=next(j for j in range(4) if red(v[j])!=0); fac=red(minors[j0]*inv(v[j0])); assert all(red(minors[j]-fac*v[j])==0 for j in range(4))
    n1=norm(fac); assert set(factorint(abs(n1.p)))|set(factorint(n1.q))<={2,3}
    assert A==-2 and any(abs(norm(x))==1 for x in v)
    print('  angles',tuple(20*a for a in al),' signs of the sides',eta,' v =',v,' A(v) =',A,' norm of the factor of the minors',n1)

# ---------------------------------------------------------------- Table 2: multiples of 15 degrees, ring Q(sqrt2,sqrt3) (x) Q(zeta_8)
rel=[X**2-2,Y**2-3,z**4+1]
def rd(e): return expand(reduced(expand(e),rel,X,Y,z,P,R,order='grevlex')[1])
C15,S15=(X*Y+X)/4,(X*Y-X)/4
def cs15(m):
    a,b=1,0
    for _ in range(m%24): a,b=rd(a*C15-b*S15),rd(a*S15+b*C15)
    return a,b
def comp(e):                                            # components with respect to 1, sqrt2, sqrt3, sqrt6 of the field
    p=Poly(rd(e),X,Y); return [expand(p.coeff_monomial(m)) for m in (1,X,Y,X*Y)]
sq2=z-z**3; i=z**2
print('Table 2. G(P,R) = G1 + sqrt2 G2 + sqrt3 G3 + sqrt6 G6')
expected={(1,6,8,9):(1,'G1',-(Q(3,2)+i)*P**2+P*R-(Q(3,2)-i)*R**2),(1,6,9,8):(1,'G3',-Q(1,2)*(P+R)**2),
          (1,8,6,9):(Q(4,3),'G1',(2-Q(4,3)*i)*P**2+Q(4,3)*P*R+(2+Q(4,3)*i)*R**2),
          (2,3,8,11):(1,'G3',-Q(1,2)*(1-i)*P**2-Q(1,2)*(1+i)*R**2),(2,3,11,8):(1,'G3',i*(P**2-R**2)),
          (2,8,3,11):(Q(2,3),'G3',-Q(2,3)*(1-i)*P**2-Q(2,3)*(1+i)*R**2)}
for al,(k0,name,form) in expected.items():
    th=directions(al,12); eta=[z**(t%8) for t in th]; etab=[z**((-t)%8) for t in th]
    s2=cs15(th[1])[1]; s2inv={1:1,Y/2:2*Y/3,X/2:X}[s2]; assert rd(s2*s2inv)==1            # sin of the direction of side 2: a unit at every p >= 5
    q=[]
    for free in (2,3):
        v=[0]*4; v[free]=1; v[1]=rd(-cs15(th[free])[1]*s2inv); v[0]=rd(-(v[1]*cs15(th[1])[0]+cs15(th[free])[0])); q.append(v)
    w=lambda d: rd(cs15(d)[1]*2*Y/3)                                                          # (2/sqrt3) sin
    M=[sum(q[a][j]*(P*eta[j]+R*etab[j]) for j in range(4)) for a in (0,1)]
    vec=[rd(M[1]*q[0][j]-M[0]*q[1][j]) for j in range(4)]
    G=comp(sum(rd(vec[a]*vec[b])*w(th[b]-th[a]) for a in range(4) for b in range(a+1,4)))
    d26=rd(G[1]-G[3]-k0*sq2*(P**2+R**2)); g=G[0] if name=='G1' else G[2]; assert d26==0 and rd(g-form)==0
    assert all(set(factorint(t.q))<={2,3} for e in G for t in Poly(e,z,P,R).coeffs())
    print('  angles',tuple(15*a for a in al),': G2 - G6 =',k0,'* sqrt2 (P^2+R^2),',name,'=',expand(form),'(i = z^2)')
print('all checks passed')
