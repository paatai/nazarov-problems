# Print a few c=4 families where no coordinate e has L_e <= N h(a_e/N), with their k-values.
import itertools, math
C=4; NP=1<<C
def packing(diffs):
    best=0
    diffs=sorted(set(diffs))
    def rec(i,used,cnt):
        nonlocal best
        best=max(best,cnt)
        for j in range(i,len(diffs)):
            if diffs[j]&used==0: rec(j+1,used|diffs[j],cnt+1)
    rec(0,0,0); return best
def k_of(A,x,restrict=None):
    return packing([x^y for y in A if y!=x and (restrict is None or restrict(y))])
def hN(a,N):
    if a in (0,N): return 0.0
    p=a/N; return -N*(p*math.log2(p)+(1-p)*math.log2(1-p))
found=0
for mask in range(1,1<<NP):
    A=[x for x in range(NP) if mask>>x&1]
    N=len(A)
    if N<2: continue
    k={x:k_of(A,x) for x in A}
    good=False
    for e in range(C):
        a=sum(1 for x in A if x>>e&1)
        if a in (0,N): continue
        L=sum(1 for x in A if k_of(A,x,lambda y,x=x:((y>>e)&1)==((x>>e)&1))<k[x])
        if L<=hN(a,N)+1e-9: good=True;break
    if not good:
        found+=1
        if found<=4:
            print("A=",[format(x,'04b') for x in A],"k=",[k[x] for x in A],"sum k=",sum(k.values()),"N log2 N=%.3f"%(N*math.log2(N)))
print("bad families:",found)
