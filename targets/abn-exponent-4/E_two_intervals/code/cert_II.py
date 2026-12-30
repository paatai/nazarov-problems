# Curated by Paata Ivanisvili
# Case II of the Main Theorem (Section 9.9): 0<k<=1/20, k/2<=q<=10^6 k, q<=1/2, one level, condition (alpha) or the second bound in (9.13). tau=q/k.
# IIa: 1/2<=tau<=3, closed form for n, variables (tau,u=sqrt k).   IIb: 3<=tau<=10^6, slit bound for n, variables (log tau, q).
# With n <= nu*sqrt(q) (IIb), H_N >= h*sqrt(q), z=h/nu-1, one of the following is verified:
#   (i) 2 nu M1(z) tau >= sqrt(q),   (ii) .8 min(1,5D)(z-D)^2 nu^2 tau >= 1+k  for D=min(z/3,1/5).
from ivlib import *
from cert_III import closed,hhat
def checka(t1,t2,u1,u2):
    tau=iv(t1,t2); u=iv(u1,u2); sb,nu,T,cb=closed(tau,u)
    if nu is None: return None
    nu=hi(nu); q1=t1*u1*u1*(1-1e-15); q2=t2*u2*u2*(1+1e-15)
    if q2<=.06: h=lo(hhat(tau,u,sb,T,cb))
    elif q1>0: h=HNlow(q1,hi(((arb(q2)+arb(u2)**2)/(1+arb(u2)**2)).sqrt()))*lo(sb)/q2
    else: return None
    r=2*t1*nu*M1(h/nu*(1-1e-15)-1)/hi(sb); return r if r>1+1e-9 else None
YS=[(i/60)**1 for i in range(61)]
def nus(tau,q):   # upper bound of n/sqrt(q): max over y=q*Y of sqrt(Y(B-qY))-sqrt(B-q)*P^+, P=log((1+sqrt(1-s^2))/(w+sqrt(w^2-s^2)))/log((1+sqrt(1-s^2))/s)
    # s=tanh(A), w=tanh(A+b), A=(1/8)log[(1+1/tau)(1+k/(1-q))], b=(1/4)log[(1/Y)(1+q(1-Y)/(B-q))], w-s=sinh(b)/(cosh(A+b)cosh(A))
    k=q/tau; B=1+k; A=((1+1/tau).log()+(1+k/(1-q)).log())/8; s=A.tanh(); c=1+(1-s*s).sqrt(); La=(c/s).log(); um=(B-q).sqrt(); m=0.
    for Y1,Y2 in zip(YS,YS[1:]):
        top=(arb(Y2)*(B-q*arb(Y2))).sqrt()
        if Y1==0: m=max(m,hi(top)); continue
        b=(-arb(Y1).log()+(1+q*(1-arb(Y1))/(B-q)).log())/4; w=(A+b).tanh(); d=(w+s)*b.sinh()/((A+b).cosh()*A.cosh()); P=(c/(w+d.sqrt())).log()/La
        m=max(m,hi(top-um*P) if P>0 else hi(top))
    return m
def hs(q1,q2,ta,tb):      # lower bound of H_N/sqrt(q), q in [q1,q2], tau in [ta,tb]
    kap=lambda q,t: ((1+1/arb(t))/(1+arb(q)/arb(t))).sqrt()     # rho = kap sqrt(q)
    ka=arb(lo(kap(q2,tb))); kb=arb(hi(kap(q1,ta))); y=arb(q1).sqrt()*ka; sq2=arb(q2).sqrt()
    def f(x1,x2):   # lower bound of [(1-cos x)+q cos x]/(2 sqrt(q) om(x)) on [x1,x2]:  (1) om<=1;  (2) [(1-cos x)/(2q)+cos(x)/2] (pi/2)/kap * yy/arctan(yy c(x)), yy=kap sqrt(q) (increasing in yy)
        c=arb(x1).cos(); v=lo((1-c)/(2*sq2))
        if x2<1.5699:
            C=(PI/4+arb(x2)/2).tan(); fac=1/C if q1==0 else y/(y*C).atan(); v=max(v,lo(((1-c)/(2*arb(q2))+c/2)*(PI/2)/kb*fac))
        return v
    N=60; X=[1.5708*(i/N)**2 for i in range(N+1)]; T=min(f(x,x) for x in X)*.995; st=list(zip(X,X[1:]))
    while st:
        x1,x2=st.pop()
        if f(x1,x2)>=T: continue
        assert x2-x1>1e-7,(q1,q2,x1,T); m=(x1+x2)/2; st+=[(x1,m),(m,x2)]
    return T
def checkb(l1,l2,q1,q2):
    ta,tb=math.exp(l1)*(1-1e-14),math.exp(l2)*(1+1e-14)
    if q1>.05*tb: return 9.
    tau=iv(ta,tb); q=iv(q1,q2); nu=nus(tau,q); h=hs(q1,q2,ta,tb); z=h/nu*(1-1e-15)-1
    if z<=0: return None
    r1=2*nu*M1(z)*ta/math.sqrt(q2)*(1-1e-14); D=min(z/3,.2); r2=.8*min(1,5*D)*(z-D)**2*nu*nu*ta/(1+q2/ta)*(1-1e-13); r=max(r1,r2); return r if r>1+1e-9 else None
def run(check,st,name,ra,out):
    n=0; mn=9e9
    while st:
        b=st.pop(); r=check(*b); n+=1
        if r is not None: mn=min(mn,r); continue
        a1,a2,b1,b2=b; assert a2-a1>1e-6 and b2-b1>1e-7,(name,b)
        if (a2-a1)*ra>(b2-b1): m=(a1+a2)/2; st+=[(a1,m,b1,b2),(m,a2,b1,b2)]
        else: m=(b1+b2)/2; st+=[(a1,a2,b1,m),(a1,a2,m,b2)]
    print(name,'verified on',n,'boxes; smallest ratio %.4f'%mn,flush=True)
if __name__=='__main__':
    U=math.sqrt(.05)*(1+1e-12); run(checka,[(.5+2.5*i/40,.5+2.5*(i+1)/40,U*j/20,U*(j+1)/20) for i in range(40) for j in range(20)],'IIa',.1,0)
    A,B=math.log(3)-1e-9,math.log(1e6)+1e-9; N=40; run(checkb,[(A+(B-A)*i/N,A+(B-A)*(i+1)/N,.5*j/25,.5*(j+1)/25) for i in range(N) for j in range(25)],'IIb',.05,0)
