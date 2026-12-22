# Curated by Paata Ivanisvili
"""Section 6.2, Step 3: (6.7), (6.8), (6.9) for adversarial families A_J of disjoint dyadic cells of J=[0,1).

The families are given by integers (p,q): c=[p 2^-q,(p+1) 2^-q), q>=6, sum |c|^2 <= 2^-12, and may use 6<=q<=60, so that
cells accumulate on more than 50 scales.  A hill climb tries to make sum_c |c| r_c/(r_c^2+(x-x_c)^2) large.
Everything is computed from differences of exact dyadic numbers (fractions), so there is no cancellation.
"""
import random, math
from fractions import Fraction as Fr
random.seed(5)
def disjoint(fam):
    fam=sorted(set(fam),key=lambda c:c[1]); keep=[]
    S=set()
    for p,q in fam:
        ok=True; a,b=p,q
        while b>=0:
            if (a,b) in S: ok=False;break
            a>>=1; b-=1
        if ok: S.add((p,q)); keep.append((p,q))
    return keep
def prep(fam):
    C=[(Fr(2*p+1,2**(q+1)),2.0**(-q)) for p,q in fam]
    n=len(C); D=[[abs(float(C[i][0]-C[j][0])) for j in range(n)] for i in range(n)]
    r=[max(C[j][1]*(1+D[i][j]/C[j][1])**-1.5 for j in range(n)) for i in range(n)]
    return C,r
def total(C,r,x):
    s=0.
    for (xc,l),rc in zip(C,r):
        d=float(x-xc); s+=l*rc/(rc*rc+d*d)
    return s
def best(fam):
    fam=disjoint(fam); 
    if sum(4.0**-q for p,q in fam)>2.0**-12: return -1,None,fam
    C,r=prep(fam); m=(-1,None)
    for (xc,l) in C:
        for x in (xc,xc+Fr(l)/2,xc-Fr(l)/2,xc+2*Fr(l)):
            t=total(C,r,x)
            if t>m[0]: m=(t,x)
    return m[0],m[1],fam
def ell(C,x): return max(l*(1+abs(float(x-xc))/l)**-1.5 for xc,l in C)
def test67_68(fam):
    C,r=prep(fam); w=0; I=0
    pts=[xc for xc,l in C][:12]
    for x in pts:
        lx=ell(C,x)
        for t in pts:
            d=abs(float(x-t)); lt=ell(C,t); w=max(w,lt/(3*max(lx,lx**.4*d**.6)))
        # (6.8): integral in the variable log|x-t|, both sides
        s=0.; h=0.05
        for side in (-1,1):
            u=math.log(lx)-14
            while u<math.log(4e3):
                y=math.exp(u); t=x+Fr(side*y); lt=ell(C,t); s+=lt/(lt*lt+y*y)*y*h; u+=h
        I=max(I,s)
    # |l - r_c| on c and the two inequalities before (6.9)
    z=0
    for (xc,l),rc in list(zip(C,r))[:12]:
        for f in (-0.5,-0.25,0.25,0.5):
            lt=ell(C,xc+Fr(l*f)); z=max(z,rc/4/lt,lt/(2*rc))
    return w,I,z
def families():
    yield 'equal neighbours',[(p,8) for p in range(16)]
    yield 'geometric to 0',[(1,q) for q in range(7,60)]
    yield 'geometric, two sided at 1/3',[((2**q)//3+s*k,q) for q in range(7,58) for s in (-1,1) for k in (2,3)]
    yield 'geometric, dense ring',[((2**q)//3+s*k,q) for q in range(8,50) for s in (-1,1) for k in (2,3,4,5)]
    for d in (3,4,6):
        F=[]
        def rec(p,q,dep):
            if dep==0 or len(F)>260: return
            F.append((4*p+1,q+2)); rec(4*p,q+2,dep-1); rec(4*p+3,q+2,dep-1)
        rec(0,5,d); yield 'Cantor gaps depth %d'%d,F
def main():
    for name,f in families():
        while sum(4.0**-q for p,q in disjoint(f))>2.0**-12: f=[(p,q+1) for p,q in f]
        t,x,fam=best(f); w,I,z=test67_68(fam)
        print('%-30s cells=%3d  (6.9) sum=%6.3f  (6.7) ratio=%.3f  (6.8) integral=%6.3f  l versus r_c: %.3f'%(name,len(fam),t,w,I,z),flush=True)
    bestall=(0,None)
    for trial in range(3):
        fam=[(random.randrange(2**7),7)]
        cur=best(fam)[0]
        for step in range(260):
            g=list(fam); u=random.random()
            if u<.6 or len(g)<2:
                p,q=random.choice(g); s=random.choice([-3,-2,-1,1,2,3]); dq=random.choice([-2,-1,0,0,1,1,2,3])
                q2=min(60,max(7,q+dq)); base=(p+s)*2**(q2-q) if q2>=q else (p+s)>>(q-q2)
                g.append((base+random.choice([0,0,1,-1]),q2))
            elif u<.75: g.pop(random.randrange(len(g)))
            else:
                i=random.randrange(len(g)); p,q=g[i]; g[i]=(p+random.choice([-1,1]),q)
            g=[c for c in g if 0<=c[0]<2**c[1]]
            if not g: continue
            t,x,g=best(g)
            if t>=cur: fam,cur=g,t
        w,I,z=test67_68(fam)
        print('hill climb %d: cells=%d scales=%d..%d (6.9) sum=%.3f (6.7) ratio=%.3f (6.8) integral=%.3f l versus r_c: %.3f'%(trial,len(fam),min(q for p,q in fam),max(q for p,q in fam),cur,w,I,z),flush=True)
main()
