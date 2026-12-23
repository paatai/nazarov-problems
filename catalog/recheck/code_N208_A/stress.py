"""Stress test of max(G1,G2)>=0 near all degenerate sets; ball arithmetic with 260 bits, so signs are certified."""
import random, sys, time
from statistics import NormalDist
from flint import arb, ctx
ctx.prec=260
random.seed(20462)
r2=arb(2).sqrt(); a1=3-2*r2; ln2=arb(2).log(); PI=arb.pi()
def mk(wn,wd):
    w=arb(wn)/wd
    def Phi(s): return (1+(s/r2).erf())/2 if float(s.mid())>-3 else (-s/r2).erfc()/2
    def phi(s): return (-(s*s)/2).exp()/(2*PI).sqrt()
    def qtl(t):
        f=float(t.mid()); s=arb(NormalDist().inv_cdf(min(max(f,1e-300),1-1e-16)))
        for _ in range(7): s=(s-(Phi(s)-t)/phi(s)).mid()
        d=arb(2)**-120
        for _ in range(100):
            if Phi(s-d)<t and Phi(s+d)>t: return s+arb(0,1)*d
            d=d*4
        raise ValueError('quantile')
    K=1/(2*phi(qtl(1/(2*w))))
    def B(x):
        fx=float(x.mid())
        if x==0 or x==1: return arb(0)
        if fx<=0.25: return x*(-(x.log())/ln2).sqrt()
        if fx<=0.5: return arb(2)/3*x*(1-x)*(4*r2-3+4*a1*x)
        return K*phi(qtl((1-x)/w))
    def G(x,y):
        c=(x+y)/2; bx=B(x); by=B(y); bc=B(c)
        return ((y-x)**2+by*by).sqrt()+bx-2*bc, (y-x)+(r2-1)*by+bx-2*bc
    return G
def dy(z,bits=100): # exact dyadic number near z
    return arb(int(z*2**60))/arb(2)**60
def samples(n):
    out=[]
    while len(out)<n:
        k=random.randrange(9); e=10**random.uniform(-6,-0.3); e2=10**random.uniform(-6,-0.3)
        if k==0: x=random.random(); y=x+e
        elif k==1: x=e; y=.5+random.choice([-1,1])*e2
        elif k==2: x=e; y=1-e2
        elif k==3: x=.5-e; y=.5+e2
        elif k==4: x=.25+random.choice([-1,1])*e; y=.25+e2
        elif k==5: x=random.random()*.5; y=.5+random.random()*.5
        elif k==6: x=.5+random.random()*.06; y=x+e
        elif k==7: x=random.choice([.25,.5,35/64])+random.choice([-1,1])*e*.1; y=x+e2
        else: x=random.random(); y=random.random()
        if x>y: x,y=y,x
        if 0<=x<=y<=1: out.append((x,y))
    return out
def run(wn,wd,pts):
    G=mk(wn,wd); neg=0; und=0; mn=None; worst=None; first=None
    for x,y in pts:
        X=dy(x); Y=dy(y); g1,g2=G(X,Y)
        if g1>0 or g2>0: 
            v=max(float(g1.mid()),float(g2.mid())); h=y-x
            if h>0:
                r=v/(h*h)
                if mn is None or r<mn: mn=r; worst=(x,y,v)
        elif g1<0 and g2<0: neg+=1; first=first or (x,y,float(g1.mid()))
        else: und+=1
    print(f'w={wn}/{wd}: points {len(pts)}, certified negative {neg} (first {first}), undecided {und}, smallest G/(y-x)^2 = {mn:.4g} at {worst}'); sys.stdout.flush()
t=time.time(); P=samples(60000)
run(29,32,P)
run(8975,10000,P[:30000]); run(896,1000,P[:30000]); run(890,1000,P[:30000])
# exact zeros: (0,y), y<=1/4 ; (0,1/2); (0,1)
G=mk(29,32)
for x,y in [(0,1/8),(0,1/5*0+.1875),(0,.5),(0,1)]:
    g1,g2=G(arb(x),arb(y)); print('G at',(x,y),':',g1.str(8),g2.str(8))
print('time',time.time()-t)
