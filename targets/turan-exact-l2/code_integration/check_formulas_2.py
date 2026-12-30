# Curated by Paata Ivanisvili
# Further sanity checks: Lemma 2.1, the formula for q in Remark 3.1 (n=2), Theorem 1.2 for n=2, Corollary 1.7.
import random
from mpmath import mp, mpf, mpc, quad, exp, pi, cos, sin, legendre, sqrt
mp.dps=25
random.seed(7)
def E3(f):   # mean over the simplex, n=3
    return 2*quad(lambda x: quad(lambda y: f((x,y,1-x-y)),[0,1-x]),[0,1])
W=lambda z: exp(mpc(0,1)*z*mpf('0.7'))*(1+z*z)
mx=0
for tr in range(4):
    z=[mpc(random.uniform(-2,2),random.uniform(0.3,2)) for _ in range(3)]
    m=lambda th: 1/sum(t/w for t,w in zip(th,z))
    mp.dps=15
    L=E3(lambda th: m(th)**3*W(m(th))); R=z[0]*z[1]*z[2]*E3(lambda th: W(sum(t*w for t,w in zip(th,z))))
    mx=max(mx,abs(L/R-1)); mp.dps=25
print("Lemma 2.1, n=3, upper half-plane: rel. error",mp.nstr(mx,3))
# n=2: q(t)=(1-t/b)p(0)+(t/b)e(b)p(b); max over a of int_a^b|q|^2/int_a^b|p|^2
worst=0
for tr in range(300):
    b=mpf(random.uniform(0.3,4)); l=[mpc(random.uniform(-4,4),-random.choice([0,0,random.random()])) for _ in range(2)]
    c=[mpc(random.gauss(0,1),random.gauss(0,1)) for _ in range(2)]
    p=lambda t: sum(ci*exp(mpc(0,1)*li*t) for ci,li in zip(c,l))
    d=l[0]-l[1]
    e=(exp(-mpc(0,1)*l[1]*b)-exp(-mpc(0,1)*l[0]*b))/(mpc(0,1)*b*d)
    q=lambda t: (1-t/b)*p(mpf(0))+(t/b)*e*p(b)
    for a in [0,b/4,b/2,3*b/4,b*mpf('0.95')]:
        mp.dps=15
        r=quad(lambda t: abs(q(t))**2,[a,b])/quad(lambda t: abs(p(t))**2,[a,(a+b)/2,b])
        mp.dps=25
        worst=max(worst,r)
print("Theorem 1.2, n=2, explicit q: max ratio",mp.nstr(worst,10))
# Corollary 1.7: random E (union of intervals), two real frequencies
worst=0
for tr in range(400):
    T=mpf(random.uniform(0.5,6)); l=random.uniform(0.2,3); c=mpc(random.gauss(0,1),random.gauss(0,1)); c2=mpc(random.gauss(0,1),random.gauss(0,1))
    p=lambda t: abs(c+c2*exp(mpc(0,1)*l*t))
    grid=[T*k/400 for k in range(401)]
    vals=[(p(t),t) for t in grid]
    M=max(v for v,_ in vals)
    vals.sort(key=lambda x:x[0])
    k=random.randint(8,380)
    # worst E of measure about k/400 T: the sublevel set
    eta=vals[k-1][0]; delta=T*k/400
    worst=max(worst,(M/eta)/(2*T/delta-1))
print("Corollary 1.7 (sublevel sets on a grid, discretisation error about 1/k): max ratio",mp.nstr(worst,6))
