# Curated by Paata Ivanisvili
# Independent verification of Lemma 4 of n028_A6 (n = 3, m = 2).  Only the data file (seven polynomials, l_0, entries of the Z_k) is shared
# with the constructor's program.  Differences:
#  * I_1 is built symbolically (variables c, s and the 11 data) from the coordinate-free formulas (2.1), (2.2) with derivatives of
#    |F|^d chi(P/|F|) in R^4; the "explicit form" of Section 4 and the operators P_d, R_d are not used;
#  * the matrices M_1..M_15 are built from the definitions in the text;
#  * the small exact corrections use my own pivots (greedy, largest residual norm first);
#  * positivity: exact determinant of Z_k as a polynomial in c, rigorous isolation of all its complex roots, no root in [j/8,(j+1)/8],
#    and Sylvester's criterion in exact arithmetic at one point of the piece where s is rational.
import json, sys, time
from fractions import Fraction as Fr
import flint
from flint import fmpq, fmpq_poly, fmpz_poly, fmpq_mat, fmpq_mpoly_ctx, arb, ctx as actx
t0=time.time()
fn=sys.argv[1] if len(sys.argv)>1 else __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','code_A','cert32_data.json')
dat=json.load(open(fn)); den=int(dat['den']); zden=int(dat['zden'])
names=('c','s','T','D11','D12','D13','D22','D23','D33','p1','p2','p3','SS')
R=fmpq_mpoly_ctx.get(names,'lex'); g=dict(zip(names,R.gens())); c,s=g['c'],g['s']
one=R.constant(1); zero=R.constant(0)
def q_(a,b=1): return R.constant(fmpq(a,b))
def red(f):
    """reduce modulo s^2 = 1-c^2"""
    out={}
    for e,co in f.to_dict().items():
        k=e[1]//2; r=e[1]%2; b=1
        for j in range(k+1):
            ee=(e[0]+2*j,r)+tuple(e[2:]); v=co*b*(-1)**j; out[ee]=out.get(ee,fmpq(0))+v; b=b*(k-j)//(j+1)
    return R.from_dict({e:v for e,v in out.items() if v!=0})
V=[s,zero,zero]; X=[c]+V            # point (P,V) with |F|=1
def jet(chi,d):
    """value, gradient, Hessian at |F|=1 of sum chi_k P^k |F|^(d-k); d is an fmpq"""
    val=zero; gr=[zero]*4; H=[[zero]*4 for _ in range(4)]
    for k,a in enumerate(chi):
        a=R.constant(a); e=(d-k)/2
        G=one; Gx=[R.constant(2*e)*X[i] for i in range(4)]
        Gxx=[[R.constant(4*e*(e-1))*X[i]*X[j]+(R.constant(2*e) if i==j else zero) for j in range(4)] for i in range(4)]
        p0=c**k; p1=(k*c**(k-1) if k>=1 else zero); p2=(k*(k-1)*c**(k-2) if k>=2 else zero)
        val+=a*p0*G
        for i in range(4):
            gr[i]+=a*(p0*Gx[i]+(p1*G if i==0 else zero))
            for j in range(4):
                H[i][j]+=a*(p0*Gxx[i][j]+(p1*Gx[j] if i==0 else zero)+(p1*Gx[i] if j==0 else zero)+(p2*G if i==0 and j==0 else zero))
    return red(val),[red(x) for x in gr],[[red(x) for x in r] for r in H]
