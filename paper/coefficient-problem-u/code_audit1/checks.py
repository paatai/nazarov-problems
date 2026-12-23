# Numerical and exact checks for the audit of "Large spaces and the coefficient problem ...". Evidence only.
from fractions import Fraction as Fr
import math, random, cmath
random.seed(7)
ok=lambda b,t: print(('ok   ' if b else 'FAIL ')+t)
# --- Section 3
ok(sum(Fr(1,2**(k+1)) for k in range(1,60))<Fr(1,2),'sum kappa_k <= 1/2')
ok(all(2*Fr(1,2**(5*k+2))/Fr(1,2**(k+1))==Fr(1,16**k) for k in range(1,20)),'2 eps_k/kappa_k = 16^-k')
ok(Fr(64,9)*Fr(1,4096)*Fr(4,3)<Fr(1,4),'Step 2: measure of the complement of D: %s beta^2'%(Fr(64,9)*Fr(1,4096)*Fr(4,3)))
ok(all(Fr(1,2**(5*k+2))<=Fr(1,32)*Fr(1,4**k) for k in range(1,20)),'eps_k <= 4^-k/32')
ok(Fr(33,32)/128<Fr(1,100),'33/4096 < 1/100')
ok(Fr(1,16)-Fr(1,100)>Fr(1,20),'1/16-1/100 > 1/20')
ok(all(64*Fr(1,2**k)*2**(5*(k+1)+2)==2**(4*k+13) for k in range(20)),'lambda_k/eps_{k+1} = 2^(4k+13)/beta')
ok(abs(sum((4*k+14)/2**k for k in range(80))-36)<1e-12,'sum 2^-k(4k+14) = 36')
# --- Lemma 4.1
w=0
for _ in range(400000):
    s=lambda: cmath.rect(10**random.uniform(-3,1),random.uniform(0,2*math.pi))
    x,y,e=s(),s(),s()
    w=max(w,abs(abs(x+y+e)-abs(x+y)-abs(x+e)+abs(x))*abs(x)/(abs(y)*abs(e)))
ok(w<=8,'Lemma 4.1: largest quotient found %.3f <= 8'%w)
# --- Theorem 3
for tau in (0.5,0.25,0.05):
    z=lambda s: sum(k**-s for k in range(1,20000))+20000**(1-s)/(s-1)
    c1=1/(2*z(1+tau)); c2=z(1+2*tau)**-0.5
    ok(c1<1 and c2<1,'tau=%.2f: c1=%.3f c2=%.3f'%(tau,c1,c2))
    ok(all(0.5*((k+2)/(k+1))**(0.5+tau)<=1 for k in range(100)),'   lambda_k non-increasing')
    b=0.3
    ok(all(abs((b*b*c1*(k+1)**(-1-tau)*2.0**-(k+1)/160)/(160*2.0**-k/(b*c2*(k+1)**(-0.5-tau)))-c1*c2/51200*b**3*(k+1)**(-1.5-2*tau))<1e-15 for k in range(30)),'   delta_k')
ok(Fr(3,320)<Fr(1,16)-Fr(1,20),'(c): 3/320 < 1/80'); ok(2*(1+Fr(1,320))<=3,'(c): 2(1+1/320) <= 3')
# --- Proposition 4.2
n=400
ok(Fr(3,2)<=4,'(a) k=0'); ok(320+2<=400,'(a): 8*40+2 beta^2 <= 400')
ok(3/(32*math.sqrt(n))<1/32-1/40,'(c): %.5f < %.5f'%(3/(32*math.sqrt(n)),1/32-1/40))
ok(4*(1+1/(2*800*n))<=5,'norm of G\'-G')
b=0.7; Lam=8*math.sqrt(n)/b
ok(abs((b*b/(1600*n*Lam))-b**3/(12800*n**1.5))<1e-15,'eps_{k+1}/lambda_k'); ok(abs(16*n/Lam**2-b*b/4)<1e-12,'measure = beta^2/4')
om=lambda z: abs(z)-(0 if abs(z)<=.5 else (abs(z)-.5)**2 if abs(z)<=1 else abs(z)-.75)
ch=lambda z: abs(z)-om(z)
w1=w2=0; lo=1; hi=0
for _ in range(400000):
    s=lambda a=-2,c=0.7: cmath.rect(10**random.uniform(a,c),random.uniform(0,2*math.pi))
    x,y,e=s(),s(),s(); lo=min(lo,om(x)); hi=max(hi,om(x))
    w1=max(w1,abs(ch(x+y)+ch(x-y)-2*ch(x))/abs(y)**2); w2=max(w2,abs(ch(x+y+e)-ch(x+y)-ch(x+e)+ch(x))/(abs(y)*abs(e)))
ok(w1<=2 and w2<=2 and lo>=0 and hi<=.75,'(4.4): %.3f, %.3f <= 2; omega in [%.3f,%.3f]'%(w1,w2,lo,hi))
# --- Remark 3.2
for n in (2,3,5,17):
    b=4/(math.pi*math.sqrt(n)); ok(b<=1 and math.sqrt(2)*n/math.pi>=0.5*b**-2,'n=%d: beta=%.3f, sqrt2 n/pi = %.3f beta^-2'%(n,b,math.sqrt(2)*n/math.pi*b*b))
# --- L^1 is convex of order 2 with 1/2
def I(r): return sum(abs(1+r*cmath.exp(2j*math.pi*(t+.5)/4000)) for t in range(4000))/4000
ok(min(I(r)**2-1-r*r/2 for r in [i/20 for i in range(1,200)])>=-1e-9,'I(r)^2 >= 1+r^2/2')
# --- Prop 5.3: integral of |Delta chi|
for tau in (0.5,0.1,0.02):
    N=200000; tot=0
    for i in range(N):
        u=(i+.5)/N; y=u**(1/tau)  # y=1-|w|^2, dy = (1/tau) u^(1/tau-1) du ; y^(tau-1)dy = du/tau
        x=1-y
        tot+=abs(tau*x-y)*(1/tau)/N     # |tau x y^(tau-1) - y^tau| dy
    val=4*(1+tau)*math.pi*tot
    ok(val<=4*math.pi*(2+tau)+1e-6,'tau=%.2f: int|Delta chi| = %.3f <= %.3f'%(tau,val,4*math.pi*(2+tau)))
# --- Lemma 6.2
ok(Fr(1,3)+Fr(1,8)*Fr(4,3)==Fr(1,2),'1/3+1/6 = 1/2'); ok(2*math.sqrt(2)+1/math.sqrt(2)<4,'2 sqrt2 + 1/sqrt2 < 4'); ok(all((1-d)**2>=1-2*d and 1/(1-d)<=1+2*d and (1-d)**-2<=2 for d in (.01,.1,.25)),'(6.4)')
# --- Theorem 8
ok(12*2*24==576,'576'); ok(all(1/(1-math.sqrt(1-c*c/8))<=16/c**2 for c in (.05,.3,1.0)),'geometric series')
ok(max(math.log(6/s)/math.log(2/s) for s in [i/1000 for i in range(1,1000)])<=1+math.log(3)/math.log(2)+1e-9,'log 6/s <= C log 2/s')
