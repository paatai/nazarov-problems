# Curated by Paata Ivanisvili
# Proposition 7.5 in exact arithmetic: (7.8)-(7.10), the numbers t_j and the constants. Evidence only; no proof in the paper uses it.
# exact check of the closed forms used in the spectral inequality (m = 2,4,8) and of the constants
from fractions import Fraction as Fr
from math import factorial, comb
import sympy as sp
def dfact(k):
    r=1
    while k>1: r*=k; k-=2
    return r
def Q(j,m):      # coefficients of Q_j = C_j^{(m/2)}/C_j^{(m/2)}(1), as Fractions
    lam=Fr(m,2); a=[Fr(1)]; b=[Fr(0),2*lam]
    if j==0: c=a
    elif j==1: c=b
    else:
        for n in range(2,j+1):
            c=[Fr(0)]*(n+1)
            for i,v in enumerate(b): c[i+1]+=2*(n+lam-1)*v/n
            for i,v in enumerate(a): c[i]-=(n+2*lam-2)*v/n
            a,b=b,c
    s=sum(c); return [v/s for v in c]
def ellc(m):     # ell_m(s^{2k})
    out=[]
    x=Fr(1)
    for k in range(m//2+1):
        out.append(x); x=x*(Fr(-m,2)+k)/(Fr(1,2)+k)
    return out
def ell(m,w): g=ellc(m); return sum(g[k]*(w[2*k] if 2*k<len(w) else 0) for k in range(m//2+1))
def mul(a,b):
    c=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for k,y in enumerate(b): c[i+k]+=x*y
    return c
def beta(j,m):   # |P_{3j}'(0)| in dimension 3m+2
    n=3*m+1; k=3*j; r=k*(k+n-1); x=Fr(r,n)
    for l in range((k-1)//2): x*=(Fr(1,2)+l)/(Fr(n+2,2)+l)
    return x
# ell via the weight formula
s=sp.symbols('s')
for m in (2,4,8):
    ser=sp.series((1-s**2)**sp.Rational(m-1,2),s,0,m+1).removeO()
    g=[]
    for k in range(m//2+1): g.append(sp.nsimplify(ser.coeff(s,m-2*k)/ser.coeff(s,m)))
    print("m=%d weight formula"%m,g,"Pochhammer",ellc(m))
for m in (2,4,8):
    n=3*m+1; ok1=ok2=ok3=True; tot=Fr(0); L2sum=Fr(0); I=[i for i in range(1,3*m//2) if i%3]
    vals=[]
    for j in range(1,60,2):
        q=Q(j,m); q1=abs(q[1]); L1=-ell(m,mul([Fr(0),Fr(1)],q))/m
        ok1&=(abs(L1)==1/q1)
        pr=Fr(1)
        for i in range(1,m//2): pr*=(j+2*i)
        ok2&=(q1==dfact(m-1)/pr)
        x=Fr(1)
        for i in I: x*=Fr(3+2*i,3*j+2*i)
        ok3&=(beta(j,m)/q1==x*beta(1,m))
        N=Fr((2*j+m)*factorial(j+m-1),factorial(j)*factorial(m)); e=Fr(9*j*(j+m),n)/N
        t=m*beta(j,m)**2*L1**2/e; tot+=t; vals.append((j,t))
        if m==8:
            L2=(q[3] if j>=3 else 0)-Fr(2,7)*(q[5] if j>=5 else 0)
            L2sum+=Fr(64,5)*beta(j,m)**2*L2**2/e
    dec=all(vals[i][1]*vals[i][0]**2>=vals[i+1][1]*vals[i+1][0]**2 for i in range(1,len(vals)-1))
    Et=beta(1,m)**2*Fr(1)*n/(9*(m+1))
    print("m=%d: L1=1/|Q'(0)| %s, Q'(0) formula %s, x_j formula %s, j^2 t_j decreasing from 3: %s"%(m,ok1,ok2,ok3,dec))
    print("   first %.5f (=m(m+2)/((3m+1)(m+1)) %.5f), sum %.5f, E-term %.5f = 1/((3m+1)(m+1)) %.5f, second square %.6f, theta<= %.5f"%(vals[0][1],m*(m+2)/((3*m+1)*(m+1)),tot,Et,1/((3*m+1)*(m+1)),L2sum,float(tot+Et+L2sum)))
    x3=35/((3*m+5)*(3*m+7)); y3=(m+6)*(m+1)**2/(18*(m+3)); print("   x3^2 y3 = %.6f, t_3/t_1 = %.6f; hand bound theta <= %.5f"%(x3*x3*y3,vals[1][1]/vals[0][1], m*(m+2)/((3*m+1)*(m+1))*(1+2.11*x3*x3*y3)+1/((3*m+1)*(m+1))))
# m=8 algebra: -ell(psi^2) <= 8 L1^2 + 64/5 L2^2
p=sp.symbols('p1 p3 p5 p7'); psi=p[0]*s+p[1]*s**3+p[2]*s**5+p[3]*s**7; w=sp.expand(psi**2)
def lsym(m,w): 
    g=ellc(m); return sum(sp.Rational(g[k].numerator,g[k].denominator)*w.coeff(s,2*k) for k in range(m//2+1))
mL=lambda m: sp.expand(-lsym(m,w)); L1=lambda m: sp.expand(-lsym(m,sp.expand(s*psi)))/m
D=sp.expand(8*L1(8)**2+sp.Rational(64,5)*(p[1]-sp.Rational(2,7)*p[2])**2-mL(8)); print("m=8 slack:",sp.factor(D), "|", sp.expand(L1(8)))
print("   as squares:",sp.expand(D-(8*(2*p[1]-sp.Rational(8,5)*p[2]+sp.Rational(16,35)*p[3])**2+sp.Rational(256,245)*p[2]**2)))
D4=sp.expand(4*L1(4)**2-mL(4)); print("m=4 slack:",sp.factor(D4),"|",sp.expand(L1(4)),"| m=2:",sp.expand(2*L1(2)**2-mL(2)))
# m=1
b=lambda k: 2*dfact(k)/dfact(k+1)
print("m=1 trace:",sum(8/9*b(3*j)**2/j for j in range(1,400,2)), "bound", .5+32/27*(3.141592653589793**2/8-1))
