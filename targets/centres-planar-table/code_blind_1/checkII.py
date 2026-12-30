# Curated by Paata Ivanisvili
# Rigorous ball arithmetic (Arb, python-flint) for the checks N1, N2, N3 of Part II.
# Psi(t)=sup_{0<tau<=1}[-(2La-t)/(2tau)+t tau/2-2atan(tau)+nu tau]; the maximiser is tau^2=x, x=2C/(B+sqrt(B^2-4AC)), A=t+2nu, B=4-2La-2nu, C=2La-t.
# In the variable r=2La-t the function Psi is convex in r, non-decreasing in La and <=0, so for La in [a,b]:
#   B^nu(La)=2pi La+2 int_0^{2La}Psi dr <= 2 pi b + 2*(trapezoidal sum of r->Psi(r;b) on [0,2a]).
import sys
from flint import arb, ctx
ctx.prec=80
pi=arb.pi()
def up(x): return x.upper()
def lo(x): return x.lower()
def Psi_r(r,La,nu):
    A=2*La-r+2*nu; B=4-2*La-2*nu; C=r
    if C==0: return arb(0)
    x=2*C/(B+(B*B-4*A*C).sqrt()); t=x.sqrt()
    return -r/(2*t)+(2*La-r)*t/2-2*t.atan()+nu*t
def Bup(a,b,nu,n):
    S=arb(0)
    if a>0:
        h=2*a/n
        for i in range(n+1):
            v=Psi_r(h*i,b,nu); S+= v/2 if i in (0,n) else v
        S*=h
    return up(2*pi*b+2*S)
def theta(y):
    # solution of (pi/2-th)tan th=y (increasing), enclosed by bisection
    l,u=arb("1e-9"),pi.lower()/2-arb("1e-9")
    for _ in range(60):
        m=((l+u)/2).mid(); f=(pi/2-m)*m.tan()-y
        if f>0: u=m
        elif f<0: l=m
        else: break
    return l,u
def low_data(tha,thb,La1,La2):
    # ball for th_* in [tha,thb], Lp in [La1,La2]
    th=tha.union(thb); Lp=La1.union(La2); s=th.sin(); j=th-Lp*(th/2).tan(); c=th.cos()
    J1=(1-Lp/(1+c))/c; a=j+s*(J1-1+Lp/2)/2
    return s,j,a
def hbar(La,nu):
    # lower bound of (1+h'(0))/2, h'(0)=1/sin(theta)=(1+x)/(2 sqrt x) at t=0; decreasing in La, so evaluated at the right end point of the box
    A=2*nu; B=4-2*La-2*nu; C=2*La; x=2*C/(B+(B*B-4*A*C).sqrt()); return lo((1+(1+x)/(2*x.sqrt()))/2)
def Rup(l1,l2,s,j,a,hl):
    l=l1.union(l2); v1=l*s*(a-l/4); v2=l*s*(j-l*s*hl/4)
    return max(up(v1),up(v2),arb(0),key=lambda z:float(z))
if __name__=="__main__":
    phi=arb("0.9"); # phi_6 by bisection
    G=lambda p:((1+p.sin())/p.cos()).log(); f=lambda p:p+2*p.sin()+p.cos()*G(p)-pi
    l,u=arb("0.9"),arb("0.92"); assert f(l)<0 and f(u)>0
    for _ in range(60):
        m=((l+u)/2).mid(); 
        if f(m)>0: u=m
        elif f(m)<0: l=m
        else: break
    p6=l.union(u); D6=(2-p6.cos())*(pi-p6)-3*p6.sin(); print("phi6",p6,"C6",D6/(4*pi),"a6",2*(pi-p6-p6.sin()),"D6",D6)
    D6=lo(D6)
    # N1
    nu=arb("0.1"); N=350; dl=arb("0.01"); worst=(-9,)
    for i in range(N):
        a=arb(7*i)/(10*N); b=arb(7*(i+1))/(10*N); BU=Bup(lo(a) if i else arb(0),up(b),nu,160)
        t1,_=theta(lo(a+nu)); _,t2=theta(up(b+nu)); s,j,A=low_data(t1,t2,a+nu,b+nu); s0,j0,A0=low_data(t1,t2,a,b)
        La=a.union(b); sp=(1-(1-La)**2).sqrt() if i else arb(0).union(up((1-(1-b)**2).sqrt()))
        lA=max(up(4*A0),up(4*sp*j0/s0),key=lambda z:float(z)); k=0; hl=hbar(up(b),nu)
        while float(k*dl)<=float(lA):
            U=up(BU-2*nu*(pi-(k+1)*dl)+Rup(k*dl,(k+1)*dl,s,j,A,hl)-D6); assert U<0,("N1",i,k,U)
            if float(U)>worst[0]: worst=(float(U),float(a),float(k*dl))
            k+=1
    print("N1 verified: La in (0,0.7], 0<=l<=l_A(La); largest upper bound %.4f at La=%.3f, l=%.2f"%worst)
    nu=arb(0); worst=(-9,); N=100
    for i in range(N):
        a=arb("0.7")+arb(2*i)/(10*N); b=arb("0.7")+arb(2*(i+1))/(10*N); BU=Bup(lo(a),up(b),nu,160)
        t1,_=theta(lo(a)); _,t2=theta(up(b)); s,j,A=low_data(t1,t2,a,b)
        assert 4*A<arb("3.2") and 4*j/s<arb("3.2")   # R(l)=0 for l>=3.2
        for k in range(320):
            U=up(BU+Rup(k*dl,(k+1)*dl,s,j,A,arb(1))-D6); assert U<0,("N2",i,k,U)
            if float(U)>worst[0]: worst=(float(U),float(a),float(k*dl))
    print("N2 verified: La in [0.7,0.9], 0<=l<=3.2; largest upper bound %.4f at La=%.3f, l=%.2f"%worst)
    La=arb("0.9"); BU=Bup(La,La,nu,4000); t1,t2=theta(La); s,j,A=low_data(t1,t2,La,La); worst=(-9,); h0=pi+Psi_r(2*La,La,nu); print("h(0)=",h0)
    assert 4*A<arb("3.2") and 4*j/s<arb("3.2") and 2*h0<arb("3.2")
    for k in range(3200):
        l1,l2=arb(k)/1000,arb(k+1)/1000; e=max(up(2*h0-l1),arb(0),key=lambda z:float(z)); U=up(BU+Rup(l1,l2,s,j,A,arb(1))+e*e/4-D6); assert U<0,("N3",k,U)
        if float(U)>worst[0]: worst=(float(U),float(La),float(l1))
    print("N3 verified: La=0.9, 0<=l<=3.2, g0>=0; largest upper bound %.4f at La=%.3f, l=%.2f"%worst)
