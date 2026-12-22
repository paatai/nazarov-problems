# Curated by Paata Ivanisvili
"""Paper audit 2: the four sets of angles at the end of Case 2(ii) in the proof of Proposition 4.1: vertex types and the vectors w; and the types of
vertices that are used in Sections 5, 6, 8, 9 and 10 (all multisets of the angles with the sums 60, 180, 360)."""
import itertools
def types(a, t):
    if len(a) == 1: return [(t//a[0],)] if t % a[0] == 0 else []
    return [(m,)+r for m in range(t//a[0]+1) for r in types(a[1:], t-m*a[0])]
L0 = {(0,0,2,1),(0,1,0,2),(1,0,3,0),(1,1,1,1),(2,1,2,0),(2,2,0,1),(3,2,1,0),(4,3,0,0),(12,0,0,0)}
L1 = {(0,0,2,1),(0,4,1,0),(0,5,0,0),(1,1,1,1),(1,5,0,0),(2,2,0,1),(12,0,0,0),(18,0,0,0)}
seen = set()
for al, w in [((30,80,110,140),(3,-4,-1,2)), ((30,66,96,168),(1,0,1,-2)), ((30,72,102,156),(1,0,1,-2)), ((20,72,92,176),(1,0,1,-2))]:
    assert sum(al) == 360 and sum(w) == 0; C, H, F = types(al, 60), types(al, 180), types(al, 360)
    assert C and all(m[1:] == (0,0,0) for m in C+H)
    assert all(sum(x*y for x, y in zip(w, m)) >= 0 for m in H+F) and all(sum(x*y for x, y in zip(w, m)) > 0 for m in C)
    if al[1] == 80: assert set(F) == L0
    else: assert set(F) <= L1; seen |= set(F)
    print("  ", al, "ok; full types:", F)
assert seen == L1
def show(al, sums=(60, 180), only=None):
    al = tuple(sorted(set(al)))
    for s in sums:
        r = [sorted(sum(([a]*m for a, m in zip(al, t)), [])) for t in types(al, s)]
        if only and s == 360: r = [x for x in r if any(o in x for o in only)]
        print("  ", al, s, r)
print("types used in the text")
show((60,90,105,135,150)); show((60,90,120,150), (60,180)); show((30,90,120,135,165), (60,180)); show((30,90,120,135,165), (360,), (135,165))
show((60,90,150)); show((60,40,160,100)); show((60,80,120,100)); show((60,30,150,120)); show((30,90,120)); show((20,80,120,140), (60,)); show((15,90,120,135), (60,)); show((30,45,120,165), (60,)); show((60,90,120))
