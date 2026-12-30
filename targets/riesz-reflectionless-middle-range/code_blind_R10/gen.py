# Curated by Paata Ivanisvili
# Exact expansion of the scaled matrix entries into monomials (rational arithmetic).
# monomial key: (er,ep,g,i,j,a,b) = r^(er/1000) P^(ep/1000) C^(g/2000) cos^i sin^j X^a Y^b,  C=(1+P^2)/2, X=(1+r^2)^(-1/2), Y=1/(1+sqrt(1+r^2))
import sys, math
from fractions import Fraction as Fr
from collections import defaultdict
F=sys.argv[1]; OUT=sys.argv[2]
L=open(F).read().splitlines()
par=[int(v) for v in L[1].split()]
s,s1,e,m,i0,j0,eta,eta1,eta2=par[:9]
T=[(w[0],int(w[1]),int(w[2]),int(w[3]),int(w[4]),int(w[5]),Fr(int(w[6]),10**9)) for w in (l.split() for l in L[2:])]
assert len(T)==par[9]
q=lambda n: Fr(n,1000)
kap=s1-s; n0=1-q(kap)/2; N=q(s1)+1; S=q(s)
def mul(A,B):
    R=defaultdict(Fr)
    for k,v in A.items():
        for l,w in B.items(): R[tuple(x+y for x,y in zip(k,l))]+=v*w
    return {k:v for k,v in R.items() if v!=0}
def add(*Z):
    R=defaultdict(Fr)
    for A in Z:
        for k,v in A.items(): R[k]+=v
    return {k:v for k,v in R.items() if v!=0}
def sc(c,A): return {k:c*v for k,v in A.items()} if c!=0 else {}
def mon(c=1,er=0,ep=0,g=0,i=0,j=0,a=0,b=0): return {(er,ep,g,i,j,a,b):Fr(c)}
one=mon()
def pw(A,n):
    R=one
    for _ in range(n): R=mul(R,A)
    return R
def build(chart):
    if chart=='I':
        wr=add(mon(1,i=1),mon(1,er=1000)); wt=mon(-1,j=1); Vp=add(mon(1,er=2000),mon(1,er=1000,i=1)); Q=add(mon(2,er=1000,i=1),mon(1,er=2000))
    else:
        wr=add(mon(1,ep=2000,er=-1000),mon(-1,ep=1000,er=-1000,i=1)); wt=mon(-1,ep=1000,er=-1000,j=1); Vp=add(mon(1,ep=2000),mon(-1,ep=1000,i=1)); Q=add(mon(1,ep=2000),mon(-1))
    ri=mon(1,er=-1000); ri2=mon(1,er=-2000); Pi2=mon(1,ep=-2000); r=mon(1,er=1000)
    H,Hr,Ht,H0,H0r,H0t=({} for _ in range(6)); Fv={t:[{}, {}, {}] for t in 'ABC'}
    for (t,z,l,j,g,k,co) in T:
        if t=='H':
            v=mon(co,er=l,ep=j); H=add(H,v); Hr=add(Hr,sc(q(l),mul(v,ri)),sc(q(j),mul(mul(v,Pi2),wr))); Ht=add(Ht,sc(q(j),mul(mul(v,Pi2),wt)))
            jj=e-s-1000-l-j; v=mon(co,er=l,ep=jj); H0=add(H0,v); H0r=add(H0r,sc(q(l),mul(v,ri)),sc(q(jj),mul(mul(v,Pi2),wr))); H0t=add(H0t,sc(q(jj),mul(mul(v,Pi2),wt)))
        else:
            b=mon(co,er=l,ep=j,g=g); v=mul(b,pw(Q,k))
            vP=mul(add(sc(q(j),b),sc(q(g)/2,mul(b,mon(1,ep=2000,g=-2000)))),pw(Q,k))
            if k>0: vP=add(vP,sc(2*k,mul(mul(b,mon(1,ep=2000)),pw(Q,k-1))))
            A=Fv[t]
            if z==1:
                A[0]=add(A[0],mul(v,r)); A[2]=add(A[2],sc(N+q(l),v),mul(mul(Vp,Pi2),vP))
            else:
                A[0]=add(A[0],mul(v,wr)); A[1]=add(A[1],mul(v,wt)); A[2]=add(A[2],sc(N,v),sc(q(l),mul(mul(v,Vp),ri2)),vP)
    G1r=add(sc(n0*q(e),mul(mon(1,er=-s-1000,ep=e-2000),wr)), sc(-n0*(S+1),mon(1,er=-s-2000,ep=e)), sc(n0*(S+1),mon(1,er=-s-2000)))
    Gr=add(H0r,G1r); Gt=add(H0t,sc(n0*q(e),mul(mon(1,er=-s-1000,ep=e-2000),wt)))
    chi=mon(1,a=1); cr=mon(-1,er=1000,a=3); beta=add(cr,mon(n0,er=1000,a=1,b=1)); q0=mon(S+1,er=-s-1000); h=Fr(1,2)
    a,b,c=Fv['A'],Fv['B'],Fv['C']; M={}
    M[0,0]=add(q0,H); M[1,1]=H; M[0,1]={}
    M[2,2]=add(sc(n0**2,mul(H,ri2)),sc(n0,mul(Hr,ri)),sc(2*n0,mul(a[0],ri)),a[2])
    M[3,3]=add(mul(q0,mul(beta,beta)),mul(H,mul(cr,cr)),mul(mul(chi,cr),Hr),sc(-1,mul(Gr,cr)),c[2])
    M[0,2]=add(sc(n0,mul(H,ri)),sc(h,Hr),a[0])
    M[0,3]=add(mul(q0,beta),mul(H,cr),sc(h,mul(chi,Hr)),sc(-h,Gr),b[0])
    M[1,2]=add(sc(h,Ht),a[1])
    M[1,3]=add(sc(h,mul(chi,Ht)),sc(-h,Gt),b[1])
    M[2,3]=add(sc(n0,mul(mul(H,cr),ri)),sc(h,mul(Hr,cr)),sc(h*n0,mul(mul(chi,Hr),ri)),sc(-h*n0,mul(Gr,ri)),sc(n0,mul(b[0],ri)),b[2])
    return M
