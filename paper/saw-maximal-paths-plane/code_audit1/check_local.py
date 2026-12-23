# Curated by Paata Ivanisvili
# Independent check of the geometry in the proof of local uniqueness (text of 13:33 PT, Lemma 11.1). Evidence only.
import itertools
def inF(a,b): return a>=0 and b>=0 and a-2<=2*b and b<=2*a+1
# Step 1: F is connected, and the inequalities for G=2kF+[-k,k]^2 (first two coordinates)
N=60; F={(a,b) for a in range(N) for b in range(2*N+2) if inF(a,b)}
st=[(0,0)]; seen={(0,0)}
while st:
    a,b=st.pop()
    for c in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
        if c in F and c not in seen: seen.add(c); st.append(c)
assert seen==F
for k in (1,2,3):
    for (f,g) in F:
        for u in (-k,k):
            for v in (-k,k):
                x,y=2*k*f+u,2*k*g+v
                assert x>=-k and y>=-k and x-10*k<=2*y and y<=2*x+5*k
print("Step 1: F connected, inequalities for G hold")
# Step 2: positions of the ends, and x1+x2 on the two other paths, for all sites of the wedges in the square
for k in (1,2,3):
    for a in (40*k,41*k+1,90*k):
        G=[(x,y) for x in range(-k,2*a+k+2) for y in range(-k,2*a+k+2) if x-10*k<=2*y and y<=2*x+5*k]
        up=[x for x,y in G if y==2*a and x<=2*a]; ri=[y for x,y in G if x==2*a and y<=2*a]
        g1=[(a-x,a+y) for x,y in G if a-x>=-k and a+y<=2*a]; g2=[(a+x,a-y) for x,y in G if a+x<=2*a and a-y>=-k]
        L=[y for x,y in g1 if x==-k]; U=[x for x,y in g1 if y==2*a]; D=[x for x,y in g2 if y==-k]; Rr=[y for x,y in g2 if x==2*a]
        s=min(x+y for x,y in g1+g2)
        assert min(up)>=a-3*k and min(ri)>=a-5*k and min(L)>=1.5*a-5*k and max(U)<=a/2+3*k and min(D)>=1.5*a-5*k and max(Rr)<=a/2+5*k and s>=1.5*a-6*k
        assert max(U)<min(up) and max(Rr)<min(ri) and s>0
        assert all(-k<=x<=2*a and -k<=y<=2*a for x,y in g1+g2)
print("Step 2: ends in the claimed order on the boundary, x1+x2>=3a/2-6k on the two other paths")
# Step 3: number of moves in a face of the shell, d=3 and d=4; every Q_a must lie in the face
def move(x,i,j,si,sj,a,k,m,cnt):
    lo=[c-k for c in x]; hi=[c+k for c in x]
    for q,s in ((i,si),(j,sj)): lo[q],hi[q]=(x[q]-k,x[q]+2*a) if s>0 else (x[q]-2*a,x[q]+k)
    assert all(-m<=l and h<=m for l,h in zip(lo,hi)), (x,i,j,a)
    y=list(x); y[i]+=si*a; y[j]+=sj*a; cnt[0]+=1; return tuple(y)
def centre(x,k,m,cnt):
    a=m//8; n=len(x); x=tuple(max(-(m-k),min(m-k,c)) for c in x)
    while max(map(abs,x))>a:
        i=max(range(n),key=lambda q:abs(x[q])); j=(i+1)%n
        x=move(x,i,j,-1 if x[i]>0 else 1,-1 if x[j]>0 else 1,a,k,m,cnt)
    return x
import random; random.seed(1); worst=0
for n in (2,3):
    for k in (1,3):
        for m in (40*k,97*k,1000*k):
            for _ in range(3000):
                x,y=[tuple(random.choice((-m,m,0,random.randint(-m,m))) for _ in range(n)) for _ in "ab"]
                cnt=[0]; x=centre(x,k,m,cnt); y=centre(y,k,m,cnt)
                for i in range(n):
                    j=(i+1)%n; df=y[i]-x[i]; a=abs(df)//2; s=1 if df>0 else -1
                    if a: x=move(x,i,j,s,1,a,k,m,cnt); x=move(x,i,j,s,-1,a,k,m,cnt)
                    assert abs(y[i]-x[i])<=1; x=tuple(y[q] if q==i else x[q] for q in range(n))
                assert x==y; worst=max(worst,cnt[0])
print("Step 3: all sets Q_a lie in the face; largest number of diagonal moves",worst)
