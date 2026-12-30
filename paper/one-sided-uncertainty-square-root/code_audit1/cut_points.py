# Curated by Paata Ivanisvili
# Paper audit, N130 square root paper: tests of Lemma 4.3 (cut points), of the sum in Step 4 of Prop. 3.1 and of Lemma 2.2.
import random, math
from fractions import Fraction as F
random.seed(7)
def smax():
    best=0
    for i in range(1,40000):
        t=i/1000; s=sum(1/k for k in range(max(1,math.ceil(t/2-1e-12)),int(t+1e-12)+1)); best=max(best,(s,t) if best else (s,t)) if best else (s,t)
    return best
print('Step 4: max of the sum of 1/k over t/2<=k<=t, 0<t<40:',smax())
def meas(E,x,y): return sum(max(F(0),min(b,y)-max(a,x)) for a,b in E)
def comps(E):                                   # components of the set of bad points, exact: running minimum of phi
    pts=sorted({p for I in E for p in I}|{F(0)}); lo=min(pts)-1
    phi=lambda x:16*meas(E,lo-1,x)-x
    bad=[]; m=phi(lo); arg=lo; xs=[lo]+pts
    i=0; cur=lo; run=phi(lo); start=None
    for u,v in zip(xs,xs[1:]):
        if u==v: continue
        fu,fv=phi(u),phi(v)                     # linear on (u,v)
        if start is None:
            if fv>fu: start=u; run=fu           # rises: bad from u on
        else:
            if fv<=run:                         # comes back to the running minimum inside (u,v]
                x=u+(run-fu)*(v-u)/(fv-fu); bad.append((start,x)); start=None
    if start is not None: bad.append((start,F(0)))
    return bad
def test(E,a,astar,A0):
    bad=comps(E); good=lambda x: all(not(l<x<r) for l,r in bad) and not any(r==0 and x==0 and l<0 for l,r in bad if meas(E,l,0)*16>-l)
    assert sum(r-l for l,r in bad)<=16*a
    cand=sorted({p for I in bad for p in I}|{-A0,-A0-17*a}); T=None
    for x in sorted(cand,reverse=True):
        if -A0-17*a<=x<=-A0 and good(x): T=x; break
    assert T is not None
    cur=None; n=0; prev=None
    while cur is None or cur<T:
        base=min([l for l,r in E]+[T])-1 if cur is None else cur
        # small step: largest good x<=T with |E cap (cur,x)|<=astar
        lo=base; hi=T
        if meas(E,base,T)<=astar: xm=T
        else:
            ps=sorted({base,T}|{p for I in E for p in I if base<p<T}); xm=base
            for u,v in zip(ps,ps[1:]):
                if meas(E,base,v)<=astar: xm=v
                else: xm=u+(astar-meas(E,base,u)); break
        y=xm
        for l,r in bad:
            if l<y<r: y=l
        if cur is None or y>cur: new=y; assert meas(E,base,new)<=astar
        else:
            I=[(l,r) for l,r in bad if l==cur]; assert I, 'dense step without a component'; new=I[0][1]; assert new-cur<=16*a and new<=T and meas(E,cur,new)>astar
        if cur is None: assert new<=T
        prev,cur=cur,new; n+=1; assert n<10**4
    assert n<=1+2*a/astar, (n,1+2*a/astar)
    return n,1+2*a/astar
w=0
for tr in range(4000):
    k=random.randint(0,9); xs=sorted(random.sample(range(1,4000),2*k)); E=[(-F(xs[2*i+1],97),-F(xs[2*i],97)) for i in range(k)]
    if random.random()<.4: E=[(l,l+(r-l)/random.choice([5,17,40,200])) for l,r in E]
    E.sort(); a=max(meas(E,F(-10**4),F(0)),F(1,50)); n,b=test(E,a,a/random.choice([1,2,3,7,20,55]),F(random.randint(0,30),random.choice([1,3])))
    w=max(w,n/float(b))
print('Lemma 4.3: 4000 random sets, all conditions true; largest n/(1+2a/a_*) = %.3f'%w)
