# Curated by Paata Ivanisvili
# usage: gen12.py datafile outfile
# Exact expansion (rational arithmetic) of the scaled coefficients for the data files of R12 (types H,A,B) and R13 (types H,A,B,G,F).
# s = s_m+h_m z.  Indices: 0,1,2 = variables W_r-n_0W/r, W_tau, W ; 3 = c ; 4 = c in the mode 2 (row N0,N1,N2).
# Entry (i,k) is multiplied by S^(w_i+w_k); exponents in units 1e-5; slopes = coefficients of sg = s-s_m.
# monomial: S^(E+t0 sg) B^(eb+t1 sg) C^((g+2 t2 sg)/2) cos^i sin^j X^a Y^b D^d z^kz
#  chart I  : S=r,   B=|p|,   C=(1+|p|^2)/2,        X=(1+r^2)^(-1/2),     Y=1/(1+sqrt(1+r^2)), angle at x, D=(|p|^e-1)/r
#  chart 0  : S=|p|, B=r,     C=(1+|p|^2)/2,        X, Y the same,        angle at 0
#  chart inf: S=1/|p|, B=r/|p|, C=(1+|p|^2)/(2|p|^2), X|p|, Y|p|,         angle at 0
import sys, math
from fractions import Fraction as Fr
from collections import defaultdict
F=sys.argv[1]; OUT=sys.argv[2]; ONE=100000
L=open(F).read().splitlines(); hd=[int(v) for v in L[1].split()]; sm6,hm6,nt=[int(v) for v in L[2].split()]
u=1 if hd[0]>ONE else 10
sm,s1,e=[v*u for v in hd]; assert sm*10==sm6
hm=Fr(hm6,10**6)
T=[(w[0],int(w[1]),int(w[2])*u,int(w[3])*u,int(w[4])*u,int(w[5]),int(w[6]),int(w[7])) for w in (l.split() for l in L[3:])]; assert len(T)==nt
MODE=any(t[0]=='G' for t in T)
nk=12   # length of key: er,ep,g,i,j,a,b,d,kz,sr,sp,sc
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
def mon(c=1,er=0,ep=0,g=0,i=0,j=0,a=0,b=0,d=0,kz=0,sr=0,sp=0,scc=0): return {(er,ep,g,i,j,a,b,d,kz,sr,sp,scc):Fr(c)}
def lin(c0,c1): return add(mon(c0),mon(c1,kz=1)) if c1!=0 else mon(c0)
def par_(v,dv): return lin(Fr(v,ONE),dv*hm)            # v/1e5+dv*sg, sg=h_m z
one=mon()
def pw(A,n):
    R=one
    for _ in range(n): R=mul(R,A)
    return R
