# Curated by Paata Ivanisvili
"""Containment test of scaled.py (class Scale): true values computed from the definitions with mpmath (170 digits) must lie in the balls,
for random T (number with radius, and T random in [0,t0] for limit=True), random boxes of Y1,Y2 and random points of the boxes."""
import sys, random; sys.path.insert(0,'/tmp/cww/code')
from mpmath import mp, mpf, sqrt, log, exp, erfc, pi, diff
mp.dps=170
from scaled import *
import scaled; scaled.ctx.prec=560
s3=sqrt(mpf(3)); Ph=lambda x: sqrt(pi/2)*erfc(x/sqrt(2)); phi=lambda x: exp(-x*x/2)
def M(a,b): return (a+b)/sqrt(4+(b-a)**2)
def R(a,b):
    h=(b-a)/2; d=1+h*h; m2=((a+b)/2)**2/d; return log(1-a*h)-mpf(3)/2*log(d)+(b*b-m2)/2
def P(a,b): return R(b,a) if False else (log(1+b*(b-a)/2)-mpf(3)/2*log(1+((b-a)/2)**2)+(a*a-((a+b)/2)**2/(1+((b-a)/2)**2))/2)
A_=lambda x: arb(mp.nstr(x,160))
def inside(ball,v,name,info):
    lo_=mpf(ball.lower().str(130,radius=False)); hi_=mpf(ball.upper().str(130,radius=False)); e=mpf(10)**-95*(1+abs(v))
    if not (lo_-e<=v<=hi_+e): print("NOT CONTAINED",name,info,mp.nstr(v,15),ball); return 0
    return 1
random.seed(4); tot=bad=0
def test(S,Tlo,Thi,n,wmax):
    global tot,bad
    for _ in range(n):
        y2=random.uniform(-1.6,0.95); y1=random.uniform(max(y2,0.19),1.001) if random.random()<.9 else random.uniform(0.19,1.001)
        w1=random.choice([0,10**random.uniform(-6,0)*wmax]); w2=random.choice([0,10**random.uniform(-6,0)*wmax])
        Y1=hull(arb(y1),arb(y1+w1)); Y2=hull(arb(y2),arb(y2+w2)); T=mpf(random.uniform(0,1))*(Thi-Tlo)+Tlo
        p1=mpf(y1)+mpf(random.uniform(0,1))*mpf(w1); p2=mpf(y2)+mpf(random.uniform(0,1))*mpf(w2); a=s3-T*p1; b=s3-T*p2
        if 1-a*(b-a)/2<=0.02: continue
        try: r,p,g=S.RPg(Y1,Y2); q=S.slopes(Y1,Y2); ym=S.yM(Y1,Y2); 
        except ArithmeticError: continue
        if not (r.is_finite() and p.is_finite()): continue
        T4=T**4; info=(float(T),y1,w1,y2,w2); vals=[(r,R(a,b)/T4,'Rh'),(p,P(a,b)/T4,'Ph'),(g,(R(a,b)-P(a,b))/T4,'gh'),(ym,(s3-M(a,b))/T,'yM')]
        k=(p1-p2)/2
        h=(b-a)/2; d=1+h*h; mu=(a+b)/2; U=1+b*h; V=1-a*h; N=lambda x,k_: x*(3-x*x)-5*(x*x-1)*k_-4*x*k_*k_-(2*x*x-4)*k_**3-4*x*k_**4; nn=mu*(3-mu*mu+3*h*h)
        vals+=[(q[0],-h*h*nn/(2*d*d*V)/T**3,'Ra'),(q[1],h*h*N(a,h)/(2*d*d*V)/T**3,'Rb'),(q[2],h*h*N(b,-h)/(2*d*d*U)/T**3,'Pa'),(q[3],-h*h*nn/(2*d*d*U)/T**3,'Pb'),(q[4],U/(2*d**mpf(1.5)),'Ma'),(q[5],V/(2*d**mpf(1.5)),'Mb')]
        try: ps=S.psih(Y1,Y2); vals.append((ps,((Ph(a)+Ph(b))/2-Ph(M(a,b)))/(phi(s3)*T**5),'psih'))
        except (AssertionError,ArithmeticError): pass
        dp=S.dPhi(Y1,Y2); vals.append((dp,(Ph(a)-Ph(b))/(phi(s3)*T),'dPhi'))
        l=mpf(random.uniform(0.01,.5)); vals.append((S.lch(A_(l)),(1-exp(-l*T4))/T4,'lch'))
        for ball,v,name in vals: tot+=1; bad+=1-inside(ball,v,name,info)
for t in ("0.7320508","0.3245","0.09866","0.0225","0.00467","0.000942","0.0000379"):
    for rel in (0,1e-30,1e-8,5e-4):
        T=mpf(t); S=Scale(hull(A_(T*(1-mpf(rel))),A_(T*(1+mpf(rel)))) if rel else A_(T)); test(S,T*(1-mpf(rel)),T*(1+mpf(rel)),120,.05)
S=Scale(arb("3.0594226256367e-7"),True); test(S,mpf(10)**-12,mpf("3.0594226256366e-7"),1500,.05)
S=Scale(arb("0.01"),True); test(S,mpf(10)**-6,mpf("0.00999"),1500,.05)       # the same class with a large t0: the remainder must still be a true bound
print("values tested:",tot,"not contained:",bad)
