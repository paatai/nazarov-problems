# Curated by Paata Ivanisvili
# Sheet version of Theorem C: sparse points measured on the LEFT side only, density 1/17.
# (1) rising sun lemma: components J of U^-(E) = {x: |E n (x-s,x)| > c s for some s>0} satisfy |E n J| = c|J|;
# (2) harmonic measure of E n (-inf,x0) at x0-s+is for x0 not in U^-(E): sup = c(1/pi+1/2); (3) exponents.
import math, random
from fractions import Fraction as Q
c = Q(1,17); random.seed(4)
def compsL(E):
    # F(x)=|E n(-inf,x)|-cx ; x in U^- iff F(x) > min_{y<=x}F(y)
    out=[]; F=Q(0); lo=F; start=None; prev=E[0][0]
    for l,r in E:
        if start is not None:
            z=prev+(F-lo)/c                     # F returns to lo at z
            if z<=l: out.append((start,z)); F=lo-c*(l-z); lo=F; start=None
            else: F-=c*(l-prev)
        else: F-=c*(l-prev); lo=F
        if start is None: start=l
        F+=(1-c)*(r-l); prev=r
    out.append((start,prev+(F-lo)/c)); return out
bad=0; mx=0
for _ in range(2000):
    x=Q(0); E=[]
    for _ in range(random.randint(1,12)):
        g=Q(random.randint(1,1000),10**random.randint(0,3)); w=Q(random.randint(1,100),10**random.randint(0,3)); E.append((x+g,x+g+w)); x+=g+w
    U=compsL(E); a=sum(r-l for l,r in E)
    for J in U:
        m=sum((min(r,J[1])-max(l,J[0]) for l,r in E if r>J[0] and l<J[1]),Q(0)); bad+= m!=c*(J[1]-J[0]); mx=max(mx,(J[1]-J[0])/a)
        # sparse from the left at both end points
        for x0 in J:
            for l,r in E:
                if l<x0:
                    s=x0-l; bad+= sum((min(rr,x0)-max(ll,l) for ll,rr in E if rr>l and ll<x0),Q(0))>c*s
print("violations",bad," max |J|/|E| =",float(mx)," (<=17)")
w=float(c)*(1/math.pi+.5); print("harmonic measure bound at a left-sparse point:",w)
lam=.95
print("Lemma 6 exponent",1-.25-w," Prop.5 exponent",(1-w)*15/16-.25," Prop.7 second half",(1-.25-w)*.6)
print("dense step: growth 2pi*20*21 =",2*math.pi*20*21,"<= 3000;  right side",(1-.25-w)*lam-.1," left side",.5*lam-.1," after transfer",(1-.25-w)*(.5*lam-.1),"> 1/4")
