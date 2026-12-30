# Curated by Paata Ivanisvili
# Paper audit 2 (centres-two-distances): own numerical checks of Section 1 and 2 (mpmath, 30 digits).
from mpmath import mp, mpf, quad, sin, cos, pi, sqrt, findroot, tan, gamma, linspace
mp.dps=25
def q(m): return 1/quad(lambda t: sin(t)**(m-2),[0,pi/2,pi])
def mu(m,a,b): return q(m)*quad(lambda t: sin(t)**(m-2),[a,(a+b)/2,b]) if b>a else mpf(0)
def E(m,a):
    ab=(pi+a)/2
    return 1+q(m)*quad(lambda t: cos(t)*sin(t)**(m-2),[0,a])+cos(a)*mu(m,a,ab)-mu(m,ab,pi)
def Ep(m,a): return q(m)*quad(lambda t: cos(t)*sin(t)**(m-2),[0,a])+cos(a)*mu(m,a,a+pi/2)
def dE(m,a):
    ab=(pi+a)/2
    return cos(a/2)**m-sin(a)*quad(lambda t: sin(t)**(m-2),[a,ab])
def dEp(m,a): return cos(a)**(m-1)-sin(a)*quad(lambda t: sin(t)**(m-2),[a,a+pi/2])
def bis(f,a,b):
    fa=f(a)
    for _ in range(70):
        c=(a+b)/2
        if f(c)*fa>0: a=c
        else: b=c
    return (a+b)/2
res={}
for m in range(7,14):
    a=bis(lambda x: dE(m,x),mpf('0.01'),pi/2-mpf('0.01')); b=bis(lambda x: dEp(m,x),mpf('0.01'),pi/6)
    res[m]=(E(m,a),Ep(m,b)); print(m,'alpha',mp.nstr(a,6),'< pi/4',a<pi/4,'E',mp.nstr(res[m][0],8),"| alpha'",mp.nstr(b,6),"E'",mp.nstr(res[m][1],8))
print('E_7(pi/4)',mp.nstr(E(7,pi/4),8),'E_9(pi/4)',mp.nstr(E(9,pi/4),8))
J=lambda p: quad(lambda t:(sin(t)/cos(pi/8))**p,[pi/4,pi/2,5*pi/8])
print('J(5),J(6)',mp.nstr(J(5),8),mp.nstr(J(6),8))
def rhoF(m,a):
    ab=(pi+a)/2
    # rho = Phi'(alpha) = int_a^ab cos(t-a) omega
    rho=quad(lambda t: cos(t-a)*cos(t)*sin(t)**(m-2),[a,pi/2,ab])
    return rho, m*q(m)*(quad(lambda t: cos(t)*sin(t)**(m-2),[0,a])+rho)
for d in (8,9,10,11,12,13):
    m=d-1; a=bis(lambda x: dE(m,x),mpf('0.01'),pi/2-mpf('0.01')); r,F=rhoF(m,a)
    g=gamma(mpf(d)/2)/(sqrt(pi)*gamma(mpf(d+1)/2)); S2=4*d if d%2 else mpf(4*(d+1)**2)/(d+2); T2=d+1 if d%2 else d+3
    gd=g*sqrt(S2)/2; A=1-gd*F; Ap=1-gd*res[m][1]
    print(d,'F',mp.nstr(F,6),'bound',mp.nstr(1-mu(m,(pi+a)/2,pi),6),'g',mp.nstr(gd,6),'ineq1',mp.nstr((res[d][0]-res[m][0])*(A*A+T2),6),'<',mp.nstr(2*A*res[m][0],6),'ineq2',mp.nstr((res[d][1]-res[m][1])*(Ap*Ap+T2),6),'<',mp.nstr(2*Ap*res[m][1],6),'diffs',mp.nstr(res[d][0]-res[m][0],5),mp.nstr(mpf('0.6341')*d/(2*(d-1)**2),5),mp.nstr(res[d][1]-res[m][1],5),mp.nstr(mpf(d)/(6*(d-1)**2),5))
# c_n
def c(n):
    f=lambda g: quad(lambda t:(t-g)*t**(n-2)*sqrt(1-t*t),[(n+1)*g/n,1])-((n+1)*g/n)**n/((n-1)*n*(n+1))
    return bis(f,mpf('0.05'),mpf(n)/(n+1)-mpf('1e-9'))
print('c_n',[mp.nstr(c(n),7) for n in range(2,8)])
