# Curated by Paata Ivanisvili
# End-to-end check of Sections 5-8 on one Ginibre sample at CONSTANT scale R (R plays the role of the random scale):
# greedy net with random labels, good radii, owners, exchange by g, matching; reports bijection on interior blocks and max |xi|.
import numpy as np
rng=np.random.default_rng(7)
N=1600; s=np.sqrt(np.pi); K=9
A=(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))/np.sqrt(2)
a=np.linalg.eigvals(A)
def I(v1,v2):
    return (np.angle((v2-a)/(v1-a)).sum()-(np.conj((v1+v2)/2)*(v2-v1)).imag)/(2*np.pi)
ver=lambda i,j: s*(i+0.5+1j*(j+0.5))
h={}; v=rng.random()
for i in range(-K-1,K+1):
    if i>-K-1: v+=I(ver(i-1,-K-1),ver(i,-K-1))
    u=v
    for j in range(-K-1,K+1):
        if j>-K-1: u+=I(ver(i,j-1),ver(i,j))
        h[i,j]=u%1.0
cells=[(i,j) for i in range(-K,K+1) for j in range(-K,K+1)]
g={}
for (i,j) in cells:
    cs=[(i-1,j-1),(i,j-1),(i,j),(i-1,j)]; nb=[(i,j-1),(i+1,j),(i,j+1),(i-1,j)]
    for q in range(4):
        c1,c2=cs[q],cs[(q+1)%4]
        x=I(ver(*c1),ver(*c2))-h[c2]+h[c1]; assert abs(x-round(x))<1e-9
        g[(i,j),nb[q]]=round(x)
pts={c:[] for c in cells}
for z in a:
    c=(int(np.floor(z.real/s+0.5)),int(np.floor(z.imag/s+0.5)))
    if c in pts: pts[c].append(z)
for c in cells: assert sum(g[c,m] for m in [(c[0],c[1]-1),(c[0]+1,c[1]),(c[0],c[1]+1),(c[0]-1,c[1])])==len(pts[c])-1
for R in [3.0*s,4.0*s,5.0*s]:
    pos={c:s*(c[0]+1j*c[1]) for c in cells}
    tau={c:rng.random() for c in cells}
    net=[]
    for c in sorted(cells,key=lambda c:tau[c]):
        if all(abs(pos[c]-pos[d])>R/2 for d in net): net.append(c)
    def W(S): 
        S=set(S); return sum(abs(g[c,m]) for c in S for m in [(c[0],c[1]-1),(c[0]+1,c[1]),(c[0],c[1]+1),(c[0]-1,c[1])] if m not in S)
    def best(c,lo,hi):
        rad=sorted({lo}|{abs(pos[c]-pos[d]) for d in cells if lo<=abs(pos[c]-pos[d])<=hi})
        return min(((W([d for d in cells if abs(pos[c]-pos[d])<=r]),r) for r in rad))[1]
    owner={}
    info={c:(best(c,R/8,R/4),best(c,R/2,R)) for c in net}   # A-radius R/2..R here because the net is R/2-dense at constant scale
    for d in cells:
        o=[c for c in net if abs(pos[c]-pos[d])<=info[c][0]]
        assert len(o)<=1
        if not o: o=sorted([c for c in net if abs(pos[c]-pos[d])<=info[c][1]],key=lambda c:tau[c])
        owner[d]=o[0]
    blocks={c:[d for d in cells if owner[d]==c] for c in net}
    inner=[c for c in net if all(max(abs(d[0]),abs(d[1]))<K for d in blocks[c])]
    Gf={}
    for (x,y),val in g.items():
        if x in owner and y in owner and owner[x]!=owner[y]: Gf[owner[x],owner[y]]=Gf.get((owner[x],owner[y]),0)+val
    hold={c:[] for c in net}; ok=0
    for c in net:
        z=sorted([p for d in blocks[c] for p in pts[d]],key=lambda p:(p.real,p.imag))
        ex=[(tau[c2],c2,v) for (c1,c2),v in Gf.items() if c1==c and v>0]
        if c in inner: ok+=sum(e[2] for e in ex)<=len(z)
        k=0
        for _,c2,v in sorted(ex): hold[c2]+=z[k:k+v]; k+=v
        hold[c]+=z[k:]
    good=[c for c in inner if all((c2 in inner) or Gf.get((c2,c),0)<=0 for c2 in net)]
    bal=all(len(hold[c])==len(blocks[c]) for c in good)
    xi=[]
    for c in good:
        for d,p in zip(sorted(blocks[c]),sorted(hold[c],key=lambda p:(p.real,p.imag))): xi.append(abs(p-pos[d]))
    print('R/s=%.0f blocks %d inner %d, export<=points in %d of %d inner blocks, balanced after exchange: %s, points matched %d, max|xi|=%.2f, mean %.2f'%(R/s,len(net),len(inner),ok,len(inner),bal,len(xi),max(xi) if xi else 0,np.mean(xi) if xi else 0))
