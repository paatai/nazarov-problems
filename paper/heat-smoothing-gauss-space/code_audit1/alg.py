# Curated by Paata Ivanisvili
# identities of Sections 2, 3 (cases G and T), n = 1 and n = 2, exact
from sympy import *
tau=symbols('tau',positive=True)
E=exp(2*tau)
def check(case,n):
    y=symbols('y1:%d'%(n+1),real=True); e=symbols('e1:%d'%(n+1),real=True)
    if case=='G':
        A=(E+1)/2; B=(E-1)/2; iA=1/A; L=A+B; om=1
        phi=sum(a*a for a in y)*iA/2+sum(b*b for b in e)/(2*B)+Rational(n,2)*log(A*B)+n*log(2*pi)
    else:
        B=tau; iA=Integer(0); L=Integer(1); om=0; A=None
        phi=sum(b*b for b in e)/(2*B)+Rational(n,2)*log(2*pi*B)
    d=lambda j,F:(diff(F,y[j])-I*diff(F,e[j]))/2
    db=lambda j,F:(diff(F,y[j])+I*diff(F,e[j]))/2
    w=exp(-phi)
    # heat equation (2.1)
    r1=simplify((diff(w,tau)-2*L*sum(d(j,db(j,w)) for j in range(n)))/w)
    c=(iA+1/B)/4; kap=L/8*(iA**2-1/B**2)
    v=[db(j,-diff(phi,tau)/2) for j in range(n)]
    r2=[simplify(v[j]-L/4*(y[j]*iA**2+I*e[j]/B**2)) for j in range(n)]
    r3=[[simplify(db(k,v[j])-(kap if j==k else 0)) for k in range(n)] for j in range(n)]
    r4=[[simplify(d(j,db(k,phi))-(c if j==k else 0)) for k in range(n)] for j in range(n)]
    abs2=lambda z: expand(re(z)**2+im(z)**2)
    vv=sum((L/4)**2*(y[j]**2*iA**4+e[j]**2/B**4) for j in range(n))
    r5=simplify(vv/c-n*kap**2/(2*c**2)-diff(phi,tau,2)/4)
    print(case,n,r1,r2,r3,r4,r5)
for case in 'GT':
    for n in (1,2):
        check(case,n)
# sign and coefficient in Lemma 3.3
p,L,a=symbols('p L a',positive=True)
r=p/(p-1)
co=(1-p/2)*L*r/2+p/2*(1-r/2)
print('coef |K|^2:',simplify(co+(p-r)/4*(L-1)))
coa=(1-a)*L*r/2+a*(1-r/2)
print('general a at L=1:',factor(simplify(coa.subs(L,1))))
