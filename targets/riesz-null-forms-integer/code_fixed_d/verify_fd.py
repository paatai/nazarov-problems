# Curated by Paata Ivanisvili
"""Rigorous verification of (A3)_d for a kernel B=VL of order s=2H-1 in ONE dimension d (exact rational and ball arithmetic, python-flint).
L=sum_{k<=K}(D/(PQ))^k sum beta_k(u,v)e(u,v), u>v>=0 in (1/2)Z, u+v<=H+k, K arbitrary; json file with s, d, K, beta.   usage: verify_fd.py file.json [R1] [processes] [terms of Stirling's series, default 30]
Notation: z=x_l+i eta, x_l=(l-1)/2, Delta=d/2+1, lam=d/2-1, w=z-K, y=conj(z)+Delta+K, g(t)=Gamma(t+1/2)/Gamma(t), gam=g(w)g(y-1/2). Then for all l>=0, tau=2 eta != 0
  b_l(tau)=2 pi^{d/2} tau eta |Gamma(w)/Gamma(y)|^2 pi^{[d odd]/2} Phi_l(eta),  Phi=eta^{-1}(Im S_A+kap Im(S_B gam)+|gam|^2 Im S_C), kap=1 (d even), 1/pi (d odd).
Part 1: exact linear conditions.  Part 2: |z|<=R1, every l, all eta>=0.  Part 3: |z|>=R1, Re z>=-1/2, all directions, including infinity (l a real variable)."""
import sys, time, json
from fractions import Fraction as Fr
from math import comb, factorial
from multiprocessing import Pool
from flint import fmpq, fmpq_poly, arb, acb, arb_poly, acb_series, arb_mat, ctx
ctx.prec=260
fn=sys.argv[1]; R1=int(sys.argv[2]) if len(sys.argv)>2 else 300; NP=int(sys.argv[3]) if len(sys.argv)>3 else 8
J_=json.load(open(fn)); s=Fr(J_['s']); d=J_['d']; K=J_['K']; H=(s+1)/2; HALF=Fr(1,2); T0=time.time()
beta={(k,Fr(u),Fr(v)):Fr(b) for k,u,v,b in J_['beta']}
q_=lambda x: fmpq(Fr(x).numerator,Fr(x).denominator); A_=lambda x: arb(q_(x))
Delta=Fr(d,2)+1; lam=Fr(d,2)-1; KAP=arb(1) if d%2==0 else 1/arb.pi()
# ---------------------------------------------------------------- Part 1
def part1():
    B={}
    for (k,u,v),be in beta.items():
        assert 0<=k<=K and u>v>=0 and u+v<=H+k and u.denominator in (1,2) and v.denominator in (1,2)
        c=1-u-v; E={}
        for a,b,sg in ((u-H,v-H,1),(v-H,u-H,-1)):
            for key,x in (((a,b,c),sg*(a-b)),((a+1,b,c-1),sg*c),((a,b+1,c-1),-sg*c)): E[key]=E.get(key,0)+x
        for _ in range(k):
            N={}
            for (a,b,c_),x in E.items():
                for (i,j,l),y in (((1,-1,0),1),((-1,1,0),1),((-1,-1,2),1),((0,0,0),-2),((-1,0,1),-2),((0,-1,1),-2)): N[(a+i,b+j,c_+l)]=N.get((a+i,b+j,c_+l),0)+x*y
            E=N
        for key,x in E.items(): B[key]=B.get(key,0)+be*x
    B={k:v for k,v in B.items() if v}; assert all(B.get((b,a,c))==x for (a,b,c),x in B.items()); S={}
    for (a,b,c),x in B.items():
        for key in ((a,b,c),(a,c,b),(c,a,b)): S[key]=S.get(key,0)+x
    S={k:v for k,v in S.items() if v}; ps={}; cB=2*(s-1)
    for t in range(3):
        for key,x in (((1-H,-H,Fr(0)),cB/2),((-H,1-H,Fr(0)),cB/2),((-H,-H,Fr(1)),-cB/2)): key=key[t:]+key[:t]; ps[key]=ps.get(key,0)+x
    assert S==ps, 'vertex sum'
    for k in range(K+1):
        assert sum(b for (kk,u,v),b in beta.items() if kk==k and v==0)==0
        assert beta.get((k,HALF,Fr(0)),0)==sum(b for (kk,u,v),b in beta.items() if kk==k and v==HALF)
    print(f'Part 1: s={s}, d={d}: {len(beta)} coefficients; vertex sum = {cB} p_s; (E1), (E2) hold exactly.',flush=True)
