# Reflex corner (interior angle 270 degrees) of a region: region = {x>=0 or y>=0} near the corner; rings 0 and 1 have separate tracks and lanes.
L=12
reg=lambda p:p[0]>=0 or p[1]>=0
nb=lambda p:[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
ring0=[(0,-j) for j in range(L,0,-1)]+[(0,0)]+[(-i,0) for i in range(1,L+1)]
ring1=[(1,-j) for j in range(L,0,-1)]+[(1,0),(1,1),(0,1)]+[(-i,1) for i in range(1,L+1)]
isp=lambda c:all(abs(a[0]-b[0])+abs(a[1]-b[1])==1 for a,b in zip(c,c[1:])) and len(set(c))==len(c)
entry=[p for p in ring0 if any(not reg(q) for q in nb(p))]
lane={p:[q for q in nb(p) if q in ring1] for p in entry}
print('ring 0 path',isp(ring0),'ring 1 path',isp(ring1),'disjoint',not set(ring0)&set(ring1),'every entry site has a private lane',all(len(v)==1 for v in lane.values()) and len({v[0] for v in lane.values()})==len(entry), 'corner site is no entry site',(0,0) not in entry)
