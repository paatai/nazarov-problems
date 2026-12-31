# Curated by Paata Ivanisvili
# Independent numerical test of the certificate (not part of the proof): vertex sum, bound (A2), multipliers by quadrature of the kernel itself.
import json,sys,random
from fractions import Fraction as Fr
from mpmath import mp,mpf,mpc,quad,gamma,rgamma,log,exp,cosh,re,sin,cos,factorial,inf
mp.dps=90
T=[(lambda f:[mpc(f(t[k][0]),f(t[k][1])) for k in ("a","b","c","lam")])(lambda x: mpf(Fr(x).numerator)/Fr(x).denominator) for t in json.load(open(sys.argv[1]))["terms"]]
def B(P,Q,R):
    # V L written out term by term: V = P d_P - Q d_Q + (P-Q) d_R
    lp,lq,lr=log(P),log(Q),log(R); s=mpc(0)
    for a,b,c,l in T:
        m1=exp(-a*lp-b*lq-c*lr); m2=exp(-b*lp-a*lq-c*lr); s+=l*((b-a)*(m1+m2)-c*(P-Q)/R*(m1-m2))
    return re(s)
def ps(P,Q,R): H=8; return ((P+Q-R)*(P*Q)**-H+(P+R-Q)*(P*R)**-H+(Q+R-P)*(Q*R)**-H)/2
random.seed(5); worst=0
for _ in range(6):
    x,y,z=[[mpf(random.random()) for _ in range(3)] for _ in range(3)]; d=lambda u,v: sum((p-q)**2 for p,q in zip(u,v)); P,Q,R=d(x,y),d(x,z),d(y,z); v=B(P,Q,R)+B(P,R,Q)+B(Q,R,P); worst=max(worst,abs(v/(28*ps(P,Q,R))-1))
print("vertex sum / (28 p_15) - 1, random triangles: max",mp.nstr(worst,3))
print("(A2): |B| M^16 mu^14 for mu -> 0:")
for mu in (mpf(10)**-1,mpf(10)**-2,mpf(10)**-3,mpf(10)**-4):
    r1=[]; 
    for c in (-1,-.5,0,.5,1): r1.append(abs(B(mpf(1),1+2*c*mu+mu*mu,mu*mu))*mu**14); r1.append(abs(B(mu*mu,mpf(1),1+2*c*mu+mu*mu))*mu**14)
    print("  mu=%s  short side yz: max %s   short side xy: max %s"%(mp.nstr(mu,2),mp.nstr(max(r1[0::2]),6),mp.nstr(max(r1[1::2]),6)))
def formula(n,eta):
    z=mpc(mpf(15+n)/2,eta); zb=z.conjugate(); return re(sum(1j*eta*l*rgamma(c)*(gamma(zb-a)*gamma(z-b)-gamma(zb-b)*gamma(z-a)) for a,b,c,l in T))/factorial(n)
h=mpf(10)**-12
def bn(n,t):
    f=lambda C: B(exp(t),exp(-t),2*cosh(t)-C)
    if n==0: return f(mpf(0))
    if n==1: return (f(h)-f(-h))/(2*h)
    return (f(h)-2*f(mpf(0))+f(-h))/(2*h*h)
def trap(n,eta,st=mpf(8)/100,L=46):
    # even analytic integrand with decay exp(-|t|): the trapezoidal rule converges exponentially
    N=int(L/st); return st*(bn(n,mpf(0))+2*sum(bn(n,k*st)*cos(2*eta*k*st) for k in range(1,N+1)))
for n,eta in ((0,mpf(1)/2),(0,mpf(2)),(1,mpf(1)),(2,mpf(1)/2)):
    print("m_%d(tau=%s): quadrature %s  formula (2.1) %s"%(n,mp.nstr(2*eta,3),mp.nstr(trap(n,eta),14),mp.nstr(formula(n,eta),14)),flush=True)
