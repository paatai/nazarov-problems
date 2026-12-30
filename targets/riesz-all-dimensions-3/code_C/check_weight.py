# Curated by Paata Ivanisvili
# Rigorous (ball arithmetic) check of the one inequality left to a computation in Theorem 1 (constructor_C.md, Lemma 5):
#   for all lambda>=3 and 1/2<=z<=40 :   ghat(z,x) < g(z),   x=1/(lambda+1) in [0,1/4],
# ghat = (1/(e sqrt(pi))) (1-e^-z)^2 T^(1/2) z^(-3/2) * c(x) * (t/tanh t)^(1/2) * exp( t/2 - z(1-x/2) logcosh(t)/t )
#        * exp( -rho (1/T-1) ) * ( 1 + (2/e) T/( z(1-3x/2) tanh(t)/t ) ) / erf( sqrt( z(1-x) (tanh(t)/t)/T ) )
# t=z x, T=(sinh z - z)/(cosh z -1), c(x)=sqrt(1-x)/(1-3x/2), rho = z(1-x/2)(e^{2t}-1)/(2t)
# g(z)=0.23 z^(-3/2) for z>=8, g(z)=0.23*8^(-3/2)*(5/2-3z/16) for z<=8.
from flint import arb, ctx
import sys
ctx.prec=80
E1=arb(1).exp(); PI=arb.pi()
def ball(a,b): return arb((a+b)/2, (b-a)/2*1.0000001+1e-25)
def tanhc(t_lo,t_hi):      # enclosure of tanh(t)/t on [t_lo,t_hi]; decreasing in t, value 1 at 0
    hi = arb(1) if t_lo==0 else arb(t_lo).tanh()/arb(t_lo)
    lo = arb(1) if t_hi==0 else arb(t_hi).tanh()/arb(t_hi)
    return lo.union(hi)
def lcc(t_lo,t_hi):        # logcosh(t)/t increasing, 0 at 0
    lo = arb(0) if t_lo==0 else arb(t_lo).cosh().log()/arb(t_lo)
    hi = arb(0) if t_hi==0 else arb(t_hi).cosh().log()/arb(t_hi)
    return lo.union(hi)
def exc(t_lo,t_hi):        # (e^{2t}-1)/(2t) increasing, 1 at 0
    lo = arb(1) if t_lo==0 else ((2*arb(t_lo)).exp()-1)/(2*arb(t_lo))
    hi = arb(1) if t_hi==0 else ((2*arb(t_hi)).exp()-1)/(2*arb(t_hi))
    return lo.union(hi)
def Tf(z): return (z.sinh()-z)/(z.cosh()-1)
def T_encl(a,b): return Tf(arb(a)).union(Tf(arb(b)))   # T is increasing (proved in the text)
def up(a): return a.upper()
def ghat_upper(z0,z1,x0,x1):
    # monotone pieces are evaluated at end points, the rest with balls
    T=T_encl(z0,z1); x=ball(x0,x1); z=ball(z0,z1)
    t0=z0*x0; t1=z1*x1
    tc=tanhc(t0,t1); lc=lcc(t0,t1); ec=exc(t0,t1); t=ball(t0,t1) if t1>0 else arb(0)
    c=(1-x).sqrt()/(1-arb(3)*x/2)
    ex=t/2 - z*(1-x/2)*lc - z*(1-x/2)*ec*(1/T-1)
    lead=(1-(-z).exp())**2*T.sqrt()/(z*z.sqrt())
    er=(z*(1-x)*tc/T).sqrt().erf()
    val=lead*c/tc.sqrt()*ex.exp()*(1+2/E1*T/(z*(1-arb(3)*x/2)*tc))/er/(E1*PI.sqrt())
    return val
def g_lower(z1):  # g decreasing: lower bound on [z0,z1] is g(z1)
    z=arb(z1)
    if z1>=8: return arb(23)/100/(z*z.sqrt())
    return arb(23)/100/(arb(8)*arb(8).sqrt())*(arb(5)/2-3*z/16)
def run():
    stack=[]; nz=79
    z=0.5
    while z<40:
        dz=0.05 if z<12 else 0.5
        for i in range(25): stack.append((z,min(z+dz,40.0),i*0.01,(i+1)*0.01))
        z=min(z+dz,40.0) if z+dz<40 else 40.0
    n=0; worst=0.0
    while stack:
        a=stack.pop(); n+=1
        v=ghat_upper(*a); G=g_lower(a[1])
        if v<G:
            r=float((v/G).upper()); worst=max(worst,r); continue
        z0,z1,x0,x1=a
        if z1-z0<1e-5 and x1-x0<1e-6: print("FAIL",a,v,G); return False
        if (z1-z0)>4*(x1-x0): m=(z0+z1)/2; stack+= [(z0,m,x0,x1),(m,z1,x0,x1)]
        else: m=(x0+x1)/2; stack+= [(z0,z1,x0,m),(z0,z1,m,x1)]
        if n>4000000: print("too many boxes"); return False
    print("verified: ghat<g on [1/2,40]x[0,1/4]; boxes",n,"largest certified ratio %.6f"%worst)
    return True
ok=run()
area=arb(23)/100*arb(15)/4/arb(8).sqrt()
print("total weight Omega =",area,"  < 1/3 :", area<arb(1)/3)
sys.exit(0 if ok else 1)
