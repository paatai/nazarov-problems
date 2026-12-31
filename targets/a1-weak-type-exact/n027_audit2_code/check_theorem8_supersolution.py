# Curated by Paata Ivanisvili
# Hostile audit 2 of N027 (b), Theorem 8 (upper bound): random test of vhat=min{sigma-k|x|, v} of 8.8 for d=2,3 with parameters chosen by (P1),(8.8)-(8.11):
# concavity on admissible segments, vhat/sigma nondecreasing, vhat(x,0,s)<=0, vhat(x,y,1/Q)>=1_{y>=1}/Q-k|x|, and the jump inequality
#   w*sp*vhat(z+,1)+(1-w)*vhat(z-,s') <= vhat(z,1),  sp=(1-(1-w)s')/w   (all jumps, all scales).  Control: the function for d=2 with jumps of probability 2^-6 must fail.
import random, sys
import gmpy2
from gmpy2 import mpfr, log, exp, sqrt
gmpy2.get_context().precision=700
def run(d,th1,th,n,seed,wj=None):   # wj: jump probability used in the test (default 2^-d)
    random.seed(seed); w=mpfr(1)/2**d; q=1/(1-w); th1=mpfr(th1); th=mpfr(th); om0=mpfr(1)/20; tau=mpfr(1)/50; e1=mpfr(1)/50; Q=mpfr(10)**80; one=mpfr(1)
    G0=lambda s:th1*log(s+tau)-(s+tau); c0=-G0(one*0); G=lambda s:G0(s)+c0; Gs=G(1+om0); mu=th*log(q)-max((1+e1)*i/mpfr(2000)+G(1-i/mpfr(2000))-G(one) for i in range(2001))
    c=e1/8; b=c*w*om0/2; dl=e1/2; M1=(1+e1)/dl; mm=mu if mu>0 else th*log(q)/4
    eta=mpfr(1)/4
    while 2*eta+2*Gs*eta+2*th*eta*log(1/eta)>mm/2 or eta>exp(mpfr(-2)): eta/=2
    r=min(mm/(4*Gs),one/50); x0=min(mm/(8*M1),(th-(1+e1)**2*th1)/(8*M1),one/3)
    G1=max(abs((i/mpfr(500))*(1+om0)*(th1/((i/mpfr(500))*(1+om0)+tau)-1)-G((i/mpfr(500))*(1+om0))) for i in range(501)); k1=max(Gs,G1,(3*(1+1/eta)+Gs*(2+1/eta))/(w*om0))*1.01; C2=max(16*M1,8*M1/b,32/r,8*Gs/r,(8/w)*(4*M1+4*M1/b+3*Gs/r))*1.01
    assert mu<=0 or (1+e1)**2*th1<=(1-r/2)*(th-2*M1*x0); k=th*log(Q)+k1+C2+2/x0
    al=lambda y:(1+e1)*y*y/(2*dl) if abs(y)<=dl else (1+e1)*(abs(y)-dl/2); rho=lambda x:Q*x*x/(2*r) if abs(x)<=r/Q else abs(x)-r/(2*Q)
    def Psi(x):
        x=abs(x)
        if x<=1/Q: return k1*x+C2*Q*x*x/2
        P=lambda x:th*x*log(Q*x)+(C2-th)*x+(th-C2/2)/Q
        if x<=3*x0: return k1*x+P(x)
        return k1*x+P(3*x0)+(x-3*x0)*(th*log(3*Q*x0)+C2)
    def vh(x,y,s): return min(s-k*abs(x), al(y)*(s-(c+b*s*s)/Q)+rho(x)*G(s)-Psi(x))
    def rs(lo,hi): return mpfr(10)**mpfr(random.uniform(lo,hi))
    def rx():
        t=random.random(); s=random.choice([1,-1])
        return s*(rs(-84,1) if t<0.8 else x0*mpfr(random.uniform(0,4)) if t<0.9 else mpfr(random.uniform(0,3))/Q)
    def ry(): t=random.random(); return mpfr(random.uniform(-2,2)) if t<0.4 else random.choice([1,-1])*rs(-84,0.3) if t<0.8 else random.choice([1,-1])*(1-rs(-84,0))
    bad={"conc":0,"mono":0,"zero":0,"obst":0,"jump":0}; tot=dict(bad); eps=mpfr(2)**-560; worst=None
    if wj is not None: w=mpfr(wj)
    for _ in range(n):
        x,y=rx(),ry(); X=rs(-84,1)*random.choice([1,-1]) if random.random()<0.6 else x*mpfr(random.uniform(-3,3)); Y=X*mpfr(random.uniform(-1,1)) if random.random()<0.6 else X*random.choice([1,-1,0])
        s1=mpfr(random.uniform(0,1))*(1+om0) if random.random()<.6 else min(1+om0,rs(-80,0)); s2=mpfr(random.uniform(0,1))*(1+om0); s1=max(s1,1/Q); s2=max(s2,1/Q); la=mpfr(random.uniform(0.01,0.99))
        A=vh(x-la*X,y-la*Y,s1); B=vh(x+(1-la)*X,y+(1-la)*Y,s2); C=vh(x,y,(1-la)*s1+la*s2); tot["conc"]+=1; bad["conc"]+=C-(1-la)*A-la*B<-eps
        lo,hi=min(s1,s2),max(s1,s2); tot["mono"]+=1; bad["mono"]+=vh(x,y,hi)/hi-vh(x,y,lo)/lo<-eps*Q; tot["zero"]+=1; bad["zero"]+=vh(x,one*0,min(s1,one))>eps; tot["obst"]+=1; bad["obst"]+=vh(x,y,1/Q)-((1/Q if y>=1 else 0)-k*abs(x))<-eps
        sp1=mpfr(random.uniform(0,1)) if random.random()<.8 else rs(-80,0); sp1=min(max(sp1,1/Q),one); sp=(1-(1-w)*sp1)/w
        if random.random()<0.5: xp=x*rs(-8,0)*random.choice([1,-1]) if random.random()<.7 else x*0; X=xp-x; Y=X*mpfr(random.uniform(-1,1)) if random.random()<.5 else X*random.choice([1,-1])   # the critical jumps
        zp=(x+X,y+Y); zm=(x-w*X/(1-w),y-w*Y/(1-w)); L=w*sp*vh(zp[0],zp[1],one)+(1-w)*vh(zm[0],zm[1],sp1); R=vh(x,y,one); tot["jump"]+=1
        if R-L<-eps: bad["jump"]+=1; rel=(R-L)/(abs(x)+eps); worst=rel if worst is None or rel<worst else worst
    print("d",d,"theta'",float(th1),"theta",float(th),"mu %.4f"%float(mu),"violations/tests",{a:"%d/%d"%(bad[a],tot[a]) for a in bad},"worst jump defect/|x|",None if worst is None else float(worst))
run(2,1.15,1.3,40000,1); run(3,1.3,1.5,40000,2); run(2,1.08,1.14,20000,3); run(2,1.15,1.3,20000,4,2.0**-6)
