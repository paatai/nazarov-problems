# Curated by Paata Ivanisvili
# Exact check of the chain construction in supplement_A.md, Proposition 7 (one random set A_n; the relations and the telescoping sum are verified in integers, the rank over Q).
import random
from fractions import Fraction
random.seed(7)
n=20000; p=0.7; N=int(n**p)
A=set(random.sample(range(1,n+1),N))
pairs={}
taus=[t for t in A if t+1 in A and t+1<=n//2]
tau=taus[0]; right=sorted(a for a in A if a>n//2)
k=6; xs=random.sample(right,k)
used={tau,tau+1,*xs}
rels=[]  # each relation: dict element->coef
def addv(d,e,c): d[e]=d.get(e,0)+c
def rel(y1,t1,y0,t0,eps):
    d={}
    addv(d,y1,1); addv(d,t1,-1); addv(d,y0,-2); addv(d,t0,2); addv(d,tau+1,-eps); addv(d,tau,eps)
    return {a:c for a,c in d.items() if c}
combos=[]
for x in xs:
    m=x-tau; J=m.bit_length()-1; D=[m>>(J-j) for j in range(J+1)]
    chain=[(tau,tau+1)]
    for j in range(1,J):
        for t in A:
            y=t+D[j]
            if y in A and t not in used and y not in used: break
        else: raise SystemExit('no pair for D=%d'%D[j])
        used|={t,y}; chain.append((t,y))
    chain.append((tau,x))
    comb={}
    for j in range(J):
        eps=D[j+1]-2*D[j]; assert eps in (0,1)
        r=rel(chain[j+1][1],chain[j+1][0],chain[j][1],chain[j][0],eps)
        assert sum(a*c for a,c in r.items())==0
        assert sum(abs(c) for c in r.values())<=8
        rels.append(r)
        for a,c in r.items(): addv(comb,a,c*2**(J-1-j))
    comb={a:c for a,c in comb.items() if c}
    target={}; addv(target,x,1); addv(target,tau,-1); addv(target,tau+1,-m); addv(target,tau,m)
    target={a:c for a,c in target.items() if c}
    assert comb==target,(comb,target)
    combos.append(comb)
S=sorted(used); X=[tau,tau+1]+xs
print('n',n,'N',N,'|S|',len(S),'bound',(k+2)*(2*__import__("math").log2(n)+1),'|X|',len(X))
# rank of the span of the constructed relations restricted (dimension of span ∩ Q^X >= k)
import itertools
idx={a:i for i,a in enumerate(S)}
def rank(rows):
    M=[[Fraction(x) for x in r] for r in rows]; r=0
    for c in range(len(M[0])):
        piv=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; pv=M[r][c]; M[r]=[v/pv for v in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
vecs=[[c.get(a,0) for a in S] for c in combos]
rk=rank(vecs); print('independent derived relations on X:',rk,'-> r_8^S(X) <=',len(X)-rk)
