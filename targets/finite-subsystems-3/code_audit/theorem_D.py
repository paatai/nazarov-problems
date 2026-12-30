# Curated by Paata Ivanisvili
# Theorem D of n142_F3_audit_version.md: finite truncation of the counterexample, exact arithmetic where possible.
from fractions import Fraction as Fr
import math, random
random.seed(5)
def par(n):
    r=2**n*n*n; s=Fr(1,2**(n+10)*r**3); al=n*s/r; R=math.ceil(1/al); assert R<=2/al; return r,s,al,R
# (1) Bessel: sum over n<=12 of the part without y, exact, for |t|=|u_n|=1 (worst sign), real and complex lattice
for cpl in (0,1):
    tot=Fr(0); rhs=Fr(0); fin=True
    for n in range(1,13):
        r,s,al,R=par(n); c=2*r+1; sq=Fr(r*(r+1)*(2*r+1),3)           # sum of k^2, |k|<=r
        cnt=c**(1+cpl); sl2=sq*(1 if not cpl else 2*c)                 # sum of |l|^2
        # |l/r t+u|^2 <= (|l|/r+1)^2 <= 2|l|^2/r^2+2 is not needed: the mixed term cancels in the sum over l -> -l
        tot+=R*s*s*(sl2/r**2+cnt); rhs+=cnt*R*al*al
        fin=fin and s*(3-Fr(3,2))>=al                                   # sqrt2 < 3/2: finite subsystems, u_n=3, t=1
    # with y=+-e_k: |z+1/2|^2 <= 2|z|^2+1/2
    print('complex' if cpl else 'real','| Bessel: 1/4 + 2*',float(tot),'+ 1/2 =',0.25+2*float(tot)+.5,'<1 | |a|^2 = 1/16 +',float(rhs),'| finite subsystems solved by norm 3:',fin)
# (2) No solution: for every n with |u_n|<=|t|<=n some l in Lambda_n forces |y_{n,l,i}| >= (2-sqrt2) alpha_n for all i<=R_n
worst=9
for n in range(1,13):
    r,s,al,R=par(n)
    for _ in range(3000):
        t=complex(random.uniform(-1,1),random.uniform(-1,1)); t=t/abs(t)*random.uniform(.5,max(.5,n)) if n>0 else t
        u=t*random.random()**random.choice([.01,.3,1,5])*complex(math.cos(q:=random.uniform(0,6.3)),math.sin(q))
        z=-u*r/t; l=complex(round(z.real),round(z.imag)); assert abs(l.real)<=r and abs(l.imag)<=r
        need=2*(float(al)-float(s)*abs(l/r*t+u)); worst=min(worst,need*R)
print('(2) min over tests of R_n*min_i|y_{n,l,i}| =',worst,' must be >= 2-sqrt2 =',2-2**.5)
# (3) needed l^1 norm of y for t=1 and some null sequences u_n, truncation n<=N (real scalars, all l)
import numpy as np
for name,u in (('u_n=3/sqrt(n)',lambda n:3/n**.5),('u_n=3/ln(n+1)',lambda n:3/math.log(n+1)),('u_n=3 (not in c_0)',lambda n:3.)):
    S=0; out=[]
    for n in range(1,17):
        r,s,al,R=par(n); l=np.arange(-r,r+1); d=np.abs(l/r+u(n))*r/n      # sigma_n|.|/alpha_n
        S+=2*np.maximum(0,1-d).sum()*float(al)*R; out.append(round(float(S),2))
    print('(3)',name,'needed |y|_1 up to n=1..16:',out)