S=par_(sm,1); n0=add(mon(1),sc(Fr(-1,2),add(mon(Fr(s1,ONE)),sc(-1,S)))); N=mon(Fr(s1,ONE)+1); Sp1=add(S,mon(1)); ee=Fr(e,ONE); j1=Fr(s1-2*ONE,2*ONE); s1q=Fr(s1,ONE); h=Fr(1,2)
def build(chart):
    I=chart=='I'; O=ONE
    if I:
        wr=add(mon(1,i=1),mon(1,er=O)); wt=mon(-1,j=1); Vp=add(mon(1,er=2*O),mon(1,er=O,i=1)); Q=add(mon(2,er=O,i=1),mon(1,er=2*O))
        b2=mon(1,er=2*O,j=2); eo=mon(1,er=O,j=2); et=mon(1,er=O,i=1,j=1)                      # b1^2 ; components of b1 e_b
    else:
        wr=add(mon(1,ep=2*O,er=-O),mon(-1,ep=O,er=-O,i=1)); wt=mon(-1,ep=O,er=-O,j=1); Vp=add(mon(1,ep=2*O),mon(-1,ep=O,i=1)); Q=add(mon(1,ep=2*O),mon(-1))
        b2=mon(1,ep=2*O,j=2); eo=mon(1,ep=2*O,er=-O,j=2); et=add(mon(1,ep=2*O,er=-O,i=1,j=1),mon(-1,ep=O,er=-O,j=1))
    ri=mon(1,er=-O); ri2=mon(1,er=-2*O); Pi2=mon(1,ep=-2*O); r=mon(1,er=O); PC=mon(1,ep=2*O,g=-2*O)
    H,Hr,Ht,H0,H0r,H0t=({} for _ in range(6)); Fv={t:[{}, {}, {}] for t in 'ABF'}; Gm=[{}, {}]; gL={}; gB={}; g0={}
    for (t,c,l,j,g,k,c0,c1) in T:
        co=lin(Fr(c0,10**9),Fr(c1,10**9)); Ll,Lj,Lg=par_(l,-1),par_(j,-1),par_(g,2); LP=add(Lj,sc(h,mul(Lg,PC)))   # P d_P f / f
        b=mul(co,mon(1,er=l,ep=j,g=g,sr=-1,sp=-1,scc=1))
        if t=='H':
            assert k==0; H=add(H,b); bp=mul(b,Pi2)
            Hr=add(Hr,mul(Ll,mul(b,ri)),mul(LP,mul(bp,wr))); Ht=add(Ht,mul(LP,mul(bp,wt)))
            jj=e-sm-O-l-j-g; v=mul(co,mon(1,er=l,ep=jj,g=g,sr=-1,sp=-1,scc=1)); H0=add(H0,v); LP0=add(par_(jj,-1),sc(h,mul(Lg,PC))); vp=mul(v,Pi2)
            H0r=add(H0r,mul(Ll,mul(v,ri)),mul(LP0,mul(vp,wr))); H0t=add(H0t,mul(LP0,mul(vp,wt)))
        elif t=='G':
            assert k==0; bp=mul(b,Pi2); v=mul(b,b2)
            Gm[0]=add(Gm[0],mul(Ll,mul(v,ri)),mul(LP,mul(mul(v,Pi2),wr)),sc(2,mul(b,eo))); Gm[1]=add(Gm[1],mul(LP,mul(mul(v,Pi2),wt)),sc(2,mul(b,et)))
            N2=add(N,mon(-2)); PP=add(mul(LP,LP),mul(sc(h,Lg),add(sc(2,PC),sc(-1,mul(PC,PC)))),mul(N2,LP)); RR=add(mul(Ll,Ll),mul(N2,Ll))
            gL=add(gL,mul(RR,mul(v,ri2)),mul(PP,mul(v,Pi2)),sc(2,mul(mul(Ll,LP),mul(mul(v,Vp),mul(ri2,Pi2)))))       # b1^2 Lap ghat
            gB=add(gB,mul(Ll,mul(v,ri2)),mul(LP,mul(v,Pi2)))                                                        # b1 d_b ghat
        else:
            v=mul(b,pw(Q,k)); vP=mul(mul(LP,b),pw(Q,k))
            if k>0: vP=add(vP,sc(2*k,mul(mul(b,mon(1,ep=2*O)),pw(Q,k-1))))
            A=Fv[t]
            if c==1: A[0]=add(A[0],mul(v,r)); A[2]=add(A[2],mul(add(N,Ll),v),mul(mul(Vp,Pi2),vP))
            else: A[0]=add(A[0],mul(v,wr)); A[1]=add(A[1],mul(v,wt)); A[2]=add(A[2],mul(N,v),mul(Ll,mul(mul(v,Vp),ri2)),vP)
    R1=lambda n,p=0,d=0: mon(1,er=-sm-O-n,ep=p,d=d,sr=-1)       # r^(-nu-n) |p|^p D^d
    if I: G1r=add(sc(ee,mul(n0,mul(R1(0,e-2*O),wr))),sc(-1,mul(mul(n0,Sp1),R1(0,0,1))))
    else: G1r=add(sc(ee,mul(n0,mul(R1(0,e-2*O),wr))),sc(-1,mul(mul(n0,Sp1),R1(O,e))),mul(mul(n0,Sp1),R1(O)))
    qr=add(H0r,G1r); qt=add(H0t,sc(ee,mul(n0,mul(R1(0,e-2*O),wt))))
    chi=mon(1,a=1); cr=mon(-1,er=O,a=3); beta=add(cr,mul(n0,mon(1,er=O,a=1,b=1))); q0=mul(Sp1,R1(0))
    a,b,f=Fv['A'],Fv['B'],Fv['F']; M={}
    bo=add(mul(H,cr),sc(h,mul(chi,Hr)),sc(-h,qr),b[0],sc(h*j1,Gm[0])); bt=add(sc(h,mul(chi,Ht)),sc(-h,qt),b[1],sc(h*j1,Gm[1]))   # b^ without nu r^-nu k
    M[0,0]=add(q0,H); M[1,1]=H
    M[2,2]=add(mul(mul(n0,n0),mul(H,ri2)),mul(n0,mul(Hr,ri)),sc(2,mul(n0,mul(a[0],ri))),a[2])
    M[3,3]=add(mul(q0,mul(beta,beta)),mul(H,mul(cr,cr)),mul(mul(chi,cr),Hr),sc(-1,mul(qr,cr)),sc(j1,mul(Gm[0],cr)))
    M[0,2]=add(mul(n0,mul(H,ri)),sc(h,Hr),a[0]); M[1,2]=add(sc(h,Ht),a[1])
    M[0,3]=add(mul(q0,beta),bo); M[1,3]=bt
    M[2,3]=add(mul(n0,mul(bo,ri)),sc(h,mul(Hr,cr)),b[2])
    if MODE:
        M[0,4]=f[0]; M[1,4]=f[1]; M[2,4]=add(mul(n0,mul(f[0],ri)),f[2],sc(-h,gL),sc(-2,gB))
    return M
