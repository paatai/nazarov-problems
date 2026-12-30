# Curated by Paata Ivanisvili
# Negative tests of the cover: every leaf removed (one at a time), every leaf shortened on one side; both final checkers against an own exact cover test.
# Own test: exact cells between all faces.  A changed cover MUST be refused by checker 1 if the boxes no longer cover root x [0,2], and by checker 2 if a cell (C,s) of the root rectangle keeps an uncovered part of the possible
# iota-range [1/(Hv), min(1,L^(-m/n),H^(1/n))] and the cell is not empty by 7.2 (checker 2 may skip empty cells).      usage: PYTHONPATH=<flint> python3 neg_cover.py checker1 checker2 folder n [number of shortened leaves]
import sys, json, lzma, random, os, collections
from fractions import Fraction as Q
c1,c2,D,n=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); NS=int(sys.argv[5]) if len(sys.argv)>5 else 10**9; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),c1,c2]
import check_cover as CC, verify2_cov as V2, rig; from flint import fmpq, arb
L=[json.loads(z) for z in lzma.open(D+'/n%d_certs.jsonl.xz'%n,'rt')]; root=[Q(z) for z in json.load(open(D+'/n%d_state.json'%n))['root']]
box=lambda c: [Q(z) for z in c['box']]+[Q(z) for z in c.get('iota',['0','2'])]; B0=[box(c) for c in L]
def holes(B):
    """list of cells (C-interval, s-interval, uncovered iota-intervals) of the root rectangle"""
    out=[]; X=sorted({root[0],root[1]}|{z for b in B for z in b[:2] if root[0]<z<root[1]})
    for a,b in zip(X,X[1:]):
        m=(a+b)/2; A=[z for z in B if z[0]<m<z[1]]; Y=sorted({root[2],root[3]}|{z for t in A for z in t[2:4] if root[2]<z<root[3]})
        for c,d in zip(Y,Y[1:]):
            e=(c+d)/2; I=sorted((z[4],z[5]) for z in A if z[2]<e<z[3]); p=Q(0); h=[]
            for i,j in I:
                if i>p: h.append((p,i))
                p=max(p,j)
            if p<2: h.append((p,Q(2)))
            if h: out.append((a,b,c,d,h))
    return out
f=lambda q: fmpq(q.numerator,q.denominator)
def matters(H):
    """is there an uncovered cell that may contain a solution (not empty by 7.2, uncovered part of the iota-range of positive length)?"""
    for a,b,c,d,h in H:
        m=Q(n-1,n); il=1/(b*d); ih=min(1.0,float(a)**-float(m),float(b)**(1/n))
        if float(il)>ih*(1+1e-9) or isinstance(V2.geometry(n,[f(z) for z in (a,b,c,d)]),str): continue
        if any(min(float(j),ih)-max(float(i),float(il))>1e-9 for i,j in h): return True
    return False
def k1(B): return CC.covered([[f(z) for z in b] for b in B],[f(z) for z in root])[0]
def k2(C): return V2.covers([V2.leaf_box(c) for c in C],[f(z) for z in root],n)[0]
assert not holes(B0) and k1(B0) and k2(L); print('n=%d: %d leaves, complete cover: own yes, checker 1 yes, checker 2 yes'%(n,len(L)))
T=collections.Counter(); wrong=[]
def test(kind,C,name):
    B=[box(c) for c in C]; H=holes(B); a,b=k1(B),k2(C); mu1,mu2=bool(H),bool(H) and matters(H); T[kind,'must be refused by checker 1' if mu1 else 'still a cover',('checker 1 accepts' if a else 'checker 1 refuses')]+=1; T[kind,'must be refused by checker 2' if mu2 else 'no solution in the hole / still a cover','checker 2 accepts' if b else 'checker 2 refuses']+=1
    if (mu1 and a) or (mu2 and b): wrong.append((kind,name))
for i in range(len(L)): test('removed',L[:i]+L[i+1:],i)
rnd=random.Random(3); S=list(range(len(L))); rnd.shuffle(S)
for i in S[:NS]:
    c=json.loads(json.dumps(L[i])); k=rnd.randrange(6 if 'iota' in c else 4); e=Q(1,10**6) if k%2==0 else -Q(1,10**6); w=c['box'] if k<4 else c['iota']; j=k%4 if k<4 else k-4; x=Q(w[j])+e; w[j]='%d.%012d'%(int(x*10**12)//10**12,int(x*10**12)%10**12); test('shortened by 1e-6',L[:i]+[c]+L[i+1:],(i,k))
for k,v in sorted(T.items()): print('   %-20s %-42s %-20s %d'%(*k,v))
print('COVER TESTS','OK' if not wrong else 'WRONG: %s'%wrong[:10])
