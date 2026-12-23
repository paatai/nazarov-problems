# Explicit example for fix F1 (Lemma 6.1, Step 3): with the rule of the text ("a straight piece of 12 sites that belongs to an edge of the tree and has distance >= 20 from u and u'") the room D
# can contain sites of the connecting path lambda.  s is a hairpin with its tip at y = (0,0): s = ...,(-2,0),(-1,0),(0,0),(0,-1),(-1,-1),(-2,-1),...  xi = (80,60), rho = 100.
from math import isqrt
Lh=400; S=[(-k,0) for k in range(Lh,-1,-1)]+[(-k,-1) for k in range(0,Lh+1)]; idx={z:i for i,z in enumerate(S)}
def d2s(z): return min((z[0]-x)**2+(z[1]-y)**2 for x,y in ((-max(0,min(Lh,-z[0])),0),(-max(0,min(Lh,-z[0])),-1)))
inF=lambda z:d2s(z)>=10000
nb=lambda z:[(z[0]+1,z[1]),(z[0]-1,z[1]),(z[0],z[1]+1),(z[0],z[1]-1)]
dX=[(x,y) for x in range(-20,103) for y in range(-20,103) if inF((x,y)) and any(not inF(w) for w in nb((x,y)))]
xi=(80,60); assert xi in dX and d2s(xi)==10000 and [z for z in S if (z[0]-80)**2+(z[1]-60)**2==10000]==[(0,0)]
lam=[(k,0) for k in range(1,81)]+[(80,l) for l in range(1,61)]
assert all((z[0]-80)**2+(z[1]-60)**2<10000 for z in lam) and [w for z in lam for w in nb(z) if w in idx]==[(0,0)]      # Lemma 5.1: only contact c -> y
ox,oy=17,11                                                       # boxes {20i+ox,...,20i+ox+19} x {20j+oy,...}
box=lambda z:((z[0]-ox)//20,(z[1]-oy)//20)
seq=sorted([z for z in dX if z[1]>=0 and z[0]>=80 and z[1]<=60],key=lambda z:(z[1],-z[0])); assert all(max(abs(a[0]-b[0]),abs(a[1]-b[1]))<=1 for a,b in zip(seq,seq[1:])), 'sequence'
B=[]
for a,b in zip([None]+seq,seq):
    if a and box(a)[0]!=box(b)[0] and box(a)[1]!=box(b)[1]: B.append((box(b)[0],box(a)[1]))
    B.append(box(b))
B=sorted(set(B)); E=[(p,q) for p in B for q in B if p<q and abs(p[0]-q[0])+abs(p[1]-q[1])==1]; print('boxes',B,'common sides',len(E)); assert len(E)==len(B)-1        # the graph is a tree, so the spanning tree is unique
cl,inn=set(),set()
def rect(x0,y0,x1,y1):
    for x in range(x0,x1+1):
        for y in range(y0,y1+1):
            cl.add((x,y)); 
            if x0<x<x1 and y0<y<y1: inn.add((x,y))
o=lambda b:(20*b[0]+ox,20*b[1]+oy)
for b in B: rect(o(b)[0]+5,o(b)[1]+5,o(b)[0]+14,o(b)[1]+14)
for p,q in E: rect(o(p)[0]+5,o(p)[1]+5,o(q)[0]+14,o(q)[1]+14)
G=cl-inn; assert all(sum(w in G for w in nb(z))==2 for z in G)
path=lam+[(81,60)]; u=next(z for z in path if any(w in G for w in nb(z))); print('u =',u,'; Gamma has',len(G),'sites')
bad=[]
for p,q in E:
    if p[0]==q[0]:                                                # vertical tree edge
        for side in (5,14):
            piece=[(o(p)[0]+side,o(p)[1]+14+k) for k in range(12)]; assert all(z in G for z in piece)
            dist=min(max(abs(z[0]-u[0]),abs(z[1]-u[1])) for z in piece)
            for off in range(1,7):
                D={(piece[off+k][0]+w,piece[off+k][1]) for k in range(5) for w in range(-2,3)}
                hit=[z for z in lam if z in D]
                if dist>=20 and hit: bad.append((piece[0],piece[-1],dist,off,len(hit)))
for t in bad: print('piece %s..%s at distance %d from u, five sites from number %d on: D contains %d sites of lambda'%t)
assert bad
