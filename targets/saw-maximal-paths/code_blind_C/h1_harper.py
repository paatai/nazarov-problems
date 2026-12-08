# max over families A in {0,1}^c (c<=4, exhaustive) of sum_x k_A(x), per N, versus 2*sum_{i<N} popcount(i)
import itertools
C=4; NP=1<<C
def packing(diffs):
    diffs=sorted(set(diffs)); best=0
    def rec(i,used,cnt):
        nonlocal best
        best=max(best,cnt)
        for j in range(i,len(diffs)):
            if diffs[j]&used==0: rec(j+1,used|diffs[j],cnt+1)
    rec(0,0,0); return best
best={}
for mask in range(1,1<<NP):
    A=[x for x in range(NP) if mask>>x&1]
    s=sum(packing([x^y for y in A if y!=x]) for x in A)
    best[len(A)]=max(best.get(len(A),0),s)
for N in sorted(best):
    harper=2*sum(bin(i).count('1') for i in range(N))
    print(f"N={N:2d}: max sum k = {best[N]:3d}   Harper 2*sum_(i<N) s(i) = {harper:3d}   {'equal' if best[N]==harper else 'DIFFERENT'}")
