# Curated by Paata Ivanisvili
# Independent exact check of the certificate of Section 3, written from Table 1, (V1)-(V3) and the matrices as printed in main.tex.
# Usage: python3 certificate_check.py [nmax]      (exact arithmetic; a few seconds for nmax = 5; do not use the option -O)
# (1) positive definiteness by exact determinants (Fraction) of all leading minors; Table 2 numbers;
# (2) identity (3.6) by brute force for ALL quadruples of subsets of {1..n}, n<=5, with A+B+C+D=0, not all empty;
# (3) K via Gram form; also the sum-of-squares identity (3.10) for random rational g, n<=4, against the definitions.
import re, itertools, random, sys
from fractions import Fraction as F
import os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'..','main.tex'),encoding='utf-8').read()
# matrices read from the LaTeX source of Section 3.2 (not from the appendix)
sec=src[src.index(r'\noindent The matrices are'):src.index(r'\begin{lemma}\label{lem:posdef}')]
def getmat(name):
    pat=r'G_{\bl{%s}}='%name if len(name)>1 else r'G_{\bl%s}='%name
    i=sec.index(pat)+len(pat); t=sec[i:]
    if t.startswith(r'\frac'):
        t=t[5:]
        def arg(t):
            if t[0]=='{': j=t.index('}'); return t[1:j],t[j+1:]
            return t[0],t[1:]
        a,t=arg(t); b,t=arg(t); c=F(int(a),int(b))
    else: c=None
    if t.startswith(r'\begin{pmatrix}'):
        body=t[len(r'\begin{pmatrix}'):t.index(r'\end{pmatrix}')]
        return [[c*int(x) for x in r.split('&')] for r in body.split(r'\\')]
    if c is not None: return [[c]]
    return [[F(int(re.match(r'\s*(\d+)',t).group(1)))]]
