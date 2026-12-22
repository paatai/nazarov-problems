# Statement F: exhaustive check. o=(0,0). Relevant sites: the 4 neighbours, the 4 diagonal sites, the 4 sites at distance 2 on the axes.
# Unknown: which of them are in s, and which of the 12 edges {neighbour of o, diagonal/axis site} are steps of s (o is not in s).
import itertools
nb=[(0,1),(1,0),(0,-1),(-1,0)]; dg=[(1,1),(1,-1),(-1,-1),(-1,1)]; ax=[(0,2),(2,0),(0,-2),(-2,0)]
adj=lambda a,b:abs(a[0]-b[0])+abs(a[1]-b[1])==1
edges=[(a,b) for a in nb for b in dg+ax if adj(a,b)]
assert len(edges)==12
bad=0; tot=0; full=0
for mem in itertools.product([0,1],repeat=4):          # which neighbours of o are in s
    ins={nb[i] for i in range(4) if mem[i]}
    if not ins: continue
    for lk in itertools.product([0,1],repeat=12):
        L=[edges[i] for i in range(12) if lk[i]]
        if any(a not in ins for a,b in L): continue
        deg={a:0 for a in nb}; dd={b:0 for b in dg+ax}
        for a,b in L: deg[a]+=1; dd[b]+=1
        if any(deg[a]!=2 for a in ins) or any(v>2 for v in dd.values()): continue   # neighbours in s are not end sites
        # no free turn with y*=o: no diagonal site joined to both of its common neighbours with o
        if any(sum(1 for a,b in L if b==d)==2 for d in dg): continue
        # no bump whose square contains o: step (a,d), a neighbour, d diagonal, e=-a direction: free sites o and d-a
        if any(b in dg and ((b[0]-a[0],b[1]-a[1]) not in ins) for a,b in L): continue
        tot+=1
        if len(ins)<4: bad+=1
        else: full+=1
print('local states without bump and free turn:',tot,'; with all four neighbours in s:',full,'; counterexamples:',bad)
