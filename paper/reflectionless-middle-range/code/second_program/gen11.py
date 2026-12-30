# Curated by Paata Ivanisvili
# Exact expansion (rational arithmetic) of the scaled matrix entries for all s in J.
# sg = s-7/5 = h_m(z-1)+(s_m-7/5+h_m), z in [-1,1] the normalized parameter.
# monomial key: (er,ep,g,i,j,a,b,kz,sr,sp,sc) = r^(er/1000+sr*sg) P^(ep/1000+sp*sg) C^(g/2000+sc*sg) cos^i sin^j X^a Y^b z^kz
# C=(1+P^2)/2, X=(1+r^2)^(-1/2), Y=1/(1+sqrt(1+r^2))
import sys, math
from fractions import Fraction as Fr
from collections import defaultdict
F=sys.argv[1]; OUT=sys.argv[2]
L=open(F).read().splitlines()
par=[int(v) for v in L[1].split()]; sm6,hm6,nt=[int(v) for v in L[2].split()]
s0=par[0]; names=['s1','e','m','i0','j0','eta','eta1','eta2']; V={n:(par[1+2*k],par[2+2*k]) for k,n in enumerate(names)}
sm,hm=Fr(sm6,10**6),Fr(hm6,10**6); g0,g1=sm-Fr(s0,1000),hm          # sg = g0+g1 z
T=[]
for l in L[3:]:
    w=l.split(); v=[int(x) for x in w[1:]]
    T.append((w[0],)+tuple(v))   # type q l dl j dj g dg k c0 c1
assert len(T)==nt
for n in ('s1','e','m','eta','eta1','eta2'): assert V[n][1]==0
s1,e,m,eta,eta1,eta2=[V[n][0] for n in ('s1','e','m','eta','eta1','eta2')]; i0,j0=V['i0'],V['j0']
assert i0[1]==1000 and j0[1]==1000
Z7=(0,0,0,0,0,0,0)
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
def mon(c=1,er=0,ep=0,g=0,i=0,j=0,a=0,b=0,kz=0,sr=0,sp=0,scc=0): return {(er,ep,g,i,j,a,b,kz,sr,sp,scc):Fr(c)}
def lin(c0,c1): return add(mon(c0),mon(c1,kz=1)) if c1!=0 else mon(c0)      # c0+c1 z
def par_(v,dv): return lin(Fr(v,1000)+dv*g0,dv*g1)                            # v/1000+dv*sg  as polynomial in z
one=mon()
def pw(A,n):
    R=one
    for _ in range(n): R=mul(R,A)
    return R
