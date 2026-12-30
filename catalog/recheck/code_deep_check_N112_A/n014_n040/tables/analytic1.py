# Curated by Paata Ivanisvili
"""Checks of scalar claims and identities, main.tex l. 2012-2345 (sympy / ball arithmetic).  usage: python3 analytic1.py"""
import sympy as sp
from flint import arb, arb_poly, ctx, fmpq
ctx.prec=200
A=arb
print('--- (snbox) S_n, l. 2014-2025')
def S(n): return ((A(n)/2*(A.pi()*(n+2)).log()-(A(n)/2+1).lgamma()-A(fmpq(12296,10000))*n)/(n-1)).exp()
print('S_26',S(26).str(8),S(26)<A(fmpq(1159,1000)),' S_27',S(27).str(8),S(27)<A(fmpq(116,100)))
print('1/S_n>.84 for 26..37:',all(1/S(n)>A(fmpq(84,100)) for n in range(26,38)),' 1/S_37',(1/S(37)).str(6),' 1/S_38',(1/S(38)).str(6))
print('S_n for 39,42,43,60,79,89:',[S(n).str(6) for n in (39,42,43,60,79,89)])
def positive_on(p,a,b,depth=14):
    a,b=A(a),A(b); q=p(arb_poly([a,b-a])); c=q.coeffs(); s=arb_poly(c[::-1])(arb_poly([1,1])).coeffs()
    if len(s)==len(c) and all(t>0 for t in s): return True
    if depth==0: return False
    m=A(float(((a+b)/2).mid())); return positive_on(p,a,m,depth-1) and positive_on(p,m,b,depth-1)
def positive_ray(p,a):   # p>0 on [a,oo): translate, all coefficients >0
    c=p(arb_poly([A(a),1])).coeffs(); return all(t>0 for t in c)
def div2(coefs):   # exact division by (y-1)^2 with sympy rationals
    y=sp.symbols('y'); P=sp.Poly(coefs[::-1],y); q,r=sp.div(P,sp.Poly((y-1)**2,y)); assert r.is_zero; return arb_poly([A(fmpq(int(t.p),int(t.q))) for t in q.all_coeffs()[::-1]])
print('--- l. 2191-2195: f{y^5-1-b(y^3-1)+a(y-1)}+(5-3b+a)(1-f)/m >= 0 ; own pairs (a,b) at m=38')
R=sp.Rational
def tracepoly(a,b,m):  # times y^m/f ... divide by f: y^5-1-b(y^3-1)+a(y-1)+(5-3b+a)(y^-m-1)/m , multiply by y^m
    c=[0]*(m+6); c[m+5]+=1;c[m]+=-1+b-a-(5-3*b+a)/R(m);c[m+3]+=-b;c[m+1]+=a;c[0]+=(5-3*b+a)/R(m); return c
import itertools
def A0val(n,s,a,b,lam):
    D=(n+8)*lam/R(n+2); den=a-b*s**2+D*s**4; return (1-b+a)/den
good=[]
for b in [R(k,20) for k in range(0,81,4)]:
    # smallest a (grid .05) that works
    lo=None
    for k in range(0,400):
        a=R(k,20)
        if 5-3*b+a<=0: continue
        q=div2(tracepoly(a,b,38))
        if positive_on(q,A(1)/1000,3) and positive_ray(q,3):
            lo=a;break
    if lo is not None: good.append((lo,b))
print('pairs (a,b) verified:',[(str(a),str(b)) for a,b in good])
for n in (39,60,89):
    lam=min(R(n+4,n+2),R(n+1,n+3)); out=[]
    for s in (R(105,100),R(11,10),R(115,100),R(118,100)):
        best=max((A0val(n,s,a,b,lam),a,b) for a,b in good if a-b*s**2+(n+8)*lam/R(n+2)*s**4>0); out.append((float(s),round(float(best[0]),4),str(best[1]),str(best[2])))
    print('  n',n,'A0(s):',out)
print('--- l. 2203-2204: (K0,b)=(8,2),(9,2.2),(10,2.4), m=37')
for K0,b in ((8,R(2)),(9,R(11,5)),(10,R(12,5))):
    m=37;c=[0]*(m+4);c[m]+=1-K0-R(K0-3,m);c[m+1]+=K0;c[m+3]-=1;c[0]+=R(K0-3,m)
    q=div2(c);print('  ',K0,b,positive_on(q,A(1)/1000,A(fmpq(int(b.p),int(b.q)))),' fails slightly beyond b?',not positive_on(q,A(1)/1000,A(fmpq(int(b.p),int(b.q)))*A(fmpq(11,10)),6))
