# Curated by Paata Ivanisvili
# Rigorous (ball arithmetic, python-flint) verification of the elementary inequalities (V0)-(V3) of Part C.
from flint import arb, arb_series, ctx, fmpq_poly, fmpq
import sympy as sp
ctx.prec = 100

# (V0): 0.8*(P0 - (z - z^2)(1.6 - 4 z^2)) - D1^2 > 0 for 0<=z<=sqrt(0.4), Y=z^2
z=sp.symbols('z'); R=sp.Rational
Y=z**2
P0=2-R(12,5)*Y+2*Y**2; D1=1-R(2,5)*Y+Y**2
p=sp.expand(R(4,5)*(P0-(z-z**2)*(R(8,5)-4*Y))-D1**2)
print("V0 polynomial:",p)
P=sp.Poly(p,z)
roots=P.count_roots(0,R(7,11)) # 7/11 > sqrt(0.4)=0.63245..
print("V0: 7/11>sqrt(0.4):", R(7,11)**2>R(2,5), " real roots in [0,7/11]:",roots," value at 0:",p.subs(z,0))

# (V1)-(V3): functions of y=log(1/Y) in [0, log 2.5]
def f(j,y):
    # y is an arb_series
    Y=(-y).exp()
    P0=2-Y*arb(12)/5+2*Y*Y
    D1=1-Y*arb(2)/5+Y*Y
    c=arb(4)/5
    Y35=(-y*arb(7)/2).exp()
    if j==1: return c*(1+Y35*(1+y/2))*(P0+Y*y*(Y-arb(2)/5)*(1+y/6)*arb(4)/3)-D1*D1
    if j==2: return c*(1+Y35)*(P0+Y*y*(Y-arb(2)/5)*(1+y/6)*2)-D1*D1
    if j==3: return c*(1+Y35*(1-y/2))*(P0+Y*y*(Y-arb(1)/5)*2)-D1*D1
def ser(ball,n): return arb_series([ball,1],n)
ymax=arb(5)/2; ymax=ymax.log()
for j in (1,2,3):
    s=f(j,ser(arb(0),4))
    print("V%d: Taylor coefficients at y=0:"%j,[s[k].str(8) for k in range(4)])
    # second derivative >0 on [0,1/5]
    n=400; ok=True; mn=None
    for k in range(n):
        a=arb(k)/(5*n); b=arb(k+1)/(5*n); ball=a.union(b)
        c2=f(j,ser(ball,3))[2]
        if not c2>0: ok=False
        lo=c2.lower(); mn=lo if mn is None or lo<mn else mn
    print("   f''/2>0 on [0,1/5]:",ok,"lower bound",mn.str(6))
    n=4000; ok2=True; mn=None
    top=arb(93)/100  # > log 2.5 = 0.91629
    for k in range(n):
        a=arb(1)/5+(top-arb(1)/5)*k/n; b=arb(1)/5+(top-arb(1)/5)*(k+1)/n; ball=a.union(b)
        v=f(j,ser(ball,1))[0]
        if not v>0: ok2=False
        lo=v.lower(); mn=lo if mn is None or lo<mn else mn
    print("   f>0 on [1/5,0.93]:",ok2,"lower bound",mn.str(6), " log(5/2)<0.93:", bool(ymax<top))
