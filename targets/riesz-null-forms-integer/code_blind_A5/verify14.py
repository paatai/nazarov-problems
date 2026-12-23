# Curated by Paata Ivanisvili
"""Rigorous verification for the form of order 14 in form14.json (exact rational arithmetic and ball arithmetic).
Part 1 (exact): L has the structure stated in common.py; vertex sum of VL = 26 p_14; sum_u beta_k(u,0)=0; beta_k(1/2,0)=sum_u beta_k(u,1/2).
Part 2: for every w=r e^{i phi}, r>=R0, Re w>=-5/2, Im w>=0:  Phi(w):=(Im S_A+pi^{-1/2} Im(S_B g))/Im w >= DELTA r^{21/2}.
Part 3: for n=0,...,2R0+5, w=(n-5)/2+i eta, 0<=eta, |w|<=R0:  Phi(w)>0 (n odd or n>=6), Phi>0 after removing the removable singularity (n=0,2,4).
Together: m_n(tau)>0 for all n>=0 and tau != 0, with uniform lower bounds."""
import sys, time
from common import *
from flint import fmpq, fmpq_poly, arb, acb, arb_poly, acb_series, ctx, fmpz
ctx.prec=160; R0=int(sys.argv[1]) if len(sys.argv)>1 else 16
q_=lambda x: fmpq(x.numerator,x.denominator); T0=time.time(); beta=load()

# ---------------------------------------------------------------- Part 1
def part1():
    B={}
    def put(a,b,c,x):
        if x: B[(a,b,c)]=B.get((a,b,c),0)+x
    for (k,u,v),be in beta.items():
        assert k in (0,1,2) and u>v>=0 and u+v<=H and (u.denominator,v.denominator) in ((1,1),(1,2),(2,1)); assert k==0 or v in (0,HALF)
        c=1-u-v; E={}
        for a,b,sg in ((u-H,v-H,1),(v-H,u-H,-1)):              # V(P^aQ^bR^c)=(a-b)P^aQ^bR^c+c(P-Q)P^aQ^bR^{c-1}
            for key,x in (((a,b,c),sg*(a-b)),((a+1,b,c-1),sg*c),((a,b+1,c-1),-sg*c)): E[key]=E.get(key,0)+x
        for _ in range(k):                                      # V commutes with multiplication by D/(PQ)
            N={}
            for (a,b,c_),x in E.items():
                for (i,j,l),y in (((1,-1,0),1),((-1,1,0),1),((-1,-1,2),1),((0,0,0),-2),((-1,0,1),-2),((0,-1,1),-2)): N[(a+i,b+j,c_+l)]=N.get((a+i,b+j,c_+l),0)+x*y
            E=N
        for (a,b,c_),x in E.items(): put(a,b,c_,be*x)
    B={k:v for k,v in B.items() if v}; assert all(B.get((b,a,c))==x for (a,b,c),x in B.items())
    S={}                                                        # B(P,Q,R)+B(P,R,Q)+B(Q,R,P)
    for (a,b,c),x in B.items():
        for key in ((a,b,c),(a,c,b),(c,a,b)): S[key]=S.get(key,0)+x
    S={k:v for k,v in S.items() if v}
    ps={}                                                       # 26 p_s, p_s=1/2[(P+Q-R)(PQ)^{-H}+...]
    for t in range(3):
        for key,x in (((1-H,-H,Fr(0)),13),((-H,1-H,Fr(0)),13),((-H,-H,Fr(1)),-13)): 
            key=key[t:]+key[:t]; ps[key]=ps.get(key,0)+x
    assert S==ps, 'vertex sum'
    for k in (0,1,2):
        assert sum(b for (kk,u,v),b in beta.items() if kk==k and v==0)==0
        assert beta.get((k,HALF,Fr(0)),0)==sum(b for (kk,u,v),b in beta.items() if kk==k and v==HALF)
    print(f'Part 1: {len(beta)} coefficients, |beta|<={float(max(map(abs,beta.values()))):.1f}; vertex sum of VL = 26 p_14 (identity between {len(S)} monomials); all linear conditions hold exactly.',flush=True)
