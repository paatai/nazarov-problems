# Curated by Paata Ivanisvili
# Random search for R5: slope of log(1/delta) in c = pi t |S||Sigma|, compared with interval/interval (limit value 1).
import random, math, sys, time
from delta import slope
random.seed(int(sys.argv[1])); T=float(sys.argv[2]); c1,c2=10.0,16.0
ref=slope([(0,1)],[(0,1)],c1,c2,prec=200)[0]; print('reference interval/interval',ref,flush=True)
def lu(a,b): return math.exp(random.uniform(math.log(a),math.log(b)))
def sats(room):                                  # satellites in (0,room) as distances from the end point
    r=[]; x=0
    for _ in range(random.choice([0,1,1,2])):
        g=lu(.003,.25)*room/ .34; l=lu(.02,.3)*room/.34
        if x+g+l<room: r.append((x+g,x+g+l)); x+=g+l
    return r
best=[]; t0=time.time(); k=0
while time.time()-t0<T:
    typ=random.choice(['both','one'])
    if typ=='both':
        R=sats(1/3); L=sats(1/3)
        if not R and not L: continue
        S=[(-b,-a) for a,b in reversed(L)]+[(0.0,1.0)]+[(1+a,1+b) for a,b in R]
    else:
        g=lu(.005,.4); l=lu(.02,.45)
        if g+l>.5: continue
        S=[(0.0,1.0),(1+g,1+g+l)]
    N=random.choice([2,2,3]); Sig=[]; x=0
    for _ in range(N):
        l=lu(.1,1); Sig.append((x,x+l)); x+=l+lu(.01,1.5)
    m=sum(b-a for a,b in Sig); Sig=[(a/m,b/m) for a,b in Sig]
    s=slope(S,Sig,c1,c2,prec=200)[0]; k+=1
    best.append((s/ref,typ,S,Sig)); best.sort(key=lambda z:-z[0]); best=best[:8]
    if best[0][2] is S or k%20==0: print(k,'max ratio %.5f'%best[0][0],best[0][1],[(round(a,3),round(b,3)) for a,b in best[0][2]],[(round(a,3),round(b,3)) for a,b in best[0][3]],flush=True)
print('done',k)
for b in best: print('%.5f'%b[0],b[1],[(round(p,3),round(q,3)) for p,q in b[2]],[(round(p,3),round(q,3)) for p,q in b[3]])
