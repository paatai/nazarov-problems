# Curated by Paata Ivanisvili
# Part III, Theorem 10: S'' from S_h n V. Three procedures: (A) enlarge cut pieces INTO V, then fill gaps < h^2; (B) fill first, then enlarge into V; (C) enlarge inside the own component of S_h (any order).
# Checked: lengths >= h, gaps >= h^2, S'' contains S_h n V, added measure <= 6h.
from fractions import Fraction as F
import random
def union(I):
    I=sorted(I); o=[list(I[0])]
    for a,b in I[1:]:
        if a<=o[-1][1]: o[-1][1]=max(o[-1][1],b)
        else: o.append([a,b])
    return [tuple(x) for x in o]
def fill(I,g):
    o=[list(I[0])]
    for a,b in I[1:]:
        if a-o[-1][1]<g: o[-1][1]=b
        else: o.append([a,b])
    return [tuple(x) for x in o]
def cut(C,V): return [(max(a,V[0]),min(b,V[1])) for a,b in C if min(b,V[1])>max(a,V[0])]
def into(P,V,h): return union([(a,b) if b-a>=h else ((a,a+h) if a==V[0] else (b-h,b)) for a,b in P])
def own(P,V,C,h):
    o=[]
    for a,b in P:
        if b-a<h:
            A,B=[c for c in C if c[0]<=a and b<=c[1]][0]; (a,b)=(max(A,b-h),b) if a==V[0] else (a,min(B,a+h))
            if b-a<h: a,b=(A,A+h) if A+h>=b else (a,b)
        o.append((a,b))
    return union(o)
def ok(X,h): return all(b-a>=h for a,b in X), all(c-b>=h*h for (a,b),(c,d) in zip(X[:-1],X[1:]))
m=lambda X:sum(b-a for a,b in X)
h=F(1,10); C=[(F(-1),F(3,100)),(F(1,10)+F(1,200),F(1,2))]; V=(F(0),F(1)); P=cut(C,V)
print('example h=1/10, S_h=',[(float(a),float(b)) for a,b in C],'V=[0,1]')
for nm,X in (('A enlarge into V, then fill',fill(into(P,V,h),h*h)),('B fill, then enlarge into V',into(fill(P,h*h),V,h)),('C inside the own component, then fill',fill(own(P,V,C,h),h*h)),('C fill, then inside the own component',own(fill(P,h*h),V,C,h))): print('  ',nm,[(float(a),float(b)) for a,b in X],'lengths>=h, gaps>=h^2:',ok(X,h))
random.seed(1); bad={k:0 for k in 'ABCD'}; add=0; sub=0;n=0; diffCD=0
for _ in range(20000):
    h=F(1,random.choice([10,20,40])); C=[];x=F(0)
    for _ in range(random.randint(1,6)):
        l=h+F(random.randint(0,300),100)*h*random.choice([F(0),F(1,10),F(1)]); C.append((x,x+l)); x+=l+random.choice([h*h*F(random.randint(1,300),100),h*F(random.randint(1,300),100)])
    if m(C)>2: continue
    lo=F(random.randint(-20,1000),1000)*x; hi=lo+h*F(random.randint(1,2000),100); V=(lo,hi); P=cut(C,V)
    if not P: continue
    n+=1; A=fill(into(P,V,h),h*h); B=into(fill(P,h*h),V,h); X=fill(own(P,V,C,h),h*h); D=own(fill(P,h*h),V,C,h) if all(any(c[0]<=a and b<=c[1] for c in C) or b-a>=h for a,b in fill(P,h*h)) else X
    for k,Y in zip('ABCD',(A,B,X,D)): bad[k]+= not all(ok(Y,h))
    diffCD+= X!=D
    for Y in (A,X): add=max(add,float((m(Y)-m(P))/h)); sub+= any(not any(c<=a and b<=d for c,d in Y) for a,b in P)
print(n,'random cases; violations: A',bad['A'],' B',bad['B'],' C(enlarge,fill)',bad['C'],' C(fill,enlarge)',bad['D'],'; C order matters in',diffCD,'cases; max added measure/h = %.2f'%add,'; S_h n V not contained:',sub)