SA,SB=polys(beta)
KAP=1/arb.pi().sqrt()

# ---------------------------------------------------------------- Part 2: r>=R0. h=cos(phi/2), eps=r^{-1/2}
def cheb(nmax):                     # U_n(h) as rational polynomials, U_{-1}=0, U_{-n-2}=-U_n
    U={-1:fmpq_poly([0]),0:fmpq_poly([1])}; X=fmpq_poly([0,2])
    for n in range(1,nmax+1): U[n]=X*U[n-1]-U[n-2]
    for n in range(0,nmax+1): U[-n-2]=-U[n]
    return U
def bern(m): return fmpq.bernoulli(m) if hasattr(fmpq,'bernoulli') else None
B2=[None,Fr(1,6),Fr(-1,30),Fr(1,42),Fr(-1,30),Fr(5,66),Fr(-691,2730)]
KS,J=6,11                           # Stirling: terms k<KS, remainder O(|w|^{1-2KS}); J=2KS-1
ck=[None]+[B2[k]*(Fr(2)**(1-2*k)-2)/(2*k*(2*k-1)) for k in range(1,KS)]          # log g = (1/2)log w + sum c_k w^{1-2k} + R
def expser(c,N):                    # Taylor coefficients of exp(sum c_k t^{2k-1}) up to t^{N-1}
    a=[Fr(0)]*N
    for k in range(1,KS):
        if 2*k-1<N: a[2*k-1]=c[k]
    e=[Fr(1)]+[Fr(0)]*(N-1)
    for m in range(1,N): e[m]=sum(j*a[j]*e[m-j] for j in range(1,m+1))/m
    return e
rho=expser(ck,J)
cmin=-arb(5)/(2*R0); hmin=((1+cmin)/2).sqrt(); sec2=1/hmin**2
CR=(2+arb(2)**(1-2*KS))*arb(q_(abs(B2[KS])))/(2*KS*(2*KS-1))*sec2**KS                # |R(w)|<=CR |w|^{-J}, |arg w|<=phi_max
def errconst(r1):                   # |rho(w)-sum_{j<J}rho_j w^{-j}|<=CE |w|^{-J} for |w|>=r1
    t0=1/arb(r1); ca=[None]+[abs(x) for x in ck[1:]]; maj=expser(ca,J); lam=sum((arb(q_(ca[k]))*t0**(2*k-1) for k in range(1,KS)),arb(0))
    tail=(lam.exp()-sum((arb(q_(maj[j]))*t0**j for j in range(J)),arb(0)))/t0**J; Rm=CR*t0**J
    return tail+lam.exp()*CR*Rm.exp()