S=par_(s0,1); n0=add(mon(1),sc(Fr(-1,2),add(mon(Fr(s1,1000)),sc(-1,S)))); N=mon(Fr(s1,1000)+1); Sp1=add(S,mon(1)); ee=Fr(e,1000)
def build(chart):
    if chart=='I':
        wr=add(mon(1,i=1),mon(1,er=1000)); wt=mon(-1,j=1); Vp=add(mon(1,er=2000),mon(1,er=1000,i=1)); Q=add(mon(2,er=1000,i=1),mon(1,er=2000))
    else:
        wr=add(mon(1,ep=2000,er=-1000),mon(-1,ep=1000,er=-1000,i=1)); wt=mon(-1,ep=1000,er=-1000,j=1); Vp=add(mon(1,ep=2000),mon(-1,ep=1000,i=1)); Q=add(mon(1,ep=2000),mon(-1))
    ri=mon(1,er=-1000); ri2=mon(1,er=-2000); Pi2=mon(1,ep=-2000); r=mon(1,er=1000); PC=mon(1,ep=2000,g=-2000)   # P^2/C
    H,Hr,Ht,H0,H0r,H0t=({} for _ in range(6)); Fv={t:[{}, {}, {}] for t in 'ABC'}
    for (t,qq,l,dl,j,dj,g,dg,k,c0,c1) in T:
        assert dl%1000==0 and dj%1000==0 and dg%2000==0
        a_,b_,c_=dl//1000,dj//1000,dg//2000; co=lin(Fr(c0,10**9),Fr(c1,10**9)); Ll,Lj,Lg=par_(l,a_),par_(j,b_),par_(g,dg//1000)
        if t=='H':
            assert k==0
            v=mul(co,mon(1,er=l,ep=j,g=g,sr=a_,sp=b_,scc=c_)); H=add(H,v)
            LP=add(Lj,sc(Fr(1,2),mul(Lg,PC)))     # P f_P / f
            Hr=add(Hr,mul(Ll,mul(v,ri)),mul(LP,mul(mul(v,Pi2),wr))); Ht=add(Ht,mul(LP,mul(mul(v,Pi2),wt)))
            # H0 = P^(e-s-1) H(r/P,1/P):  (r/P)^L (1/P)^J (C/P^2)^(G/2)
            jj=e-s0-1000-l-j-g; bj=-1-a_-b_-2*c_; v=mul(co,mon(1,er=l,ep=jj,g=g,sr=a_,sp=bj,scc=c_)); H0=add(H0,v)
            LP=add(par_(jj,bj),sc(Fr(1,2),mul(Lg,PC)))
            H0r=add(H0r,mul(Ll,mul(v,ri)),mul(LP,mul(mul(v,Pi2),wr))); H0t=add(H0t,mul(LP,mul(mul(v,Pi2),wt)))
        else:
            b=mul(co,mon(1,er=l,ep=j,g=g,sr=a_,sp=b_,scc=c_)); v=mul(b,pw(Q,k))
            vP=mul(mul(add(Lj,sc(Fr(1,2),mul(Lg,PC))),b),pw(Q,k))
            if k>0: vP=add(vP,sc(2*k,mul(mul(b,mon(1,ep=2000)),pw(Q,k-1))))
            A=Fv[t]
            if qq==1:
                A[0]=add(A[0],mul(v,r)); A[2]=add(A[2],mul(add(N,Ll),v),mul(mul(Vp,Pi2),vP))
            else:
                A[0]=add(A[0],mul(v,wr)); A[1]=add(A[1],mul(v,wt)); A[2]=add(A[2],mul(N,v),mul(Ll,mul(mul(v,Vp),ri2)),vP)
    R1=lambda n,p=0: mon(1,er=-s0-1000-n,ep=p,sr=-1)            # r^(-s-1-n/1000) P^(p/1000)
    G1r=add(sc(ee,mul(n0,mul(R1(0,e-2000),wr))), sc(-1,mul(mul(n0,Sp1),R1(1000,e))), mul(mul(n0,Sp1),R1(1000)))
    Gr=add(H0r,G1r); Gt=add(H0t,sc(ee,mul(n0,mul(R1(0,e-2000),wt))))
    chi=mon(1,a=1); cr=mon(-1,er=1000,a=3); beta=add(cr,mul(n0,mon(1,er=1000,a=1,b=1))); q0=mul(Sp1,R1(0)); h=Fr(1,2)
    a,b,c=Fv['A'],Fv['B'],Fv['C']; M={}
    M[0,0]=add(q0,H); M[1,1]=H
    M[2,2]=add(mul(mul(n0,n0),mul(H,ri2)),mul(n0,mul(Hr,ri)),sc(2,mul(n0,mul(a[0],ri))),a[2])
    M[3,3]=add(mul(q0,mul(beta,beta)),mul(H,mul(cr,cr)),mul(mul(chi,cr),Hr),sc(-1,mul(Gr,cr)),c[2])
    M[0,2]=add(mul(n0,mul(H,ri)),sc(h,Hr),a[0])
    M[0,3]=add(mul(q0,beta),mul(H,cr),sc(h,mul(chi,Hr)),sc(-h,Gr),b[0])
    M[1,2]=add(sc(h,Ht),a[1])
    M[1,3]=add(sc(h,mul(chi,Ht)),sc(-h,Gt),b[1])
    M[2,3]=add(mul(n0,mul(mul(H,cr),ri)),sc(h,mul(Hr,cr)),sc(h,mul(n0,mul(mul(chi,Hr),ri))),sc(-h,mul(n0,mul(Gr,ri))),mul(n0,mul(b[0],ri)),b[2])
    return M
def encl(c):
    x=float(c); lo=hi=x
    while Fr(lo)>c: lo=math.nextafter(lo,-math.inf)
    while Fr(hi)<c: hi=math.nextafter(hi,math.inf)
    return lo.hex(),hi.hex()
