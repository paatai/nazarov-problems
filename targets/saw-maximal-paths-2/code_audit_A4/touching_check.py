# Lemma 5.1 of constructor_A_part4.md: complete finite check of the lattice geometry in the range in which the lemma is used (100 <= rho < 101) and beyond (rho < 160).
# y = 0, xi = (a,b), a >= b >= 0.  "Free" = Euclidean distance < rho from xi.  Nothing is assumed about s except: no free site is in s, y is in s, and the sites within distance 3 of y
# are not ends of s.  For every (a,b) the script verifies, with integers only:
#  (A) all sites of lambda_1 and (if a-b <= 1) of lambda_2 are free, they are lattice paths from c to xi, and their only neighbours that are not free are: y and y' at c_1; y and y'' at c_2;
#  (B) if a-b <= 1: the two free sites next to y, next to y' and next to y'' leave exactly the neighbours on s that are named in case (3), so y'', -e1, y, -e2, y' are successive.
# These two facts are the whole proof; the case distinction (y' in s or not, y'' in s or not) is then complete.
def lam1(a,b): return [(k,0) for k in range(1,a+1)]+[(a,l) for l in range(1,b+1)]
def lam2(a,b): return [(0,k) for k in range(1,b+1)]+[(l,b) for l in range(1,a+1)]
nb=lambda z:[(z[0]+1,z[1]),(z[0]-1,z[1]),(z[0],z[1]+1),(z[0],z[1]-1)]
cnt=[0,0,0]; used=0; small=[]
def check(a,b):
    r2=a*a+b*b; free=lambda z:(z[0]-a)**2+(z[1]-b)**2<r2
    def path(L,c,other):
        if L[0]!=c or L[-1]!=(a,b): return False
        if any(abs(u[0]-v[0])+abs(u[1]-v[1])!=1 for u,v in zip(L,L[1:])) or not all(map(free,L)): return False
        for z in L:
            bad=[w for w in nb(z) if not free(w)]
            if z==c:
                if not set(bad)<= {(0,0),other}: return False
            elif bad: return False
        return True
    if not path(lam1(a,b),(1,0),(1,-1)): return False
    yp_free=free((1,-1))
    if a-b>=2: return yp_free
    if not path(lam2(a,b),(0,1),(-1,1)): return False
    P=[w for w in nb((0,0)) if not free(w)]; A=[w for w in nb((1,-1)) if not free(w)]; B=[w for w in nb((-1,1)) if not free(w)]
    return set(P)=={(-1,0),(0,-1)} and set(A)<={(0,-1),(1,-2)} and set(B)<={(-1,0),(-2,1)}
for a in range(1,161):
    for b in range(0,a+1):
        r2=a*a+b*b
        if r2>=160*160: continue
        ok=check(a,b)
        if r2>=100*100:
            assert ok,(a,b); cnt[min(a-b,2)]+=1; used+= r2<101*101
        elif not ok: small.append((a,b))
print('100 <= rho < 160: %d positions of xi with a >= b >= 0 (a-b = 0: %d, 1: %d, >= 2: %d), all correct; %d of them have rho < 101'%(sum(cnt),*cnt,used))
print('rho < 100: the argument fails only for (a,b) in',small)