names=["0","1e","1o","2oo","2oe","2ee","3ooo","3ooe","3oee","3eee"]
G={k:getmat(k) for k in names}
def det(M):
    M=[r[:] for r in M]; n=len(M); d=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return F(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            q=M[r][i]/M[i][i]
            for c in range(i,n): M[r][c]-=q*M[i][c]
    return d
dd={"0":48,"1e":48,"1o":288,"2oo":288,"2oe":3,"2ee":6,"3ooo":72,"3ooe":8,"3oee":3,"3eee":1}
for k in names:
    M=G[k]; n=len(M)
    assert all(M[i][j]==M[j][i] for i in range(n) for j in range(n)),k
    mu=[det([[x*dd[k] for x in r[:i]] for r in M[:i]]) for i in range(1,n+1)]
    assert all(x>0 for x in mu)
    piv=[mu[i]/(dd[k]*(mu[i-1] if i else 1)) for i in range(n)]
    print(k,"minors",[str(x) for x in mu],"pivots",[str(x) for x in piv])
def vec(A,B):
    """dictionary (block, index) -> vector, straight from (V1)-(V3); indices: tuples"""
    out={}
    a,b=len(A),len(B)
    if a==0 and b==0: return out
    if a==0 or b==0:
        S=A|B; s=len(S)
        out[("0",())]=(0,s)
        for i in S: out[("1o",(i,))]=(s,0,0,1)
        for i in S:
            for j in S:
                if i!=j: out[("2oo",(i,j))]=(0,0,1)
        return out
    I=A&B; U=A^B; r=len(I)
    ell={i:(b if i in A else a) for i in U}
    side={i:(0 if i in A else 1) for i in U}
    out[("0",())]=(a*b-r,0)
    for i in I: out[("1e",(i,))]=(a*b-1,r-1,len(U))
    for i in U: out[("1o",(i,))]=(a*b,r,ell[i]-r,0)
    for i in U:
        for j in U:
            if i!=j: out[("2oo",(i,j))]=(ell[i],0,0) if side[i]==side[j] else (0,1,0)
        for j in I: out[("2oe",(i,j))]=(1,ell[i])
    for i in I:
        for j in I:
            if i!=j: out[("2ee",(i,j))]=(1,a+b)
    for t in itertools.combinations(sorted(U),3):
        s=[side[x] for x in t]
        if len(set(s))==2:
            nu=[k for k in range(3) if s.count(s[k])==1][0]
            e=[0,0,0]; e[nu]=1; out[("3ooo",t)]=tuple(e)
    for i,j in itertools.combinations(sorted(U),2):
        for k in I: out[("3ooe",(i,j,k))]=(1,0) if side[i]==side[j] else (0,1)
    for i in U:
        for j,k in itertools.combinations(sorted(I),2): out[("3oee",(i,j,k))]=(1,)
    for t in itertools.combinations(sorted(I),3): out[("3eee",t)]=(1,)
    return out
def Kf(x,y):
    s=F(0)
    for key,u in x.items():
        w=y.get(key)
        if w is None: continue
        M=G[key[0]]
        for i,ui in enumerate(u):
            if ui:
                for j,wj in enumerate(w):
                    if wj: s+=ui*wj*M[i][j]
    return s
nmax=int(sys.argv[1]) if len(sys.argv)>1 else 5
for n in range(1,nmax+1):
    subs=[frozenset(j for j in range(n) if m>>j&1) for m in range(1<<n)]
    V={(i,j):vec(subs[i],subs[j]) for i in range(1<<n) for j in range(1<<n)}
    KK={}
    def K(i,j,k,l):
        key=(min(i,j),max(i,j),min(k,l),max(k,l))
        if key not in KK: KK[key]=Kf(V[key[0],key[1]],V[key[2],key[3]])
        return KK[key]
    cnt=0; w=[max(1,len(s)) for s in subs]; c=[len(s) for s in subs]
    for i in range(1<<n):
        for j in range(i,1<<n):
            for k in range(j,1<<n):
                l=i^j^k
                if l<k or (i==j==k==l==0): continue
                s=c[i]+c[j]+c[k]+c[l]
                X=3*w[i]*w[j]*w[k]*w[l]-c[i&j]*c[k&l]-c[i&k]*c[j&l]-c[i&l]*c[j&k]
                lhs=(F(s,4)+4)*X
                assert lhs==K(i,j,k,l)+K(i,k,j,l)+K(i,l,j,k),(n,i,j,k,l)
                cnt+=1
    print("n =",n,": identity holds for all",cnt,"unordered quadruples",flush=True)
# (3.10) against the definitions
for n in (1,2,3,4):
  for rep in range(3):
    N=1<<n; g=[F(random.randint(-9,9)) for _ in range(N)]
    par=lambda a,x: -1 if bin(a&x).count('1')%2 else 1
    gh=[sum(g[x]*par(S,x) for x in range(N))/N for S in range(N)]
    c=[bin(S).count('1') for S in range(N)]
    def Fo(gh):
        g=[sum(gh[S]*par(S,x) for S in range(N)) for x in range(N)]
        T=[[sum(gh[S]*par(S,x)/F(c[S]) for S in range(N) if S>>j&1) for j in range(n)] for x in range(N)]
        return sum(t**4 for t in g)/N-gh[0]**4-sum(sum(t*t for t in T[x])**2 for x in range(N))/N
    # derivative of F(P_t g) at t=0: exact polarisation through dual numbers -> use e^{-t|S|} ~ replace by symbolic derivative
    def dF(gh):
        # F is a quartic form; derivative in direction -|S| gh(S): use exact quartic interpolation
        pts=[F(k) for k in range(-2,3)]
        vals=[Fo([gh[S]*(1-c[S]*t) for S in range(N)]) for t in pts]
        # derivative at 0 of the interpolating quartic: (f(-2)-8f(-1)+8f(1)-f(2))/12
        return (vals[0]-8*vals[1]+8*vals[3]-vals[4])/12
    left=-dF(gh)/4+4*Fo(gh)
    v=[gh[S]/max(1,c[S]) for S in range(N)]
    subs=[frozenset(j for j in range(n) if m>>j&1) for m in range(N)]
    Z={}
    for a in range(N):
        for b in range(N):
            for key,u in vec(subs[a],subs[b]).items():
                z=Z.setdefault((key,a^b),[F(0)]*len(u))
                for i,ui in enumerate(u): z[i]+=v[a]*v[b]*ui
    S_=sum(sum(z[i]*z[j]*G[k[0][0]][i][j] for i in range(len(z)) for j in range(len(z))) for k,z in Z.items())
    assert S_==left,(n,rep,S_,left)
  print("n =",n,": (3.10) agrees with the definitions for 3 random integer-valued g",flush=True)
