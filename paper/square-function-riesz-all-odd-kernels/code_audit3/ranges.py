# Curated by Paata Ivanisvili
"""Paper audit 3: the range of Theorem 1.2, recomputed as exact unions of intervals (rational end points, open or closed), for ALL real s.
Input: the eight pairs (s1,60) of Proposition 4.2 and the pairs (14,d'), d'>=15, of Proposition 4.4.  Closure under the rules
 (R1) (s,d) -> (d-s,d) for s<d-1;  (R2) (s,d') -> (s,d) for s<d<d';  (R3) (s',d') -> (s'-j,d), d<d', 1<=j<=d'-d real, 1<s'-j<d.
An interval is ((x,o),(y,p)): from x to y, o=0 closed / 1 open at x, p=0 closed / -1 open at y; so end points are compared as pairs (value, infinitesimal shift)."""
from fractions import Fraction as Fr
def norm(L):
    L=sorted(i for i in L if i[0]<=i[1]); out=[]
    for a,b in L:
        if out and (a<=out[-1][1] or (a[0]==out[-1][1][0] and a[1]-out[-1][1][1]<=1)): out[-1]=(out[-1][0],max(out[-1][1],b))      # overlapping or adjacent without a missing point
        else: out.append((a,b))
    return out
def cut(L,d,hi=0): return norm([(max(a,(Fr(1),1)),min(b,(Fr(d-hi),-1))) for a,b in L])                # intersection with (1,d-hi)
def dual(L,d): return [((d-b[0],-b[1]),(d-a[0],-a[1])) for a,b in cut(L,d,1)]
def closure(base,D):                                                                                      # base: dict d -> list of intervals, for d<=D
    A={d:norm(base.get(d,[])) for d in range(2,D+1)}
    while True:
        new={}
        for d in range(2,D+1):
            L=list(A[d])+dual(A[d],d)
            for e in range(d+1,D+1):
                k=e-d
                for a,b in A[e]: L.append((a,b)); L.append(((a[0]-k,a[1]),(b[0]-1,b[1])))
            new[d]=cut(norm(L),d)
        if new==A: return A
        A=new
pt=lambda x:((Fr(x),0),(Fr(x),0)); has=lambda L,x: any(a<=(Fr(x),0)<=b for a,b in L)
show=lambda L: ' u '.join(('[' if a[1]==0 else '(')+str(a[0])+','+str(b[0])+(']' if b[1]==0 else ')') if a[0]!=b[0] else '{'+str(a[0])+'}' for a,b in L)
D=100; base={d:[pt(14)] for d in range(15,D+1)}; A14=closure(base,D)
for d in range(2,D-18+1):                                                                                 # part (a): everything with min(s,d-s)<=14
    want=norm([((Fr(1),1),(min(Fr(14),Fr(d)),0 if d>14 else -1)),((max(Fr(1),Fr(d-14)),0 if d-14>1 else 1),(Fr(d),-1))]); L=A14[d]
    assert all(any(p[0]<=w[0] and w[1]<=p[1] for p in L) for w in want),d
print(f'(a) min(s,d-s)<=14: all real s, checked for d<={D-18}; from the order 14 alone nothing else for d>=30:',all(A14[d]==norm([((Fr(1),1),(Fr(14),0)),((Fr(d-14),0),(Fr(d),-1))]) for d in range(30,D-18+1)))
for s in (15,17,19,21,23,25,27,31): base[60]=base[60]+[pt(s)]
A=closure(base,D); full=[d for d in range(2,D-17) if A[d]==[((Fr(1),1),(Fr(d),-1))]]; print('(b) all real s in (1,d): d in',f'{full[0]},...,{full[-1]}' if full==list(range(full[0],full[-1]+1)) else full); assert full==list(range(2,59))
ints=[d for d in range(3,D-17) if all(has(A[d],n) for n in range(2,d))]; print('(c) all integers: d in',f'{ints[0]},...,{ints[-1]}'); assert ints==list(range(3,60))
assert all(has(A[60],n) for n in range(3,60,2)); miss=[n for n in range(2,60) if not has(A[60],n)]; print('(d) d=60: all odd integers; integers that are not covered:',miss); assert miss==list(range(16,45,2))
print('d=59, covered s:',show(A[59])); print('d=60, covered s:',show(A[60])); print('d=61, covered s:',show(A[61]))
# without the duality for regular kernels in dimension 58 (only the interval argument with (R3)): what is missing
B={60:[pt(m) for m in range(15,46,2)]}; L=cut(norm([((a[0]-2,a[1]),(b[0]-1,b[1])) for a,b in B[60]]+[((Fr(1),1),(Fr(14),0)),((Fr(44),0),(Fr(58),-1))]),58); print('d=58, from (a) and (R3) alone:',show(L)); gap=[x for x in (Fr(i,8) for i in range(9,464)) if not has(L,x)]; assert all(has(L,58-x) for x in gap); print('   each missing s has 58-s covered:',True)
# the pair of the example in REVISIONS.md: (31,60)->(29,60)->(27.5,58)->(30.5,58)
assert has(A[58],Fr(61,2)) and has(L,Fr(55,2)) and not has(L,Fr(61,2)); print('ALL CHECKS PASSED')