def encl(c):
    x=float(c); lo=hi=x
    while Fr(lo)>c: lo=math.nextafter(lo,-math.inf)
    while Fr(hi)<c: hi=math.nextafter(hi,math.inf)
    return lo.hex(),hi.hex()
# doubled weights 2w_i = (value at s_m, slope)
Hx=-min(t[2] for t in T if t[0]=='H'); H00=-min(t[3] for t in T if t[0]=='H'); Hi=-max(t[2]+t[3]+t[4] for t in T if t[0]=='H'); Ax=-min(t[2]+(ONE if t[1]==1 else 0) for t in T if t[0]=='A'); NN=s1+ONE
print('orders: i0',Hx,'j0',H00,'m',Hi,'F_a at x',Ax)
W={'I':[(sm+ONE,1),(Hx,1),(Ax+ONE,1),(NN,1),(NN,1)],'0':[(H00,1),(H00,1),(H00+2*ONE,1),(NN,1),(NN,1)],'inf':[(Hi,0),(Hi,0),(Hi+2*ONE,0),(NN,0),(NN,0)]}
out=open(OUT,'w'); oex=open(OUT+'.exact','w')
def wr2(a,b): out.write(a); oex.write(b)
wr2('P %s %s %s %s %s %d\n'%(encl(Fr(sm,ONE))+encl(hm)+(str(s1)+' '+str(e),int(MODE))),'P %s %s %d %d %d\n'%(Fr(sm,ONE),hm,s1,e,int(MODE)))
zr=(-1,Fr(105,100)); minE={}
for ch in ('I','0','inf'):
    M=build('I' if ch=='I' else 'II'); w=W[ch]
    out.write('W %s %s\n'%(ch,' '.join('%d %d'%x for x in w))); oex.write('W %s %s\n'%(ch,' '.join('%d %d'%x for x in w)))
    for (i,k) in sorted(M):
        A0,A1=w[i][0]+w[k][0],w[i][1]+w[k][1]; assert A0%2==0 and A1%2==0; W0,W1=A0//2,A1//2; R=defaultdict(Fr)
        for (er,ep,g,ic,js,a,b,d,kz,sr,sp,sx),v in M[i,k].items():
            if ch=='I': key=((W1+sr,sp,sx),kz,er+W0,ep,g,ic,js,a,b,d)
            elif ch=='0': key=((W1+sp,sr,sx),kz,ep+W0,er,g,ic,js,a,b,d)
            else: key=((-(sp+sr+2*sx+W1),sr,sx),kz,-(ep+er+g-ONE*(a+b)+W0),er,g,ic,js,a,b,d)
            R[key]+=v
        R={k_:v for k_,v in R.items() if v!=0}; assert ch=='I' or all(k_[9]==0 for k_ in R)
        ex=sorted(set((k_[2],k_[0][0]) for k_ in R)); mn=[min(Fr(E0,ONE)+E1*hm*x for x in zr) for (E0,E1) in ex]
        for (E0,E1),m_ in zip(ex,mn): assert m_>0 or (E0==0 and E1==0),(ch,i,k,E0,E1)
        pos=min([m_ for m_ in mn if m_>0] or [0]); minE[ch,i,k]=pos if all(m_>0 for m_ in mn) else 0
        nu_=len(set((k_[2],k_[4],k_[7],k_[8]) for k_ in R)); print(ch,(i,k),'monomials',len(R),'slopes',sorted(set(k_[0] for k_ in R)),'max kz',max(k_[1] for k_ in R),'zero exponent',(0,0) in ex,'smallest positive exponent',float(pos))
        for (tau,kz) in sorted(set((k_[0],k_[1]) for k_ in R)):
            Rt={k_[2:]:v for k_,v in R.items() if k_[0]==tau and k_[1]==kz}
            hd_='E %s %d %d %d %d %d %d %d\n'%(ch,i,k,tau[0],tau[1],tau[2],kz,len(Rt)); wr2(hd_,hd_)
            for k_,v in sorted(Rt.items()): wr2(' '.join(map(str,k_))+' %s %s\n'%encl(v),' '.join(map(str,k_))+' %s\n'%v)
out.close(); oex.close()
for ch in ('I','0','inf'):
    I3=[minE[ch,i,3] for i in range(3)]+[minE[ch,3,3]/2]+([minE[ch,i,4] for i in range(3)] if MODE else []); print(ch,'decay exponent of the entries with c:',float(min(I3)))