co=lambda k:[fmpq(int(a),den) for a in dat[k]]
h=fmpq(1,2)
Phi=jet(co('phi'),h); Psi=jet(co('psi'),h-2); eta=jet([fmpq(0)]+co('eta1'),h-1); h2=jet(co('eta2'),h-2)
aa=jet(co('a'),h-2); bb=jet(co('b'),h-4); gg=jet(co('g'),h-3)
# data: I_1 = t I_t/(P|F|^(q-1)); take t=1, |F|=1, P=c: P_t=cT, pi=c p, D=c DD, Q=c kappa, S=c SS; then I_1=I_t/c
T=g['T']; p=[g['p1'],g['p2'],g['p3']]; SS=g['SS']
DD=[[g['D11'],g['D12'],g['D13']],[g['D12'],g['D22'],g['D23']],[g['D13'],g['D23'],g['D33']]]
kap=-T-DD[0][0]-DD[1][1]-DD[2][2]
Pt=c*T; pi=[c*x for x in p]; D=[[c*x for x in r] for r in DD]; Q=c*kap; S=c*SS; r3=range(3)
dV=D[0][0]+D[1][1]+D[2][2]; dot=lambda a,b:sum((x*y for x,y in zip(a,b)),zero)
D2=[[dot(D[i],D[j]) for j in r3] for i in r3]; Dpi=[dot(D[i],pi) for i in r3]; DVv=[dot(D[i],V) for i in r3]
delt=lambda f:f[1][0]*Pt+dot(f[1][1:],pi)                 # d_t f(F)
delk=lambda f,k:f[1][0]*pi[k]+dot(f[1][1:],D[k])          # d_k f(F)
N=[[dV*D[i][j]-D2[i][j] for j in r3] for i in r3]; L=[Dpi[i]-dV*pi[i] for i in r3]
kd=lambda i,j:one if i==j else zero
al=[[aa[0]*kd(i,j)+bb[0]*V[i]*V[j] for j in r3] for i in r3]; be=[gg[0]*V[i] for i in r3]
NN=sum((al[i][j]*N[i][j] for i in r3 for j in r3),zero)+dot(be,L)
dtal=[[delt(aa)*kd(i,j)+delt(bb)*V[i]*V[j]+bb[0]*(pi[i]*V[j]+V[i]*pi[j]) for j in r3] for i in r3]
dkal=[[[delk(aa,k)*kd(i,j)+delk(bb,k)*V[i]*V[j]+bb[0]*(D[i][k]*V[j]+V[i]*D[j][k]) for j in r3] for i in r3] for k in r3]
dtbe=[delt(gg)*V[i]+gg[0]*pi[i] for i in r3]; dkbe=[[delk(gg,k)*V[i]+gg[0]*D[i][k] for i in r3] for k in r3]
TT=zero; pipi=dot(pi,pi)
for i in r3:
    TT+=dtbe[i]*L[i]-dkbe[i][i]*(pipi-dV*Pt)
    for k in r3: TT-=dkbe[k][i]*(-pi[k]*pi[i]+D[i][k]*Pt)
    for j in r3:
        TT+=dtal[i][j]*N[i][j]-dkal[i][i][j]*(dV*pi[j]-dot(pi,[D[k][j] for k in r3]))
        for k in r3: TT-=dkal[k][i][j]*(pi[k]*D[i][j]-D[i][k]*pi[j])
gPsi=[delk(Psi,k) for k in r3]
brace=Phi[2][0][0]*(pipi-Pt*dV)+sum((Phi[2][1+i][1+j]*(pi[i]*pi[j]-Pt*D[i][j]) for i in r3 for j in r3),zero) \
  +sum((Phi[2][0][1+i]*(Dpi[i]-dV*pi[i]) for i in r3),zero)-Psi[0]*(dV*dV-sum((D[i][j]*D[i][j] for i in r3 for j in r3),zero)) \
  -sum((gPsi[i]*(V[i]*dV-DVv[i]) for i in r3),zero)