C1=errconst(arb(466)/1000*R0); CEr=C1; CEi=arb(5)/2*(arb(1000)/466)**J*C1             # |Re E|<=CEr r^{-J}, |Im E|/sin(phi)<=CEi r^{-J}
def part2():
    U=cheb(80); PA,PB={},{}; errc={}
    for (a,b),s in SA.items(): e=23-2*(a+b); assert e>=0; PA[e]=PA.get(e,fmpq_poly([0]))+q_(s)*U[2*(b-a)-1]
    for (a,b),s in SB.items():
        for j in range(J):
            e=22-2*(a+b)+2*j; assert e>=0; PB[e]=PB.get(e,fmpq_poly([0]))+q_(s*rho[j])*U[2*(b-a-j)]
        e=22-2*(a+b)+2*J; errc[e]=errc.get(e,arb(0))+KAP*arb(q_(abs(s)))*((2*abs(b-a)+1)*CEr+2*CEi)
    Q=max(list(PA)+list(PB)); P=[arb_poly(PA.get(e,fmpq_poly([0])))+KAP*arb_poly(PB.get(e,fmpq_poly([0]))) for e in range(Q+1)]
    e0=1/arb(R0).sqrt(); err=sum((c*e0**e for e,c in errc.items()),arb(0)); DEL=arb(5)/10**5; assert err<arb(1)/10**6
    deg=max(p.degree() for p in P)
    def lower(h0,dh,m,de):          # rigorous lower bound of sum eps^e P_e(h) on |h-h0|<=dh, |eps-m|<=de
        sh=[p(arb_poly([h0,dh])) if p.degree()>0 else p for p in P]; tot=arb(0); val=None
        for l in range(deg+1):
            pe=arb_poly([ (x[l] if l<=x.degree() else arb(0)) for x in sh])(arb_poly([m,de])); c=[pe[i] for i in range(pe.degree()+1)]
            s=sum((abs(x) for x in c[1:]),arb(0))
            if l==0: val=c[0]; tot+=s
            else: tot+=s+(abs(c[0]) if c else arb(0))
        return val-tot
    hl=Fr(int(float(hmin)*10**6)-1,10**6); assert arb(q_(hl))<hmin; eu=Fr(int(float(e0)*10**6)+1,10**6); assert arb(q_(eu))>e0
    stack=[(hl+(1-hl)*Fr(i,40),hl+(1-hl)*Fr(i+1,40),eu*Fr(k,4),eu*Fr(k+1,4)) for i in range(40) for k in range(4)]; cnt=0; mn=None
    while stack:
        a,b,c,d=stack.pop()
        if 2*b*b-1+Fr(5,2)*d*d<0: continue               # Re w=r(2h^2-1)<-5/2 on the whole rectangle: not needed
        h0=arb(q_((a+b)/2)); dh=arb(q_((b-a)/2)); m=arb(q_((c+d)/2)); de=arb(q_((d-c)/2)); L=lower(h0,dh,m,de); cnt+=1
        if L>DEL+err: 
            f=float(L.mid()); mn=f if mn is None else min(mn,f); continue
        if b-a<Fr(1,10**5): raise SystemExit(f'Part 2 fails near h={float(a)}, eps={float(c)}, bound {L}')
        if (b-a)*4>(d-c): stack+=[(a,(a+b)/2,c,d),((a+b)/2,b,c,d)]
        else: stack+=[(a,b,c,(c+d)/2),(a,b,(c+d)/2,d)]
    print(f'Part 2: r>={R0}, Re w>=-5/2: 2cos(phi/2) Phi/r^(21/2) >= {float(DEL)} ({cnt} rectangles; smallest certified bound {mn:.3g}; Stirling error {float(err):.1e}). time {time.time()-T0:.0f}s',flush=True)

# ---------------------------------------------------------------- Part 3: |w|<=R0
def realform(S,y):                  # S(wbar,w) at w=y+i eta = A(e)+i eta B(e), e=eta^2: returns A,B as rational polynomials in e
    one=(fmpq_poly([1]),fmpq_poly([0])); E=fmpq_poly([0,1]); yy=fmpq_poly([q_(y)])
    def m(p,q): return (p[0]*q[0]-E*p[1]*q[1],p[0]*q[1]+p[1]*q[0])
    W=[one]; Wb=[one]
    for _ in range(max(max(a,b) for a,b in S)): W.append(m(W[-1],(yy,fmpq_poly([1])))); Wb.append(m(Wb[-1],(yy,fmpq_poly([-1]))))
    A,B=fmpq_poly([0]),fmpq_poly([0])
    for (a,b),s in S.items(): p=m(Wb[a],W[b]); A+=q_(s)*p[0]; B+=q_(s)*p[1]
    return A,B,m