# ---------------------------------------------------------------- constants
def gam_(t):                        # Gamma(t)=r*sqrt(pi)^f, t in (1/2)Z, t not a pole
    if t.denominator==1: assert t>0; return Fr(factorial(int(t)-1)),0
    r=Fr(1); q=HALF
    while q<t: r*=q; q+=1
    while q>t: q-=1; r/=q
    return r,1
def rf(x,n):
    r=Fr(1)
    for j in range(n): r*=x+j
    return r
def coef(k,u,v):                    # sigma_k Gamma(Delta+k-u-v)/Gamma(u+v-1) divided by sqrt(pi)^{[d odd]}, for S_B also divided by kap: rational
    if (u+v).denominator==1 and u+v<=1: return Fr(0)
    a,fa=gam_(Delta+k-u-v); b,fb=gam_(u+v-1); f=fa-fb
    if d%2==0: assert f==0
    else: assert f==(1 if (u+v).denominator==1 else -1)
    return Fr(-4)**k*rf(Fr(d-1,2),k)*a/b
CF={key:b*coef(*key) for key,b in beta.items()}; CF={k_:c for k_,c in CF.items() if c}
def conn_num(k,i): return (rf(Fr(-k),i)/factorial(i))*rf(lam,k)/rf(2*lam,2*k)      # constant factor of a_{l,k,i}
def conn(l,k,i):                    # P_l^{(d)}=sum_i a_{l,k,i} P_{l-2i}^{(d+2k)}
    r=conn_num(k,i)*(l+lam+k-2*i)*rf(2*lam+l,2*k-2*i)
    for q in range(2*i): r*=l-q
    return r/rf(lam+l-i,k+1)
UV=sorted({u for k,u,v in CF}|{v for k,u,v in CF})
# ---------------------------------------------------------------- Part 2
E_=fmpq_poly([0,1])
def m(p,q): return (p[0]*q[0]-E_*p[1]*q[1],p[0]*q[1]+p[1]*q[0])
def lin(c,sg): return (fmpq_poly([q_(c)]),fmpq_poly([sg]))
ONE=(fmpq_poly([1]),fmpq_poly([0]))
def g_ser(x0,sg,ball,order):        # g(x0+sg*i*(ball+t)) as a power series in t
    z=acb_series([acb(x0,sg*ball),acb(0,sg)],prec=order); return (z+acb(arb(1)/2)).lgamma()-z.lgamma()
