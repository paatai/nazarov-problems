# Curated by Paata Ivanisvili
# Test: K = GF(q^6), F = GF(q^2), G = K*/F* cyclic of order N = q^4+q^2+1.
# U = {u + g*u^q : u in GF(q^3)}, 3-dimensional over GF(q) (a Sidon space for suitable g).
# A = image of U in G, B = {[x] : Tr_{K/F} x = 0}.  Popular set P = {g in G : #(A cap gB) = q+1}.
# Checks: #A, #B, R(A), R(B), values of M, #P, R(P).
import sys
from collections import Counter
def factor(n):
    f=set(); d=2
    while d*d<=n:
        while n%d==0: f.add(d); n//=d
        d+=1
    if n>1: f.add(n)
    return f
class GF:
    # GF(p^n) by a primitive polynomial, with log tables; elements are integers in base p
    def __init__(s,p,n):
        s.p,s.n,s.Q=p,n,p**n
        import itertools
        for c in itertools.product(range(p),repeat=n):
            if c[0]==0: continue
            e=[0]*n; e[0]=1; ex=[]; ok=True; seen=0
            v=tuple(e)
            for i in range(s.Q-1):
                ex.append(v)
                top=v[-1]
                v=tuple([(-top*c[0])%p]+[(v[j-1]-top*c[j])%p for j in range(1,n)])
                if v==tuple(e) and i<s.Q-2: ok=False; break
            if ok and v==tuple(e): break
        s.exp=[sum(a*p**i for i,a in enumerate(w)) for w in ex]
        s.log={a:i for i,a in enumerate(s.exp)}
    def add(s,a,b):
        p=s.p; r=0; m=1
        while a or b:
            r+=((a%p+b%p)%p)*m; a//=p; b//=p; m*=p
        return r
    def mul(s,a,b):
        if a==0 or b==0: return 0
        return s.exp[(s.log[a]+s.log[b])%(s.Q-1)]
    def pw(s,a,k):
        if a==0: return 0
        return s.exp[(s.log[a]*k)%(s.Q-1)]
def R(S,N):
    c=Counter((a-b)%N for a in S for b in S if a!=b)
    return max(c.values())
def run(p,e):
    q=p**e; K=GF(p,6*e); Qm=q**6-1; N=q**4+q**2+1
    cub=[0]+[K.exp[i*(Qm//(q**3-1))] for i in range(q**3-1)]   # GF(q^3)
    tr=lambda x: K.add(K.add(x,K.pw(x,q**2)),K.pw(x,q**4))
    B=sorted({K.log[x]%N for x in range(1,K.Q) if tr(x)==0})
    out=[]
    for i in range(1,Qm):
        g=K.exp[i]
        if g in cub: continue
        # norm condition: c = g*g^(q^3) in GF(q^3), c not a (q-1)-th power, i.e. norm of c to GF(q) is not 1
        c=K.mul(g,K.pw(g,q**3)); nc=K.mul(c,K.mul(K.pw(c,q),K.pw(c,q*q)))
        good = nc!=1
        U=[K.add(u,K.mul(g,K.pw(u,q))) for u in cub if u]
        A=sorted({K.log[x]%N for x in U})
        M=Counter((a-b)%N for a in A for b in B)
        P=[k for k in M if M[k]==q+1]
        out.append((good,len(A),R(A,N),sorted(set(M.values())),len(P),R(P,N) if len(P)>1 else 0))
        if len(out)>=int(sys.argv[3]) : break
    return q,N,len(B),R(B,N),Counter(map(str,out))
q,N,b,rb,out=run(int(sys.argv[1]),int(sys.argv[2]))
print('q',q,'N',N,'#B',b,'R(B)',rb,'q^2+q+1 =',q*q+q+1)
for k,v in sorted(out.items(),key=lambda t:-t[1])[:12]: print(v,k,' [norm condition, #A, R(A), values of M, #P, R(P)]')
