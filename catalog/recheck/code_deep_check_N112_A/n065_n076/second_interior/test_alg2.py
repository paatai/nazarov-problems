# Curated by Paata Ivanisvili
"""own exact algebra (model2.py) against explicit trace-free tensors, n=3 or 4: python3 test_alg2.py n seed"""
import sys; sys.argv=[sys.argv[0]]+(sys.argv[1:] or ['3','11'])
exec(open('brute_test.py').read().split("ids = (4, 6, 8); cnt = 0")[0])
import model2 as m2
def value2(k):
    if k==1: return 1.
    if k[0]=='e': return nrm(k[1])
    if k[0]=='t': return triple(*k[1:])
    return graph(k[1],k[2])
def ev2(f): return sum(F(c)*value2(k) for k,c in f.items())
cnt=0; ids=(4,6,8)
for i in ids:
    for j in ids:
        for k in range(min(i,j)+1):
            for x in (1.,.41): cmp(('D2',i,j,k),sum(ev2(f)*x**F(m2.rho(m,n)) for m,f in m2.Dform(i,j,k,n).items()),Dnum(i,j,k,x)); cnt+=1
def Mnum(i, k, x): return np.einsum('x,xs,xd->sd', W*fs(x), field(i, k), X, optimize=True)
def ip(i, j, k, A, B): return np.einsum('sd,td,st->', A, B, (VC[i][0] @ VC[j][0].T)**k).real
for i in ids:
    for j in ids:
        x=.37; cmp(('P2',i,j),sum(ev2(f)*x**F(m2.rho(p,n)+m2.rho(s,n)) for p,s,f in m2.Proj(i,j,1,n)),ip(i,j,1,Mnum(i,1,x),Mnum(j,1,x))); cnt+=1
        for k in range(1,min(i,j),2): cmp(('P1',i,j,k),ev2(m2.Proj1(i,j,k,n)),ip(i,j,k,Mnum(i,k,1.),Mnum(j,k,1.))); cnt+=1
        for k in range(0,min(i,j)-1,2):
            A = np.einsum('x,xs->s', W*fs(1.), field(i, k)); B = np.einsum('x,xs->s', W*fs(1.), field(j, k)); cmp(('mean2',i,j,k),ev2(m2.Mean(i,j,k)),np.einsum('s,t,st->', A, B, (VC[i][0] @ VC[j][0].T)**k).real); cnt+=1
zj = {j: rr[j]*fj[j] for j in JS}; Pi = np.eye(n)-np.einsum('xa,xb->xab', TH, TH)
def Hs(j):
    c = rr[j]*dj(j)/(n**(j/2)*math.factorial(j-2)); s = math.sqrt(n); V, C = VC[j]; t = TH @ V.T
    A = np.einsum('xs,s,sa,sb->xab', t**(j-2), C, V, V, optimize=True).real; A = Pi @ A @ Pi; return c*(A-(t**j @ C).real[:, None, None]*Pi/(j-1))
DD = {j: Hs(j) for j in (4, 6, 8, 10, 12)}
for js in itertools.product((4,6),(4,6),(4,6,8,10,12)): cmp(('T3',js),ev2(m2.Tr(js,n)),(W*np.einsum('xab,xbc,xca->x',*[DD[j] for j in js],optimize=True)).sum()); cmp(('Z3',js),ev2(m2.Z3(*js,n)),(W*zj[js[0]]*zj[js[1]]*zj[js[2]]).sum()); cnt+=2
for js in itertools.product((4,6),repeat=4): cmp(('T4',js),ev2(m2.Tr(js,n)),(W*np.einsum('xab,xbc,xcd,xda->x',*[DD[j] for j in js],optimize=True)).sum()); cmp(('Z4',js),ev2(m2.Z4(js,n)),(W*zj[js[0]]*zj[js[1]]*zj[js[2]]*zj[js[3]]).sum()); cnt+=2
print('second algebra n=%d: %d comparisons, bad %d'%(n,cnt,bad))
sys.path.insert(0,'.')
import algebra as al, model as mo
types=[(i,j,c) for i in ids for j in ids if i<=j for c in range(0,i+1)]; c2=0
for M_ in range(2,13,2):
    ty=[t for t in types if t[0]+t[1]-2*t[2]==M_ and not (t[0]==t[1] and t[2]>=t[0])]
    for k in range(M_//2+1):
        t,B=mo.cblock(M_,k,ty,M_>=4); G=m2.Gram(M_,k)
        if not t: assert G is None or not G[0]; continue
        assert G[0]==t
        for x in range(len(B)):
            for y in range(len(B)): a,b=ev(B[x][y]),ev2(G[1][x][y]); cmp(('gram',M_,k,x,y),a,b); c2+=1
print('gram blocks: %d comparisons, bad %d'%(c2,bad))
