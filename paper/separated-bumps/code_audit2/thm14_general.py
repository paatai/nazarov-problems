# Theorem 1.4 without the hypothesis "Phi(t)/t^theta nondecreasing": u=2^m 1_[0,2^-m), v(x)=(2^-m Phi^{-1}(2^{m-1}x))^{p-1} on [2^{1-m},1).
# Phi: arbitrary growth functions with Phi(0)=0 (staircases with huge plateaus and jumps, max(t,..), loglog, linear). Check K1<=1, K2 with ||v||_inf <=1/2, lower bound.
import numpy as np, math, random
rng=random.Random(3)
def stair(pts):                      # Phi(t)=value of the last step; pts: list of (t_i, y_i), Phi=y_i on (t_{i-1},t_i], y_i>=t_i ; Phi=t beyond
    T=[a for a,b in pts]; Y=[b for a,b in pts]
    def phi(t):
        if t<=0: return 0.
        for a,b in pts:
            if t<=a: return b
        return max(t,Y[-1])
    def inv(y):                      # sup{t: Phi(t)<=y}
        r=0.
        for a,b in pts:
            if b<=y: r=a
            else: return r
        return max(r,y) if y>=max(Y[-1],T[-1]) else r
    return phi,inv
def rand_stair():
    t=1.; y=1.; pts=[(1.,1.)]
    while t<2.0**60:
        t2=t*2.0**rng.choice([.2,1,3,8,15]); y=max(t2,y*2.0**rng.choice([0,0,.1,1,5])); pts.append((t2,y)); t=t2
    return stair(pts)
def smooth(f):
    def inv(y):
        lo,hi=0.,max(1.,y)
        for _ in range(200):
            mid=(lo+hi)/2
            if f(mid)<=y: lo=mid
            else: hi=mid
        return lo
    return f,inv
fam={'t':smooth(lambda t:t),'t log':smooth(lambda t:t*max(1,math.log(math.e*max(t,1e-300))) if t>=1 else t),'max(t^.3,t)':smooth(lambda t:max(t**.3,t) if t>=1 else t**.3)}
for i in range(6): fam['stair%d'%i]=rand_stair()
for name,(phi,inv) in fam.items():
    for p in (1.5,2.,3.):
        for m in (6,20,40):
            w=lambda x:(2.0**-m*inv(2.0**(m-1)*x))**(p-1); k1=k2=0.
            for _ in range(3000):
                a=2.0**rng.uniform(1-m,1.5); al=rng.choice([-2.0**rng.uniform(-m-3,2),0.,2.0**-m*rng.random()]); L=a-al; inter=2.0**-m-max(al,0.)
                if inter<=0: continue
                y=L/inter; t=inv(y); sup=w(min(a,1.))        # <v>_I <= sup
                k1=max(k1,(2.0**m/t)**(p-1)*sup if t>0 else (0 if sup==0 else 9e9)); k2=max(k2,2.0**m/y*sup**(1/(p-1)))
            # lower bound: int_1^{2^{m-1}} y^-p inv(y)^{p-1} dy versus 1+int_1^T (t/Phi)^{p-1} dt/t, T=2^{m-1}
            g=np.linspace(0,(m-1)*math.log(2),40001); ys=np.exp(g); A=np.trapezoid([y**(1-p)*inv(y)**(p-1) for y in ys],g); B=np.trapezoid([(t/phi(t))**(p-1) if phi(t)<1e300 else 0 for t in ys],g)
            assert k1<=1+1e-9 and k2<=.5+1e-9 and A>=B-1/(p-1)-1e-3,(name,p,m,k1,k2,A,B)
            if m==40: print("%-12s p=%.1f m=%d: K1<=%.3f, K2 factor<=%.3f, A=%.2f, B=%.2f, A/(1+B)=%.2f"%(name,p,m,k1,k2,A,B,A/(1+B)),flush=True)
print("all assertions passed")