def part3():
    total=0; worst=(9e9,None); M=8
    for n in range(0,2*R0+6):
        y=Fr(n-5,2); _,a,m=realform(SA,y); br,bi,_=realform(SB,y)
        N=(br,bi); Den=fmpq_poly([1]); E=fmpq_poly([0,1])
        for t in (Fr(0),Fr(1),Fr(2)): N=m(N,(fmpq_poly([q_(y+t)]),fmpq_poly([1])))                       # times w(w+1)(w+2)
        for t in (HALF,Fr(3,2),Fr(5,2)): N=m(N,(fmpq_poly([q_(y+t)]),fmpq_poly([-1]))); Den=Den*(fmpq_poly([q_((y+t)**2)])+E)   # g(w)=g(w+3)w(w+1)(w+2)/((w+1/2)(w+3/2)(w+5/2))
        if n in (0,2,4):
            assert N[0][0]==0 and N[1][0]==0 and Den[0]==0; N=(N[0]//E,N[1]//E); Den=Den//E
        sq=fmpq_poly([0,0,1]); A=arb_poly((a*Den)(sq)); Nr=arb_poly(N[0](sq)); Ni=arb_poly(N[1](sq)); Dn=arb_poly(Den(sq)); x1=arb(n+1)/2       # functions of eta
        def g_series(ball,order): 
            z=acb_series([acb(x1,ball),acb(0,1)],prec=order); return ((z+acb(arb(1)/2)).lgamma()-z.lgamma()).exp()
        def low(al,be):            # lower bound of Phi*Den' (times eta if al>0) on [al,be], relative to the size
            c=arb(q_((al+be)/2)); hh=arb(q_((be-al)/2)); ball=c+hh*arb(0,1); sh=arb_poly([c,hh])
            ctr=g_series(c,M); wid=g_series(ball,M+1)
            re=[ctr[j].real*hh**j for j in range(M)]+[wid[M].real*hh**M]; im=[ctr[j].imag*hh**j for j in range(M)]+[wid[M].imag*hh**M]
            if al>0: p=sh*A(sh)+KAP*(Nr(sh)*arb_poly(im)+sh*Ni(sh)*arb_poly(re)); co=[p[i] for i in range(p.degree()+1)]; return co[0]-sum((abs(z) for z in co[1:]),arb(0)),co[0]
            Gi=wid[1].imag; Gr=wid[0].real; v=A(ball)+KAP*(Nr(ball)*Gi+Ni(ball)*Gr); return v,A(c)+KAP*(Nr(c)*ctr[1].imag+Ni(c)*ctr[0].real)      # Im g/eta in the range of (Im g)' on [0,be]
        top2=Fr(R0*R0)-y*y
        if top2<=0: continue
        top=Fr(int(float(top2)**.5*1000)+2,1000); assert top*top>=top2
        stack=[(Fr(i,2),min(Fr(i+1,2),top)) for i in range(int(2*top)+1) if Fr(i,2)<top]; stack=[(Fr(0),Fr(1,64)),(Fr(1,64),stack[0][1])]+stack[1:]; cnt=0
        while stack:
            al,be=stack.pop(); L,v=low(al,be); cnt+=1
            if L>0: 
                et=float((al+be)/2); yf=float(y); q=float((v/(Dn(arb(q_((al+be)/2)))*(1 if al==0 else arb(q_((al+be)/2))))).mid())*287.8852778/((yf**2+et**2)*((yf+1)**2+et**2)*((yf+2)**2+et**2+4)**3.25)/((1+et**-2) if n in (3,5) else 1)
                if q<worst[0]: worst=(q,(n,float((al+be)/2)))
                continue
            if be-al<Fr(1,2**22): raise SystemExit(f'Part 3 fails: n={n}, eta in [{float(al)},{float(be)}], {L}')
            mid=(al+be)/2; stack+=[(al,mid),(mid,be)]
        total+=cnt
    print(f'Part 3: n=0,...,{2*R0+5}, |w|<={R0}: Phi>0 ({total} intervals; smallest value of Gamma(13/2)Phi/(|z-1|^2|z-2|^2(|z|^2+4)^(13/4)) at a midpoint, for n=3,5 divided by 1+eta^{-2}, {worst[0]:.3g} at (n,eta)={worst[1]}). time {time.time()-T0:.0f}s',flush=True)
if __name__=='__main__':
    part1(); part2(); part3(); print('ALL CHECKS PASSED: m_n(tau)>0 for all n>=0, tau != 0.')