def encl(c):
    x=float(c); lo=hi=x
    while Fr(lo)>c: lo=math.nextafter(lo,-math.inf)
    while Fr(hi)<c: hi=math.nextafter(hi,math.inf)
    return lo.hex(),hi.hex()
SC={'I':(s+1000,i0,s+3000-eta,s+1000+eta1),'0':(j0,j0,j0+2000,None),'inf':(m,m,m+2000,s1+1000+eta2)}
jd=s+1000-e-m; cz=-2*jd-2000+j0; SC['0']=(j0,j0,j0+2000,-cz)
out=open(OUT,'w'); oex=open(OUT+'.exact','w')   # second file: the same list with exact fractions (for tests)
for ch in ('I','0','inf'):
    M=build('I' if ch=='I' else 'II'); w=SC[ch]
    for (i,k) in [(0,0),(1,1),(2,2),(3,3),(0,2),(0,3),(1,2),(1,3),(2,3)]:
        assert (w[i]+w[k])%2==0
        W=(w[i]+w[k])//2; R=defaultdict(Fr)
        for (er,ep,g,ic,js,a,b),v in M[i,k].items():
            if ch=='I': key=(er+W,ep,g,ic,js,a,b)              # small variable r ; regular P,C
            elif ch=='0': key=(ep+W,er,g,ic,js,a,b)             # small variable P ; regular r,C
            else: key=(-(ep+er+g-1000*(a+b)+W),er,g,ic,js,a,b)  # small variable 1/P ; regular r/P, C/P^2, X*P, Y*P
            R[key]+=v
        R={k_:v for k_,v in R.items() if v!=0}
        Es=sorted(set(k_[0] for k_ in R))
        neg=[E for E in Es if E<0]
        print(ch,(i,k),'monomials',len(R),'exponents',Es[:7],'...',Es[-1:])
        for E in neg:
            D=defaultdict(Fr)
            for k_,v in R.items():
                if k_[0]==E: D[k_[3:]]+=v
            print('   negative exponent',E,'sums at P=1 by (cos,sin,X,Y):',dict(D))
        SP=[]
        if ch=='I':
            for E in [E for E in neg if E in (-800,-1000)]:
                ks=[k_ for k_ in R if k_[0]==E]
                assert sorted(k_[1:] for k_ in ks)==[(0,0,0,0,0,0),(e,0,0,0,0,0)]
                c1=R.pop((E,e,0,0,0,0,0)); c0=R.pop((E,0,0,0,0,0,0)); assert c0==-c1
                SP.append((E+1000,c1))
        out.write('E %s %d %d %d %d\n'%(ch,i,k,len(R),len(SP))); oex.write('E %s %d %d %d %d\n'%(ch,i,k,len(R),len(SP)))
        for E,v in SP:
            lo,hi=encl(v); out.write('D %d %s %s\n'%(E,lo,hi)); oex.write('D %d %s\n'%(E,v))
        for k_,v in sorted(R.items()):
            lo,hi=encl(v); out.write(' '.join(map(str,k_))+' '+lo+' '+hi+'\n'); oex.write(' '.join(map(str,k_))+' '+str(v)+'\n')
out.close()