It=Phi[1][0]*Q+brace-eta[0]*(Q-S)-Q*delt(eta)+2*Q*Q*h2[0]-2*Q*S*h2[0]+Q*Q*delt(h2)+2*NN+TT
It=red(It)
I1=R.from_dict({(e[0]-1,)+tuple(e[1:]):v for e,v in It.to_dict().items()})     # division by c (exact: raises if a term has c^0)
assert all(e[0]>=1 for e in It.to_dict())
print('I_1 built: %d terms, degree in the data %d (%.1fs)'%(len(I1),max(sum(e[2:]) for e in I1.to_dict()),time.time()-t0),flush=True)
# ------------- the matrices M_k from the text
u=[DD[0][1],DD[0][2]]; v=[p[1],p[2]]; tau=DD[1][1]+DD[2][2]
G=[[DD[1][1]-q_(1,2)*tau,DD[1][2]],[DD[1][2],DD[2][2]-q_(1,2)*tau]]; vs=[T,DD[0][0],p[0],tau]
sig0=SS-q_(1,2)*dot(p,p); K2=6+T-kap; K3=kap*(1-T)-q_(1,2)*dot(p,p); K5=(1-T)*(8+T)-SS
BB=[[1-T]+p]+[[p[i]]+[2*kd(i,j)-DD[i][j] for j in r3] for i in r3]
M1=[[a*b for b in vs] for a in vs]; uv=[u,v]; M2=[[dot(a,b) for b in uv] for a in uv]; M3=[[sum((G[i][j]*G[i][j] for i in (0,1) for j in (0,1)),zero)]]
ovs=[one]+vs; M4=[[kap*a*b for b in ovs] for a in ovs]
sc=lambda f,M:[[f*x for x in r] for r in M]
def gramB(maps):
    """maps: list of (list of rows in R^4); entry tr(A B A'^T)"""
    out=[]
    for A in maps:
        AB=[[dot(row,[BB[i][j] for i in range(4)]) for j in range(4)] for row in A]
        out.append([sum((dot(r1,r2) for r1,r2 in zip(AB,A2)),zero) for A2 in maps])
    return out
E8=[[[f,zero,zero,zero]] for f in vs]+[[[zero,f,zero,zero]] for f in vs]+[[[zero,zero,u[0],u[1]]],[[zero,zero,v[0],v[1]]]]
A9=[]
for w in (u,v):
    for e in (0,1): A9.append([[w[l] if t==e else zero for t in range(4)] for l in (0,1)])
for f in vs: A9.append([[zero,zero,f,zero],[zero,zero,zero,f]])
A9.append([[zero,zero,G[0][0],G[0][1]],[zero,zero,G[1][0],G[1][1]]])
def sym0(w):
    # linear map x -> (w (x) x'')_0 ; rows = matrix entries (i,j), columns = x_0..x_3
    rows=[]
    for i in (0,1):
        for j in (0,1):
            row=[zero,zero]
            for l in (0,1):
                e=q_(1,2)*(w[i]*kd(j,l)+w[j]*kd(i,l))-(q_(1,2)*w[l] if i==j else zero)
                row.append(e)
            rows.append(row)
    return rows
A10=[sym0(u),sym0(v)]+[[[G[i][j] if t==e else zero for t in range(4)] for i in (0,1) for j in (0,1)] for e in (0,1)]
MM={'A0':M1,'B0':M2,'C0':M3,'A1':M4,'A2':sc(K2,M1),'B2':sc(K2,M2),'C2':sc(K2,M3),'GS':gramB(E8),'GV':gramB(A9),'GW':gramB(A10),
    'Y3':[[K3*BB[i][j] for j in (0,1)] for i in (0,1)],'m7':[[K2*K3]],'u3':[[sig0*K2]],'u4':[[sig0*(1-T)]],'u5':[[kap*K5]]}
assert list(MM)==dat['families']
# parity of an entry under (p1,D12,D13)->-(...): exponent parity; all monomials of an entry must agree
iodd=[names.index(n) for n in ('D12','D13','p1')]
def par(f):
    ps={sum(e[i] for i in iodd)%2 for e in f.to_dict()}
    assert len(ps)<=1; return ps.pop() if ps else None
