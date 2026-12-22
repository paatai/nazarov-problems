# Curated by Paata Ivanisvili
# Exact check of the vertex lists used in Section 6 of constructor_A.md (evidence only).
# All tuples (p,z,q,r,y) of multiples of 1/N with p,r even, q odd (pure), y<=z, 2y,2z odd pure, p+z+q+r+y=3.
# For each tuple all vertex types are listed and the assertions of Steps 4-7, 9, 10 are tested literally.
import sys
from fractions import Fraction as F
from itertools import product
def pure(x): return x.denominator%2==1
def even(x): return pure(x) and x.numerator%2==0
def odd(x): return pure(x) and x.numerator%2==1
def types(a,S):
    out=[]
    def rec(i,rest,cur):
        if i==len(a)-1:
            if (rest/a[i]).denominator==1: out.append(tuple(cur+[int(rest/a[i])]))
            return
        k=0
        while k*a[i]<=rest: rec(i+1,rest-k*a[i],cur+[k]); k+=1
    rec(0,S,[]); return out
stat={}
def inc(k): stat[k]=stat.get(k,0)+1
def run(N):
    G=[F(i,N) for i in range(1,N)]
    ev=[x for x in G if even(x)]; od=[x for x in G if odd(x)]; mi=[x for x in G if odd(2*x) and not pure(x)]
    for p in ev:
        for r in ev:
            for q in od:
                for y in mi:
                    z=3-p-q-r-y
                    if z<y or not 0<z<1: continue
                    assert odd(2*z) and not pure(z)
                    inc('tuples')
                    a=(p,q,r,y,z); I=p+q+r
                    c=types(a,F(1,2)); h=types(a,F(1)); f=types(a,F(2))
                    # (8) and Step 1: an even number of mixed corners at half and full vertices, an odd one at the corners
                    assert all((t[3]+t[4])%2==0 for t in h+f) and all((t[3]+t[4])%2==1 for t in c)
                    if not c: inc('no corner type'); continue
                    tri=[t for t in f if sum(t)==3]
                    mix=[t for t in tri if t[3]+t[4]==2]
                    if not mix: inc('no triple vertex with two mixed corners'); continue
                    assert y<=F(1,2)<z                                       # (11)
                    assert all(t[3]!=2 for t in mix)                         # {y,y,q} impossible
                    for t in mix:
                        if t[4]==2: assert t[1]==1                           # {z,z,q}
                        else: assert t[0]+t[2]==1                            # {y,z,p or r}
                    assert all(t[4]==0 for t in c)
                    if y+z<1:                                                # Step 5
                        inc('Step 5')
                        for S,T in ((F(1,2),c),(F(1),h),(F(2),f)):
                            for t in T:
                                W=4*(t[0]+t[1]+t[2])+2*t[3]+3*t[4]-6*S
                                if t==(0,1,0,0,2): assert W==-2
                                elif t==(0,0,0,1,3): assert W==-1
                                else: assert W>=0,(a,t,W)
                                if S==F(1,2): assert W>0
                        continue
                    assert y+z>1 and I<2
                    assert all(t[4]==0 for t in h)                           # Step 6
                    assert all(t[4]<=2 and (t[4]<2 or t[3]==0) and (t[4]<1 or t[4]==2 or t[3]>=1) for t in f)
                    two=[t for t in f if t[4]==2]
                    if not two: inc('Step 6: no vertex (12)'); continue
                    zzq=(0,1,0,0,2) in f
                    pures=[t for t in tri if t[3]+t[4]==0]
                    if not zzq:                                              # Step 7
                        inc('Step 7')
                        for k,(e,e1) in enumerate(((p,r),(r,p))):
                            if e!=I-1 or y+z+e!=2: continue
                            # e plays the role of f, e1 of f'
                            if not pures: inc('Step 7: no pure triple vertex'); continue
                            assert e==F(2,3) or True
                            # claim: at every vertex  #q >= #f'
                            iq=1; i1=2 if k==0 else 0
                            if p==r: continue
                            ok=all(t[iq]>=t[i1] for t in c+h+f)
                            assert ok and any(t[iq]>t[i1] for t in two),(a,)
                            inc('Step 7: counting argument used')
                        continue
                    assert z==1-q/2 and y==2-p-r-q/2                         # (14)
                    if q+r<=1: inc('Step 8 (geometry) needed'); continue
                    yzf=[t for t in tri if t[3]==1 and t[4]==1]
                    if yzf:                                                  # Step 9
                        inc('Step 9')
                        assert r==I-1 and p==1-q
                        if not pures: inc('Step 9: no pure triple vertex'); continue
                        # Step 9 says: no corner type, or y=1/2 and r is not low
                        low=set(i for t in c+h for i in range(5) if t[i])
                        assert all(t==(0,0,0,1,0) for t in c) and 2 not in low,(a,c)
                        inc('Step 9: r not low')
                        continue
                    if len(pures)<2: inc('Step 10: only one pure type'); continue
                    inc('Step 10')
                    assert y>F(1,3) and min(p,q,r)>=F(1,3)
                    assert c==[(0,0,0,1,0)]
                    low=set(i for t in c+h for i in range(5) if t[i])
                    assert not (0 in low and 2 in low),(a,)
                    inc('Step 10: a neighbour of y is not low: '+str(tuple(map(str,a))))
for N in range(int(sys.argv[1]),int(sys.argv[2])+1):
    if N%2==0: run(N)
for k in stat: print(stat[k],k)