print('--- l. 2240: y^-5(1-y^3)^2 <= .476(y^3-y+2(y^-m-1)/m), n=27')
m=26;c=[0]*(m+10)
# multiply by y^(m): .476(y^(m+3)-y^(m+1)+2/m-2/m y^m) - y^(m-5)(1-2y^3+y^6)
k=R(476,1000);c[m+3]+=k;c[m+1]-=k;c[0]+=2*k/m;c[m]-=2*k/m;c[m-5]-=1;c[m-2]+=2;c[m+1]-=1
q=div2(c);print('  ',positive_on(q,A(1)/1000,3),positive_ray(q,3))
print('--- l. 2268: identity y[1-k(y-1)+l0(y^3-1)]-1 = l0(y-1)(y-xi)^2(y+1+2xi)')
y,xi=sp.symbols('y xi');l0=1/(xi**2*(1+2*xi));kk=(1+2*xi+3*xi**2)*l0
print('  ',sp.simplify(y*(1-kk*(y-1)+l0*(y**3-1))-1-l0*(y-1)*(y-xi)**2*(y+1+2*xi))==0)
print('--- l. 2241-2243: majorant y^-5(1-xi y^3)^2 <= lam(y-1)+(1-xi)^2+{lam+5(1-xi)^2+6xi(1-xi)}(y^-m-1)/m ; value+slope at 1')
lam,mm=sp.symbols('lam m');g=lam*(y-1)+(1-xi)**2+(lam+5*(1-xi)**2+6*xi*(1-xi))*(y**-mm-1)/mm-y**-5*(1-xi*y**3)**2
print('  ',sp.simplify(g.subs(y,1)),sp.simplify(sp.diff(g,y).subs(y,1)))
print('--- L(q): t^4 q^-3 L(q) = K/gamma+1-(n-4.5)t^2')
q_,N=sp.symbols('q n');t2=1-q_**2;L=((N-R(9,2))*(q_**3+2*q_**2)+(N-4)*(2*q_+1))/(1+q_)**2
print('  ',sp.simplify(((N-3)*t2-1)/q_**3+1-(N-R(9,2))*t2-t2**2/q_**3*L)==0,' L(1)-(1.5n-51/8)=',sp.simplify(L.subs(q_,1)-(R(3,2)*N-R(51,8))))
dL=sp.factor(sp.together(sp.diff(L,q_)));num=sp.Poly(sp.expand(sp.numer(dL).subs(N,sp.Symbol('k')+9)),q_,sp.Symbol('k'));print('   dL/dq numerator coefficients (n=k+9) all >=0:',all(cf>=0 for cf in num.coeffs()),' denominator',sp.denom(dL))
print('--- (cleared) l. 2116: Schur complement identity')
P,l1,l2,l3,A0,B1,C0,E=sp.symbols('P l1 l2 l3 A0 B1 C0 E');M=sp.Matrix([[A0,B1,0],[B1,C0,0],[0,0,E]]);l=sp.Matrix([l1,l2,l3]);De=A0*C0-B1**2
print('  ',sp.simplify(-4*De*E*(P+(l.T*M.inv()*l)[0]/4)-(E*(-4*De*P-C0*l1**2+2*B1*l1*l2-A0*l2**2)-De*l3**2))==0)
j_=sp.symbols('DT',positive=True);yy=sp.symbols('y',positive=True)
# stored: P*DT y^3, l1*DT y^4, l2*DT y^3, l3*DT y^3, A0*DT y^2, B1*y, C0, E
Ps,l1s,l2s,l3s,As,Bs,Cs,Es=P*j_*yy**3,l1*j_*yy**4,l2*j_*yy**3,l3*j_*yy**3,A0*j_*yy**2,B1*yy,C0,E
Dlit=As*Cs-Bs**2;Dtrue=As*Cs-j_*Bs**2
print('   stored determinant A0 C0-B1^2 (literal) equals DT y^2 Delta:',sp.simplify(Dlit-j_*yy**2*De)==0,'; with factor DT on B1^2:',sp.simplify(Dtrue-j_*yy**2*De)==0)
fin=Es*(-4*Dtrue*Ps*j_*yy**3-j_*Cs*l1s**2+2*j_*Bs*l1s*l2s-As*l2s**2)-Dtrue*l3s**2
print('   final polynomial = DT^3 y^8 * (cleared):',sp.simplify(fin-j_**3*yy**8*(E*(-4*De*P-C0*l1**2+2*B1*l1*l2-A0*l2**2)-De*l3**2))==0)
print('--- l. 2199: 1/p-1+(p^2-1)/2 identity');p=sp.symbols('p',positive=True)
print('  ',sp.simplify(1/p-1+(p**2-1)/2-(p**2-1)**2*(p+2)/(2*p*(1+p)**2))==0)
print('--- l. 2118-2127 (dimension 26 comparison): sum formula and B>3');t=sp.symbols('t',positive=True)
for m in (5,25): print('  ',sp.simplify(t**-m-1+m*(t-1)-(t-1)**2*sum((m+1-j)*t**-j for j in range(1,m+1)))==0)
