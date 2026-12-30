# Curated by Paata Ivanisvili
"""Own rigorous check of Proposition 6.3 (b), (c) for zone 0 in ball arithmetic, written from the definitions (unscaled variables, a=1, no use of the
programs of the paper): Lemma 6.2 at lambda-value v = 0.1686 T^4 (label 0) and v = 0.1525 T^4 (label 1), T = sqrt3-1.
H_1(M(1,B)) = 1/4+c Phi(B)/2 with lambda-value R(1,B), B in [Bc,BE]; label s: a = X_-(v-P(a,b)), b = X_+(v-R(a,b)) in terms of lambda-values."""
from flint import arb, ctx
ctx.prec=200
S3=arb(3).sqrt(); ONE=arb(1); T=S3-1; c=arb("1.2861124774389389977721573019032103338")+arb(0,"1e-37")
Phi=lambda x:(arb.pi()/2).sqrt()*(x/arb(2).sqrt()).erfc(); H=lambda x,y: arb(x).union(arb(y))
lo=lambda x: arb(x.lower()); up=lambda x: arb(x.upper())
def par(a,b):
    h=(b-a)/2; d=1+h*h; mu=(a+b)/2; return h,d,mu,1+b*h,1-a*h
def R0(a,b): h,d,mu,U,V=par(a,b); return V.log()-3*d.log()/2+(b*b-mu*mu/d)/2
def P0(a,b): h,d,mu,U,V=par(a,b); return U.log()-3*d.log()/2+(a*a-mu*mu/d)/2
def M0(a,b): h,d,mu,U,V=par(a,b); return mu/d.sqrt()
def der(a,b):     # R_a,R_b,P_a,P_b,M_a,M_b on a box, formulas (2.5)
    h,d,mu,U,V=par(a,b); n=mu*(3-mu*mu+3*h*h); N=lambda x,k: x*(3-x*x)-5*(x*x-1)*k-4*x*k*k-(2*x*x-4)*k*k*k-4*x*k*k*k*k; h2=h*h; s=d.sqrt()
    return -h2*n/(2*d*d*V),h2*N(a,h)/(2*d*d*V),h2*N(b,-h)/(2*d*d*U),-h2*n/(2*d*d*U),U/(2*d*s),V/(2*d*s)
def mv(f,i,a,b):
    A=arb(a.mid()); B=arb(b.mid()); D=der(a,b); return f(A,B)+D[i]*(a-A)+D[i+1]*(b-B)
R=lambda a,b: mv(R0,0,a,b); P=lambda a,b: mv(P0,2,a,b); M=lambda a,b: mv(M0,4,a,b)
psi=lambda a,b:(Phi(a)+Phi(b))/2-Phi(M0(a,b))
Bc=1+2*T*arb("1.037"); BE=1+2*T*arb("1.1277")
assert der(ONE,H(lo(Bc),up(BE)))[1]<0 or all(der(ONE,H(Bc+(BE-Bc)*j/50,Bc+(BE-Bc)*(j+1)/50))[1]<0 for j in range(50))   # R(1,.) decreases on [Bc,BE]
def inv(v,side):          # a point B with R(1,B)>v (side -1: lower bound of the solution) or <v (side +1: upper bound)
    x,y=arb(Bc.mid()),arb(BE.mid()); assert R0(ONE,x)>v and R0(ONE,y)<v
    for _ in range(60):
        z=arb(((x+y)/2).mid()); q=R0(ONE,z)
        if q>v: x=z
        elif q<v: y=z
        else: break
    return x if side<0 else y
def Beta(v): return H(inv(up(v),-1),inv(lo(v),1))
def X1(v): return M(ONE,Beta(v))
E1=M0(ONE,BE); XC=M0(ONE,Bc)
# a priori ranges (Lemma 5.2): X_{2^-m} in [XL[m],XU[m]], X_{1-2^-m} in [YL[m],YU[m]]
XL=[XC];XU=[E1];YL=[ONE];YU=[ONE]
for m in range(1,8): XL.append(M0(ONE,XL[-1])); XU.append(M0(ONE,XU[-1])); YL.append(M0(YL[-1],XC)); YU.append(M0(YU[-1],E1))
def sol(n,side,v):
    A=ONE if side==0 or n==1 else H(YL[n-1],YU[n-1]); B=H(XC,E1) if side==1 or n==1 else H(XL[n-1],XU[n-1])
    for _ in range({1:9,2:5}.get(n,4)):
        p=-P(A,B); r=R(A,B); p=H(max(arb(0),lo(p)),max(up(p),arb(0))); r=H(max(arb(0),lo(r)),max(up(r),arb(0)))
        A1=ONE if side==0 or n==1 else X(n-1,1,v+p); B1=X1(v-r) if side==1 or n==1 else X(n-1,0,v-r)
        A2=H(max(lo(A),lo(A1)),min(up(A),up(A1))); B2=H(max(lo(B),lo(B1)),min(up(B),up(B1)))
        done=(A2.rad()>A.rad()*0.98 and B2.rad()>B.rad()*0.98); A,B=A2,B2
        if done: break
    return A,B
memo={}
def X(n,side,v):
    return M(*sol(n,side,v))
def crit(xi,side,nmax=6):
    v=arb(xi)*T**4; el=c*(-v).exp(); A,B=sol(1,side,v); b=inv_b=B
    # h_{1/2}: b = M(1,beta), H_1(b) = 1/4+c Phi(beta)/2; enclosure of beta from lambda_1(b) = v-R(1,b)
    be=Beta(v-R(ONE,B)); h12=(arb("0.5")+arb("0.25")+c*Phi(be)/2)/2-el*Phi(M0(ONE,M0(ONE,be)))
    if side==0: base=arb("0.5")-el*Phi(ONE)
    else: bb=Beta(v); base=arb("0.25")+c*Phi(bb)/2-el*Phi(M0(ONE,bb))
    ser=arb(0); W=[]
    for n in range(2,nmax+1):
        A,B=sol(n,side,v); ser+=2**n*psi(lo(A),up(B)); W.append((A,B)); D=up(B)-lo(A)
    tail=2**nmax*arb("0.0077")*D**4*arb("0.36")        # psi <= 0.0077 (b-a)^4 on [1,sqrt3], widths decrease by 0.6 (Theorem 5.4)
    unit=c*(-arb(3)/2).exp()*T**5; val=(2*(h12-base)+el*(ser+tail))/unit
    print("xi=%s label %d: criterion in [%s, %s]"%(xi,side,val.lower().str(6,radius=False),val.upper().str(6,radius=False)),"NEGATIVE: certified" if val<0 else "undecided"," (D_n: %s)"%" ".join((up(b)-lo(a)).str(3,radius=False) for a,b in W)); return val<0
# psi <= 0.0077 (b-a)^4: density phi(m) mu (3-mu^2+3h^2)/(16 d^{7/2}) (q-p)^2 <= K (q-p)^2, psi <= K (b-a)^4/12
K=max(up((-(m/100)**2/2).exp()*1) for m in [arb(100)])*(arb(2)+3*arb("0.134"))/16; assert K/12<arb("0.0077")
ok1=crit("0.1686",0); ok2=crit("0.1525",1); print("RESULT:",ok1 and ok2)