# doubled weights (value*1000 at s=7/5, slope)
jd=(s0+1000-e-m,1); cz=(-2*jd[0]-2000+j0[0],-2*jd[1]+1)
SC={'I':((s0+1000,1),(i0[0],1),(s0+3000-eta,1),(s0+1000+eta1,1)),'0':((j0[0],1),(j0[0],1),(j0[0]+2000,1),(-cz[0],-cz[1])),'inf':((m,0),(m,0),(m+2000,0),(s1+1000+eta2,0))}
print('jd',jd,'cz',cz)
out=open(OUT,'w'); oex=open(OUT+'.exact','w')
out.write('P %s %s %s %s\n'%(encl(g0)+encl(g1))); oex.write('P %s %s\n'%(g0,g1))
sgends=[g0-g1,g0+g1]
for ch in ('I','0','inf'):
    M=build('I' if ch=='I' else 'II'); w=SC[ch]
    for (i,k) in [(0,0),(1,1),(2,2),(3,3),(0,2),(0,3),(1,2),(1,3),(2,3)]:
        assert (w[i][0]+w[k][0])%2==0 and (w[i][1]+w[k][1])%2==0
        W0,W1=(w[i][0]+w[k][0])//2,(w[i][1]+w[k][1])//2; R=defaultdict(Fr)
        for (er,ep,g,ic,js,a,b,kz,sr,sp,sx),v in M[i,k].items():
            if ch=='I': key=((W1+sr,sp,sx),kz,er+W0,ep,g,ic,js,a,b)
            elif ch=='0': key=((W1+sp,sr,sx),kz,ep+W0,er,g,ic,js,a,b)
            else: key=((-(sp+sr+2*sx+W1),sr,sx),kz,-(ep+er+g-1000*(a+b)+W0),er,g,ic,js,a,b)
            R[key]+=v
        R={k_:v for k_,v in R.items() if v!=0}
        ex=sorted(set((k_[2],k_[0][0]) for k_ in R)); neg=[]; zero=[]
        for (E0,E1) in ex:
            vals=[Fr(E0,1000)+E1*x for x in sgends]
            if min(vals)>0: continue
            if E0==0 and E1==0: zero.append((E0,E1)); continue
            assert E1==0 and E0<0,(ch,i,k,E0,E1); neg.append(E0)
        pos=min([min(Fr(E0,1000)+E1*x for x in sgends) for (E0,E1) in ex if (E0,E1) not in zero and E0 not in neg] or [None])
        print(ch,(i,k),'monomials',len(R),'slope triples',sorted(set(k_[0] for k_ in R)),'max power of z',max(k_[1] for k_ in R),'zero exponent:',bool(zero),'smallest positive exponent',float(pos) if pos is not None else None,'negative',neg)
        SPL=[]
        for E in neg:
            if E in (-800,-1000):
                for kz in sorted(set(k_[1] for k_ in R if k_[2]==E)):
                    ks=[k_ for k_ in R if k_[2]==E and k_[1]==kz]
                    assert sorted(k_[0]+k_[3:] for k_ in ks)==[(0,0,0,0,0,0,0,0,0),(0,0,0,e,0,0,0,0,0)],ks
                    c1=R.pop(((0,0,0),kz,E,e,0,0,0,0,0)); c0=R.pop(((0,0,0),kz,E,0,0,0,0,0,0)); assert c0==-c1
                    SPL.append((kz,E+1000,c1))
            else:
                D=defaultdict(Fr)
                for k_,v in R.items():
                    if k_[2]==E: D[(k_[1],k_[5],k_[6])]+=v       # by power of z and trigonometric factor (X=1 at r=0)
                print('    exponent',E,': sums of coefficients at r=0 by (kz,cos,sin):',{a_:str(b_) for a_,b_ in D.items()}); assert all(v==0 for v in D.values())
        items=sorted(set((k_[0],k_[1]) for k_ in R)|set(((0,0,0),kz) for kz,_,_ in SPL))
        for (tau,kz) in items:
            Rt={k_[2:]:v for k_,v in R.items() if k_[0]==tau and k_[1]==kz}; sp=[(E,c) for (kk,E,c) in SPL if kk==kz and tau==(0,0,0)]
            hd='E %s %d %d %d %d %d %d %d %d\n'%(ch,i,k,tau[0],tau[1],tau[2],kz,len(Rt),len(sp)); out.write(hd); oex.write(hd)
            for E,c in sp: out.write('D %d %s %s\n'%((E,)+encl(c))); oex.write('D %d %s\n'%(E,c))
            for k_,v in sorted(Rt.items()): out.write(' '.join(map(str,k_))+' %s %s\n'%encl(v)); oex.write(' '.join(map(str,k_))+' %s\n'%v)
out.close(); oex.close()