def line(l):
    x=Fr(l-1,2); top2=Fr(R1*R1)-x*x
    if top2<=0: return (l,0,None)
    M=12; W0=[ONE]; W1=[ONE]; nmax=int(2*K+max(UV))+2
    for t in range(nmax): W0.append(m(W0[-1],lin(x-K+t,1))); W1.append(m(W1[-1],lin(x-K+HALF+t,1)))
    def Rbar(start,n):              # prod_{t<n}(conj z+start+t) = (..)-i eta
        p=ONE
        for t in range(n): p=m(p,lin(x+start+t,-1))
        return p
    PQ={}
    def pq(k,i,u):
        key=(k-i,i,u)
        if key not in PQ:
            if u.denominator==1: a=W0[int(K-i+u)]; b=Rbar(Delta+k-i-u,int(K-k+i+u))
            else: a=W1[int(K-i+u-HALF)]; b=Rbar(Delta+k-i-u,int(K-k+i+u-HALF))
            PQ[key]=m(a,b)
        return PQ[key]
    cj=lambda p:(p[0],-p[1]); z0=fmpq_poly([0]); SA=[z0,z0]; SB=[z0,z0]; SC=[z0,z0]; an={(k,i):conn(l,k,i) for k in range(K+1) for i in range(k+1) if 2*i<=l}
    acc={}                          # group by (k,i,v): sum over u
    for (k,u,v),c in CF.items():
        for i in range(k+1):
            if 2*i<=l:
                cu,cv=u.denominator==1,v.denominator==1; cc=q_(c*an[(k,i)])
                if cc==0: continue
                if cu==cv: key=(k,i,v,'A' if cu else 'C'); a=pq(k,i,u); 
                elif cv: key=(k,i,v,'B'); a=pq(k,i,u)
                else: key=(k,i,u,'B'); a=pq(k,i,v); cc=-cc
                t=acc.get(key,(z0,z0)); acc[key]=(t[0]+cc*a[0],t[1]+cc*a[1])
    for (k,i,v,ty),t in acc.items():
        p=m(cj(pq(k,i,v)),t); S={'A':SA,'B':SB,'C':SC}[ty]; S[0]=S[0]+p[0]; S[1]=S[1]+p[1]
    BA,BC=SA[1],SC[1]; N=ONE; Db=ONE; D2=fmpq_poly([1]); yy=x-K
    for t in range(K+1): N=m(N,lin(yy+t,1)); Db=m(Db,lin(yy+t+HALF,-1)); D2=D2*(fmpq_poly([q_((yy+t+HALF)**2)])+E_)
    N2=N[0]*N[0]+E_*N[1]*N[1]; X=m(m((SB[0],SB[1]),N),Db); sing=l in range(0,2*K+1,2); a1=yy+K+1; a2=x+Delta+K-HALF
    if sing:                        # kap X1(0)+g(a1)g(a2)N2(0)BC(0)=0, X0(0)=0
        r1,f1=gam_(a1+HALF); r2,f2=gam_(a1); r3,f3=gam_(a2+HALF); r4,f4=gam_(a2); f=f1-f2+f3-f4; assert f==(0 if d%2==0 else -2)
        assert X[0][0]==0 and D2[0]==0 and X[1][0]+q_(r1/r2*r3/r4)*N2[0]*BC[0]==0
    sq=fmpq_poly([0,0,1]); F=lambda p: arb_poly(p(sq)); sc=max([abs(c) for c in (BA*D2).coeffs()]+[fmpq(1)]); isc=1/sc
    a_=F(BA*D2*isc); x0=F(X[0]*isc); x1=F(X[1]*isc); c_=F(N2*BC*isc); X1a=A_(a1); X2a=A_(a2)
    def ser(ball,order): return (g_ser(X1a,1,ball,order)+g_ser(X2a,-1,ball,order)).exp()
    def low(al,be):
        c=A_((al+be)/2); hh=A_((be-al)/2); ball=c+hh*arb(0,1); ctr=ser(c,M); wid=ser(ball,M+1); hp=[arb(1)]
        for j in range(M): hp.append(hp[-1]*hh)
        re=arb_poly([ctr[j].real*hp[j] for j in range(M)]+[wid[M].real*hp[M]]); im=arb_poly([ctr[j].imag*hp[j] for j in range(M)]+[wid[M].imag*hp[M]]); sh=arb_poly([c,hh])
        p=sh*a_(sh)+KAP*(sh*x1(sh)*re+x0(sh)*im)+(re*re+im*im)*sh*c_(sh); co=p.coeffs()
        return co[0]-sum((abs(z) for z in co[1:]),arb(0)),co[0]
    def low0(be):
        hh=A_(be); ctr=ser(arb(0),M); wid=ser(hh*arb(0,1),M+1); re=arb_poly([ctr[j].real if j%2==0 else arb(0) for j in range(M)]+[wid[M].real]); im1=arb_poly([ctr[j+1].imag if j%2==0 else arb(0) for j in range(M-1)]+[wid[M].imag]); et=arb_poly([0,1])
        p=a_+KAP*(x1*re+x0*im1)+(re*re+et*et*im1*im1)*c_; k=2 if sing else 0; co=p.coeffs(); return co[k]-sum((abs(z)*hh**(i-k) for i,z in enumerate(co) if i>k),arb(0)),co[k]
    top=Fr(int(float(top2)**.5*1000)+2,1000); assert top*top>=top2; be=Fr(1,8); cnt=0
    while True:
        L,v=low0(be); cnt+=1
        if L>0: break
        be/=2
        if be<Fr(1,2**24): return (l,-1,f'eta=0: {v}')
    st=[]; x_=be
    while x_<top: x2=min(x_+max(Fr(1,2),x_/6),top); st.append((x_,x2)); x_=x2
    while st:
        al,b2=st.pop(); L,v=low(al,b2); cnt+=1
        if L>0: continue
        if b2-al<Fr(1,2**22): return (l,-1,f'eta in [{float(al)},{float(b2)}]: {L}, {v}')
        mid=(al+b2)/2; st+=[(al,mid),(mid,b2)]
    return (l,cnt,None)
