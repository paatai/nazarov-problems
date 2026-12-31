# Curated by Paata Ivanisvili
"""N129 O1 blind reconstruction: Green function g_F of finitely many arcs on the circle (explicit hyperelliptic formula, 20000 nodes per gap);
tests of Lemma 2, Lemma 3 (polarization) and Lemma 5 (extremal problem) at random."""
import numpy as np, sys
NQ=int(sys.argv[1]) if len(sys.argv)>1 else 20000; pi=np.pi; rng=np.random.default_rng(5); X=np.cos((np.arange(400)+.5)*pi/400)
class Green:
    def __init__(s,arcs):
        s.a=sorted(arcs); m=s.m=len(s.a); s.e=np.array([v for q in s.a for v in q]); s.gap=[(s.a[i][1],s.a[(i+1)%m][0]+(2*pi if i==m-1 else 0)) for i in range(m)]; s.f=np.arange(m/2,-1e-9,-1)
        A=np.array([s.integ(g,1.) for g in s.gap]); v=np.linalg.svd(A)[2][-1]; s.v=v/(2**(m-1)*np.hypot(v[0],v[len(s.f)]))
    def base(s,y): return np.concatenate([[np.cos(k*y) for k in s.f],[np.sin(k*y) for k in s.f if k>0]])
    def integ(s,g,c):
        """integrals over the part of the gap from its left end to the fraction c (substitution y=mid-half*cos(phi))"""
        l,r=g; ph=(np.arange(NQ)+.5)/NQ*np.arccos(1-2*c); y=l+(r-l)*(1-np.cos(ph))/2; D=np.ones_like(y)
        for e in s.e: D=D*np.abs(np.sin((y-e)/2))
        w=(r-l)/2*np.sin(ph)/np.sqrt(D)*(np.arccos(1-2*c)/NQ); return s.base(y)@w
    def __call__(s,t):
        for l,r in s.gap:
            for q in (t,t+2*pi,t-2*pi):
                if l<q<r: return .5*abs(s.v @ s.integ((l,r),(q-l)/(r-l)))
        return 0.
def arcs_of(ind,pts):
    """arcs of the set F given by indicator values at the midpoints of the partition pts of [0,2pi)"""
    n=len(pts); k0=[i for i in range(n) if ind[i] and not ind[i-1]]; out=[]
    for i in k0:
        j=i
        while ind[(j+1)%n]: j+=1
        l=pts[i]; r=pts[(j+1)%n]; r+= 2*pi if r<=l else 0; out.append((l,r))
    return out
def rand(m,frac=None):
    w=rng.dirichlet(np.ones(2*m)*rng.choice([.5,1,3]))*2*pi; e=np.cumsum(w)-w[0]+rng.uniform(0,.1); return [(e[2*i],e[2*i+1]) for i in range(m)]
import sys
if __name__=="__main__":
    b=1.7; G=Green([(-b/2,b/2)]); print("Lemma 2:",max(abs(np.cosh(G(y))-np.sin(y/2)/np.sin(b/4)) for y in (1.,2.,3.,4.,5.)))
    bad=0; mn=9; cnt=0
    for k in range(0 if len(sys.argv)>1 else 3000):
        F=rand(rng.integers(1,5)); th=rng.uniform(0,2*pi); sg=lambda x: (2*th-x)%(2*pi); inF=lambda x: any((x-l)%(2*pi)<r-l for l,r in F)
        pts=np.array(sorted([v%(2*pi) for q in F for v in q]+[sg(v) for q in F for v in q]+[th%(2*pi),(th+pi)%(2*pi)])); mid=(pts+np.append(pts[1:],pts[0]+2*pi))/2; plus=lambda x: (th-x)%(2*pi)<pi
        ind=[(inF(x) and inF(sg(x))) if plus(x) else (inF(x) or inF(sg(x))) for x in mid]; Fs=arcs_of(ind,pts); A,B=Green(F),Green(Fs)
        assert len(Fs)==len(F) and abs(sum(r-l for l,r in Fs)-sum(r-l for l,r in F))<1e-9
        for t in rng.uniform(0,2*pi,12):
            if inF(t): continue
            d=B(t if plus(t) else sg(t))-A(t); cnt+=1; mn=min(mn,d); bad+=d<-1e-7
    print("Lemma 3: %d tests, smallest difference %.2e, violations %d"%(cnt,mn,bad))
    w=-9; cnt=0
    for k in range(4000):
        F=rand(rng.integers(1,6))
        if min([r-l for l,r in F]+[F[i+1][0]-F[i][1] for i in range(len(F)-1)])<1e-6: continue
        A=Green(F); g=A.gap[rng.integers(len(F))]; c=rng.uniform(0,1) if rng.random()<.5 else 1.; u=(g[1]-g[0])*c; tot=sum(r-l for l,r in A.gap); s=tot-u
        if s<=1e-6 or u<=1e-6 or s>u: continue
        f=np.arccosh(np.cos((u-s)/4)/np.cos((u+s)/4)); T=[g[0]+u+(g[1]-g[0]-u)*z for z in np.linspace(0,1,6)[:-1]]+[l+(r-l)*z for l,r in A.gap if l!=g[0] for z in np.linspace(.05,.95,9)]
        for t in T: v=A(t)-f; cnt+=1; w=max(w,v)
    print("Lemma 5: %d tests, largest g_F(t)-arccosh f(u,s) = %.2e"%(cnt,w))
