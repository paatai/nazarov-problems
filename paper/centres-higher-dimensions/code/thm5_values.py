# Curated by Paata Ivanisvili
"""Theorem 5(b) (Steiner point and incentre, 3 <= d <= 7), ball arithmetic (python-flint, library Arb).
(1) Enclosures of the maxima E_m of E_m(alpha), 0<=alpha<=pi/2, and E'_m of E'_m(alpha), 0<=alpha<=pi/6, for 2<=m<=8.
    Let F(a) = E_m(a) or E'_m(a). On a cell with midpoint x and length h we use F(a) <= F(x)+|F'(x)|h/2+C h^2/8 with
    C = 15 >= sup|F''|.  Here F''/c_m = -(m/2)cos^{m-1}(a/2)sin(a/2) - cos(a) int_a^{(pi+a)/2} sin^{m-2} + sin^{m-1}(a)
    - (1/2) sin(a) cos^{m-2}(a/2)  for E_m, and -(m-1)cos^{m-2}(a)sin(a) - cos(a) int_a^{a+pi/2} sin^{m-2}
    - sin(a)(cos^{m-2}(a)-sin^{m-2}(a))  for E'_m; the absolute values are at most m/2+pi+2 and m-1+pi+2, and c_m(m-1+pi+2) <= 15.
(2) The condition E_d-E_{d-1} < r_d, and the same for E'."""
from flint import arb, ctx
ctx.prec=100
PI=arb.pi()
def J(k,x):                      # int_0^x sin^k
    if k==0: return x
    if k==1: return 1-x.cos()
    return (-(x.sin()**(k-1))*x.cos()+(k-1)*J(k-2,x))/k
def funcs(m):
    n=m-2; c=1/J(n,PI); assert c*(m-1+PI+2)<=15 and c*(arb(m)/2+PI+2)<=15
    def E(a):  return 1+c*(a.sin()**(m-1)/(m-1)+a.cos()*(J(n,(PI+a)/2)-J(n,a))-(J(n,PI)-J(n,(PI+a)/2)))
    def dE(a): return c*((a/2).cos()**m-a.sin()*(J(n,(PI+a)/2)-J(n,a)))
    def D(a):  return c*(a.sin()**(m-1)/(m-1)+a.cos()*(J(n,a+PI/2)-J(n,a)))
    def dD(a): return c*(a.cos()**(m-1)-a.sin()*(J(n,a+PI/2)-J(n,a)))
    return (E,dE,PI/2),(D,dD,PI/6)
def maximum(F,dF,top,N=6000):
    h=top/N; lo=arb(0); up=arb(0)
    for k in range(N):
        x=(arb(k)+arb(0.5))*h; v=F(x); u=(v+abs(dF(x))*h/2+15*h*h/8).upper()
        if v.lower()>lo: lo=v.lower()
        if u>up: up=u
    for x in (arb(0),top):
        if F(x).lower()>lo: lo=F(x).lower()
    return arb((lo+up)/2,(up-lo)/2)
E={};D={}
for m in range(2,9):
    a,b=funcs(m); E[m]=maximum(*a); D[m]=maximum(*b)
    assert E[m].rad()<arb("5e-6") and D[m].rad()<arb("5e-6")
    print("m=%d   E_m in %s   E'_m in %s"%(m,E[m].str(8),D[m].str(8)),flush=True)
dn=lambda x,k:"%.*f"%(k,int(float(x.lower())*10**k)/10**k); up=lambda x,k:"%.*f"%(k,(int(float(x.upper())*10**k)+1)/10**k)
for d in range(3,9):
    S=2*arb(d).sqrt() if d%2 else 2*arb(d+1)/arb(d+2).sqrt(); th=1-S/(2*PI); k=3*S/4-1; row=[]
    for T in (E,D):
        r=2*th*T[d-1]/(k*k+th*th+th*S); De=T[d]-T[d-1]; ok=bool(th>0 and De<r); row+=[dn(T[d-1],4),up(De,4),dn(r,4),ok,up(De/r,3)]
    print("d=%d  S_d=%s theta_d=%s | E_{d-1}=%s diff<=%s r_d>=%s %s quotient<=%s | E'_{d-1}=%s diff<=%s r'_d>=%s %s quotient<=%s"%(d,dn(S,4),dn(th,4),*row),flush=True)
    assert (row[3] and row[8]) if d<=7 else not (row[3] or row[8])
print("condition verified for 3<=d<=7 and both sizes (and false for d=8)")