PAR={}
for k,M in MM.items():
    n=len(M); pr=[0]*n; ref=None
    for i in range(n):
        for j in range(n): assert M[i][j]==M[j][i]
    # parities of rows from entries with row 0 (connected graph)
    pr=[None]*n; pr[0]=0; ch=True
    while ch:
        ch=False
        for i in range(n):
            for j in range(n):
                if pr[i] is not None and pr[j] is None and par(M[i][j]) is not None: pr[j]=(pr[i]+par(M[i][j]))%2; ch=True
    assert None not in pr
    for i in range(n):
        for j in range(n): assert par(M[i][j]) in (None,(pr[i]+pr[j])%2)
    PAR[k]=pr
# linear system: unknown entries x coefficient monomials in the data
ent=[(k,i,j) for k in MM for i in range(len(MM[k])) for j in range(i,len(MM[k]))]
colD={}; mons=set()
for k,i,j in ent:
    d={tuple(e[2:]):v*(1 if i==j else 2) for e,v in MM[k][i][j].to_dict().items()}; colD[k,i,j]=d; mons|=set(d)
def coeffs(f):
    """data monomial -> (parity, fmpq_poly in c)"""
    out={}
    for e,v in f.to_dict().items(): out.setdefault((tuple(e[2:]),e[1]),{})[e[0]]=v
    return {k:fmpq_poly([d.get(i,fmpq(0)) for i in range(max(d)+1)]) for k,d in out.items()}
l0=fmpq_poly([fmpq(int(a),den) for a in dat['l0']]); Cp=fmpq_poly([0,1])
yv=red(Phi[1][0]); yp=fmpq_poly([yv.to_dict().get((i,)+(0,)*12,fmpq(0)) for i in range(12)]); e1=fmpq_poly(co('eta1'))
lin=yp-Cp*e1-Cp*l0
linm=R.from_dict({(i,)+(0,)*12:lin[i] for i in range(lin.degree()+1) if lin[i]!=0})
J=coeffs(red(I1-linm*kap))                                     # must equal c*sum <Z_k,M_k>
for (e,sp),f in J.items(): assert sp==sum(e[i-2] for i in iodd)%2 and f[0]==0
Jc={e:fmpq_poly([f[i+1] for i in range(f.degree())]) for (e,sp),f in J.items()}   # divided by c (and by s if odd)
mons|=set(Jc); mons=sorted(mons); print('monomials in the data: %d, entries: %d'%(len(mons),len(ent)),flush=True)
# own pivots: exact elimination, columns ordered by size (diagonal entries of the larger matrices first)
order=sorted(ent,key=lambda t:(t[1]!=t[2],-len(MM[t[0]]),t)); piv=[]; rows=[]; basis=[]
for key in order:
    vec=dict(colD[key])
    for r,bv in basis:
        if r in vec and vec[r]!=0:
            f=vec[r]
            for e,x in bv.items(): vec[e]=vec.get(e,fmpq(0))-f*x
    vec={e:x for e,x in vec.items() if x!=0}
    if vec:
        r=max(vec,key=lambda e:abs(Fr(int(vec[e].p),int(vec[e].q)))); x=vec[r]; basis.append((r,{e:y/x for e,y in vec.items()})); piv.append(key); rows.append(r)
n=len(piv); B=fmpq_mat(n,n,[colD[k].get(r,fmpq(0)) for r in rows for k in piv]).inv(); print('rank',n,'(my pivots differ from the file:',sorted(map(str,piv))!=sorted(str(tuple(a)) for a in dat['pivots']),')',flush=True)
def isolate(f,lo,hi):
    """True if the polynomial f (fmpq_poly) has no real root in [lo,hi] (rigorous)"""
    z=fmpz_poly([int((f*f.denom())[i].p) for i in range(f.degree()+1)])
    for r,mult in z.complex_roots():
        re,im=r.real,r.imag
        if not im.contains(0): continue
        if re<arb(lo) or re>arb(hi): continue
        return False
    return True