def part2():
    tot=0; nl=2*R1+2
    with Pool(NP) as pool:
        for l,c,msg in pool.imap_unordered(line,range(nl+1),chunksize=4):
            if c<0: pool.terminate(); raise SystemExit(f'Part 2 fails: s={s} d={d} l={l}: {msg}')
            tot+=c
    print(f'Part 2: |z|<={R1}, l=0,...,{nl}: Phi>0 ({tot} intervals). {time.time()-T0:.0f}s',flush=True)
# ---------------------------------------------------------------- Part 3
def part3():
    from math import comb as C_
    # S as matrices s[a][b] of conj(z)^a z^b, multiplied by PI(l)=prod_{j=-K}^{K}(lam+l+j), l=z+conj z+1
    dg=int(2*max(u+v for k,u,v in CF)+4*K)+6; P1=lambda cs: cs
    def polymul(a,b):
        r=[fmpq(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            if x!=0:
                for j,y in enumerate(b): r[i+j]+=x*y
        return r
    def rise(start,n):              # prod_{t<n}(X+start+t)
        p=fmpq_poly([1])
        for t in range(n): p=p*fmpq_poly([q_(start+t),1])
        return p
    def pz(k,i,u): return rise(Fr(-K),int(K-i+u)) if u.denominator==1 else rise(Fr(-K)+HALF,int(K-i+u-HALF))      # p_u(z)
    def qz(k,i,u): return rise(Delta+k-i-u,int(K-k+i+u)) if u.denominator==1 else rise(Delta+k-i-u,int(K-k+i+u-HALF)) # q_u(conj z)
    n=dg; grp={}
    for (k,u,v),c in CF.items():
        cu,cv=u.denominator==1,v.denominator==1; ty='A' if cu and cv else 'C' if not cu and not cv else 'B'; uu,vv,cc=(u,v,c) if (cv or ty=='C') else (v,u,-c)
        for i in range(k+1):
            f=pz(k,i,uu)*qz(k,i,vv); h=qz(k,i,uu)*pz(k,i,vv)       # f(z)*h(conj z)
            G=grp.setdefault((k,i,ty),{}); hl=h.coeffs(); fl=f.coeffs(); cq=q_(cc)
            for a,x in enumerate(hl):
                if x!=0:
                    row=G.setdefault(a,[fmpq(0)]*(n+1)); y=x*cq
                    for b,t in enumerate(fl):
                        if t!=0: row[b]+=y*t
    def timesl(G,c):                # multiply by (l+c)=(z+conj z+1+c)
        R={}
        for a,row in G.items():
            r=R.setdefault(a,[fmpq(0)]*(n+1)); r1=R.setdefault(a+1,[fmpq(0)]*(n+1)); cc=q_(1+c)
            for b,x in enumerate(row):
                if x!=0: r[b]+=cc*x; r[b+1]+=x; r1[b]+=x
        return R
    ST={'A':{},'B':{},'C':{}}
    for (k,i,ty),G in grp.items():
        c0=q_(conn_num(k,i)); 
        for f in [lam+k-2*i]+[Fr(-q) for q in range(2*i)]+[2*lam+q for q in range(2*k-2*i)]+[lam+j for j in range(-K,K+1) if not (-i<=j<=k-i)]: G=timesl(G,Fr(f))
        for a,row in G.items():
            r=ST[ty].setdefault(a,[fmpq(0)]*(n+1))
            for b,x in enumerate(row): r[b]+=c0*x
    # expansion of gam
    JJ=int(sys.argv[4]) if len(sys.argv)>4 else 30; KS=(JJ+1)//2+1; J=JJ
    def bern(nn):
        A=[Fr(0)]*(nn+1)
        for m_ in range(nn+1):
            A[m_]=Fr(1,m_+1)
            for j in range(m_,0,-1): A[j-1]=j*(A[j-1]-A[j])
        return A[0]
    B2=[None]+[bern(2*k) for k in range(1,KS+1)]; ck=[None]+[B2[k]*(Fr(2)**(1-2*k)-2)/(2*k*(2*k-1)) for k in range(1,KS)]; Je=2*KS-1; assert Je>=J
    def expser(c,N):
        a=[Fr(0)]*N
        for k in range(1,KS):
            if 2*k-1<N: a[2*k-1]=c[k]
        e=[Fr(1)]+[Fr(0)]*(N-1)
        for m_ in range(1,N): e[m_]=sum(j*a[j]*e[m_-j] for j in range(1,m_+1))/m_
        return e
    rho=expser(ck,Je); rhoa=expser([None]+[abs(x) for x in ck[1:]],Je)
    def binser(al,c,N):             # (1+c X)^al
        r=[Fr(1)]
        for m_ in range(1,N): r.append(r[-1]*(al-m_+1)/m_*c)
        return r
    def shifted(c,N,rh,maj):        # g(X^{-1}+c)/X^{-1/2} = sum rho_j X^j (1+cX)^{1/2-j}; maj: majorant with (1-|c|X)^{-1/2-j}
        r=[Fr(0)]*N
        for j in range(min(N,Je)):
            b=binser(-HALF-j,-abs(c),N-j) if maj else binser(HALF-j,c,N-j)
            for i,x in enumerate(b): r[i+j]+=rh[j]*x
        return r
    c1=Fr(-K); c2=Delta+K-HALF; al1=shifted(c1,J,rho,False); al2=shifted(c2,J,rho,False); t0=1/arb(R1)
    # errors: |g(z+c)/z^{1/2}-sum_{n<J}al_n z^{-n}| <= CE r^{-J} for |z|=r>=0.466 R1 (the disc argument needs this larger region), Re z>=-1/2 or in the discs
    def errc(c):
        r0=arb(466)/1000*R1; t=1/r0; ac=abs(A_(c)); assert ac*t<arb(1)/2
        full=sum((A_(rhoa[j])*t**j*(1-ac*t)**(-arb(j)-arb(1)/2) for j in range(Je)),arb(0)); part=sum((A_(x)*t**i for i,x in enumerate(shifted(c,J,rhoa,True))),arb(0)); tail=(full-part)/t**J
        # Stirling remainder at w=z+c, |w|>=r-|c|>=r/2, Re w>=-1/2-K : cos(arg/2)^2>=1/2-(1/2+K)/(2|w|)
        rw=r0-ac; h2=(1-(arb(1)/2+K)/rw)/2; CR=(2+arb(2)**(1-2*KS))*abs(A_(B2[KS]))/(2*KS*(2*KS-1))/h2**KS; tw=1/rw
        lamb=sum((abs(A_(ck[k]))*tw**(2*k-1) for k in range(1,KS)),arb(0)); st=(lamb.exp()-sum((A_(rhoa[j])*tw**j for j in range(Je)),arb(0)))/tw**Je+lamb.exp()*CR*(CR*tw**Je).exp()
        return tail+st*(1+ac*t).sqrt()*(1/(1-ac*t))**Je*t**(Je-J)
    e1=errc(c1); e2=errc(c2); m1=sum((abs(A_(x))*t0**i for i,x in enumerate(al1)),arb(0)); m2=sum((abs(A_(x))*t0**i for i,x in enumerate(al2)),arb(0)); d1=sum((i*abs(A_(x))*t0**i for i,x in enumerate(al1)),arb(0)); d2=sum((i*abs(A_(x))*t0**i for i,x in enumerate(al2)),arb(0)); tJ=t0**J
    over=sum((abs(A_(al1[i]*al2[j]))*t0**(i+j-J)*(1+i+j) for i in range(J) for j in range(J) if i+j>=J),arb(0)); f=arb(5)/2*(arb(1000)/466)**J
    # gam/r = sum_{i+j<J} al1_i al2_j z^{-i} conj(z)^{-j} + Eg,  |Eg|<=Eg0 r^{-J}, |Im Eg|/sin(phi)<=Eg1 r^{-J}
    Eg0=over+m1*e2+m2*e1+e1*e2*tJ; Eg1=over+f*(m1*e2+m2*e1)+d1*e2+d2*e1+2*f*e1*e2*tJ
    U={-1:fmpq_poly([0]),0:fmpq_poly([1])}; X2=fmpq_poly([0,2]); NU=2*n+4*J+10
    for k in range(1,NU): U[k]=X2*U[k-1]-U[k-2]
    def sinr(mm): return U[mm-1] if mm>=0 else -U[-mm-1]             # sin(mm phi)/sin(phi)
    Tch={0:fmpq_poly([1]),1:fmpq_poly([0,1])}
    for k in range(2,J+2): Tch[k]=X2*Tch[k-1]-Tch[k-2]
    ents={ty:[(a,b,x) for a,row in ST[ty].items() for b,x in enumerate(row) if x!=0] for ty in ST}
    DEG=max([a+b-1 for a,b,x in ents['A']]+[a+b for a,b,x in ents['B']]+[a+b+1 for a,b,x in ents['C']])
    ECUT=JJ+16; z0=fmpq_poly([0]); PA=[z0]*(ECUT+1); PB=[z0]*(ECUT+1); err=arb(0)
    byA={}
    for a,b,x in ents['A']: byA[(DEG-(a+b-1),b-a)]=byA.get((DEG-(a+b-1),b-a),fmpq(0))+x
    for (e,mm),x in byA.items():
        if e<=ECUT: PA[e]+=x*sinr(mm)
        else: err+=abs(arb(x))*abs(mm)*t0**e
    byB={}
    for a,b,x in ents['B']: byB[(DEG-(a+b),b-a)]=byB.get((DEG-(a+b),b-a),fmpq(0))+x
    gg={}
    for i in range(J):
        for j in range(J-i): gg[(i+j,j-i)]=gg.get((i+j,j-i),fmpq(0))+q_(al1[i]*al2[j])
    for (e,mm),x in byB.items():
        for (o,dm),y in gg.items():
            if e+o<=ECUT: PB[e+o]+=x*y*sinr(mm+dm)
            else: err+=KAP*abs(arb(x*y))*(abs(mm)+abs(dm))*t0**(e+o)
        err+=KAP*abs(arb(x))*t0**(e+J)*(abs(mm)*Eg0+Eg1)
    tt=[sum(al1[i]*al2[k-i] for i in range(k+1)) for k in range(J)]; hh_={}
    for i in range(J):
        for j in range(J-i): hh_[(i+j,abs(i-j))]=hh_.get((i+j,abs(i-j)),fmpq(0))+q_(tt[i]*tt[j])
    restT=sum((abs(A_(tt[i]*tt[j]))*t0**(i+j-J) for i in range(J) for j in range(J) if i+j>=J),arb(0)); mT=sum((abs(A_(x))*t0**i for i,x in enumerate(tt)),arb(0))
    # |gam|^2/r^2=|T|^2, T=A1(1/z)A2(1/z) up to the error EgT r^{-J}
    overT=sum((abs(A_(al1[i]*al2[j]))*t0**(i+j-J) for i in range(J) for j in range(J) if i+j>=J),arb(0)); EgT=overT+m1*e2+m2*e1+e1*e2*tJ; E2=restT+2*mT*EgT+EgT*EgT*tJ
    byC={}
    for a,b,x in ents['C']: byC[(DEG-(a+b+1),b-a)]=byC.get((DEG-(a+b+1),b-a),fmpq(0))+x
    for (e,mm),x in byC.items():
        for (o,dm),y in hh_.items():
            if e+o<=ECUT: PA[e+o]+=x*y*sinr(mm)*Tch[dm]
            else: err+=abs(arb(x*y))*abs(mm)*t0**(e+o)
        err+=abs(arb(x))*abs(mm)*t0**(e+J)*E2
    if d%2==0: PA=[a+b for a,b in zip(PA,PB)]; PB=[z0]*(ECUT+1)
    e00=0
    while PA[e00]==0 and PB[e00]==0: e00+=1          # exact cancellation of the leading terms
    PA=PA[e00:]; PB=PB[e00:]; NE=len(PA); err=err*arb(R1)**e00
    nc=max([p.degree() for p in PA+PB])+1; G=arb_mat(nc,NE)
    for e in range(NE):
        for j in range(nc): G[j,e]=arb(PA[e][j])+KAP*arb(PB[e][j])
    lead=max(abs(float((arb(PA[0](fmpq(i,8)))+KAP*arb(PB[0](fmpq(i,8)))).mid())) for i in range(9)); isc=1/arb(lead); G=G*isc; err=err*isc
    print(f'   Part 3 prepared: DEG={DEG}-{e00} nc={nc} error {float(err.upper()):.2e} lead {lead:.3e} Eg0 {float(Eg0.upper()):.1e} Eg1 {float(Eg1.upper()):.1e} E2 {float(E2.upper()):.1e} time {time.time()-T0:.0f}s',flush=True)
    import os
    if os.environ.get('DBG'):
        for c_ in (0.0,0.2,0.5,0.8,0.95,1.0): print('   P_0(c) at',c_,float(sum((G[i,0]*arb(c_)**i for i in range(nc)),arb(0)).mid()), 'eps=1/R1:',float(sum((G[i,j]*arb(c_)**i/arb(R1)**j for i in range(nc) for j in range(NE)),arb(0)).mid()),flush=True)
        raise SystemExit
    cache={}
    def shift(nn,c,dd_):
        key=(nn,c,dd_)
        if key not in cache:
            A=arb_mat(nn,nn); cc=A_(c); dd=A_(dd_); pc=[arb(1)]; pd=[arb(1)]
            for i in range(nn): pc.append(pc[-1]*cc); pd.append(pd[-1]*dd)
            for i in range(nn):
                for j in range(i+1): A[j,i]=C_(i,j)*pc[i-j]*pd[j]
            cache[key]=A
        return cache[key]
    # corner c=0, eps=0: all monomials c^i eps^e of F have i+e>=W (exact).  Chart 1: c=kappa*eps, -1/2<=kappa<=KP, divide by eps^W.  Chart 2: eps=mu*c, 0<=mu<=1/KP, divide by c^W.
    W=min(i+e for e in range(NE) for i in range(nc) if PA[e][i]!=0 or PB[e][i]!=0); KP=30
    def matrix(ex):
        M={}
        for e in range(NE):
            for i in range(nc):
                if PA[e][i]!=0 or PB[e][i]!=0: k=ex(i,e); M[k]=M.get(k,arb(0))+G[i,e]
        A=arb_mat(max(k[0] for k in M)+1,max(k[1] for k in M)+1); assert min(min(k) for k in M)>=0
        for k,x in M.items(): A[k[0],k[1]]=x
        return A
    errW=err*arb(R1)**W
    def cover(GG,x0,x1,y0,y1,er,px,py,name,skip):
        nx,ny=GG.nrows(),GG.ncols(); st=[(x0+(x1-x0)*Fr(i,px),x0+(x1-x0)*Fr(i+1,px),y0+(y1-y0)*Fr(j,py),y0+(y1-y0)*Fr(j+1,py)) for i in range(px) for j in range(py)]; cnt=0; mn=None
        while st:
            a,b,c,dd=st.pop()
            if skip(a,b,c,dd): continue
            S=shift(nx,(a+b)/2,(b-a)/2)*GG*shift(ny,(c+dd)/2,(dd-c)/2).transpose(); tot=arb(0)
            for i in range(nx):
                for j in range(ny):
                    if i or j: tot+=abs(S[i,j])
            cnt+=1; low=S[0,0]-tot-er(c)
            if low>0: f_=float(S[0,0].mid()); mn=f_ if mn is None else min(mn,f_); continue
            if b-a<(x1-x0)*Fr(1,2**22): raise SystemExit(f'Part 3 fails: s={s} d={d} {name} at {float(a)},{float(c)}: {S[0,0]}')
            gx=sum((abs(S[i,0]) for i in range(1,nx)),arb(0)); gy=sum((abs(S[0,j]) for j in range(1,ny)),arb(0))
            if gx>gy: st+=[(a,(a+b)/2,c,dd),((a+b)/2,b,c,dd)]
            else: st+=[(a,b,c,(c+dd)/2),(a,b,(c+dd)/2,dd)]
        return cnt,mn
    n1,m1_=cover(matrix(lambda i,e:(i,i+e-W)),Fr(-1,2),Fr(KP),Fr(0),Fr(1,R1),(lambda c:errW),16,1,'chart 1',lambda a,b,c,dd:False)
    n2,m2_=cover(matrix(lambda i,e:(e,i+e-W)),Fr(0),Fr(1,KP),Fr(0),Fr(1),(lambda c:errW/arb(KP)**W if c<=Fr(KP,R1) else err/A_(c)**W),1,16,'chart 2',lambda a,b,c,dd:a*c>Fr(1,R1))
    print(f'Part 3: |z|>={R1}: Phi>0 up to infinity (weight {W} at the corner; charts with {n1}, {n2} rectangles; error/eps^{W} {float(errW.upper()):.1e}; smallest centre values {m1_:.2g}, {m2_:.2g}). {time.time()-T0:.0f}s',flush=True)
if __name__=='__main__':
    part1(); part3(); part2(); print(f'ALL CHECKS PASSED: (s,d)=({s},{d})',flush=True)