def det_poly(W):
    """fraction-free elimination over Q[c]"""
    n=len(W); W=[r[:] for r in W]; prev=fmpq_poly([1]); sg=1
    for k in range(n-1):
        if W[k][k]==0:
            for i in range(k+1,n):
                if W[i][k]!=0: W[k],W[i]=W[i],W[k]; sg=-sg; break
            else: return fmpq_poly([0])
        for i in range(k+1,n):
            for j in range(k+1,n):
                a=W[i][j]*W[k][k]-W[i][k]*W[k][j]; qv,rv=divmod(a,prev); assert rv==0; W[i][j]=qv
        prev=W[k][k]
    return W[n-1][n-1]*sg
S2=fmpq_poly([1,0,-1]); big=0.0; allok=True; mind={}
assert isolate(lin,fmpq(0),fmpq(1)) and lin(fmpq(1,2))>0; print('y-c eta_1-c l_0 > 0 on [0,1]: True',flush=True)
end=fmpq(0)
for pc in dat['pieces']:
    lo=fmpq(*map(int,pc['lo'])); hi=fmpq(*map(int,pc['hi'])); assert lo==end; end=hi
    Z={t:fmpq_poly([fmpq(int(a),zden) for a in pc['Z'][t[0]]['%d,%d'%(t[1],t[2])]]) for t in ent}
    def resid():
        r={e:Jc.get(e,fmpq_poly([0])) for e in mons}
        for t in ent:
            for e,x in colD[t].items(): r[e]=r[e]-Z[t]*x
        return r
    r=resid(); dg=max(f.degree() for f in r.values())+1
    if dg>0:
        Y=B*fmpq_mat(n,dg,[(r[e][i] if i<=r[e].degree() else fmpq(0)) for e in rows for i in range(dg)])
        for a,t in enumerate(piv):
            f=fmpq_poly([Y[a,i] for i in range(dg)]); Z[t]=Z[t]+f; big=max(big,*[abs(float(arb(f(lo+(hi-lo)*fmpq(i,8))))) for i in range(9)])
    ident=all(f==0 for f in resid().values())
    # a rational point of the unit circle in the piece
    pt=None
    for b in range(2,60):
        for a in range(1,b):
            cc=fmpq(b*b-a*a,b*b+a*a)
            if lo<cc<hi: pt=(cc,fmpq(2*a*b,a*a+b*b)); break
        if pt: break
    if pt is None: raise SystemExit('no rational point')
    ok=ident; degs=[]
    for k in MM:
        m=len(MM[k]); pr=PAR[k]; ZZ=[[Z[k,min(i,j),max(i,j)] for j in range(m)] for i in range(m)]
        W=[[ZZ[i][j]*(S2 if (pr[i] or pr[j]) else 1) for j in range(m)] for i in range(m)]
        d=det_poly(W)
        for _ in range(sum(pr)): d,rv=divmod(d,S2); assert rv==0
        degs.append(d.degree()); nr=isolate(d,lo,hi) if d.degree()>0 else d[0]!=0
        A=[[ZZ[i][j](pt[0])*(pt[1] if pr[i]!=pr[j] else 1) for j in range(m)] for i in range(m)]
        syl=all(fmpq_mat(q,q,[A[i][j] for i in range(q) for j in range(q)]).det()>0 for q in range(1,m+1))
        if not (nr and syl): ok=False; print('  PROBLEM',k,'root-free:',nr,'Sylvester:',syl)
    allok&=ok
    print('piece [%s,%s]: identity exact: %s; all 15 matrices positive definite: %s; largest determinant degree %d (%.0fs)'%(lo,hi,ident,ok,max(degs),time.time()-t0),flush=True)
assert end==1
print('largest correction %.2e'%big); print('INDEPENDENTLY VERIFIED' if allok else 'NOT VERIFIED')
