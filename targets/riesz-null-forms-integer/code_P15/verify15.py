# Curated by Paata Ivanisvili
"""Rigorous verification for the form of order 15 in form15.json (exact rational arithmetic and ball arithmetic, python-flint).
Part 1 (exact): structure u>v>=0, u+v<=8+k; vertex sum of VL = 28 p_15; sum_u beta_k(u,0)=0; beta_k(1/2,0)=sum_u beta_k(u,1/2).
Part 2: for every w=r e^{i phi}, r>=R0, Re w>=-5/2, Im w>=0:  2h r^{-13} Phi(w) >= DEL*max(eps^2,1-h)^2, h=cos(phi/2), eps=r^{-1/2},
        Phi(w):=(Im S_A+pi^{-1/2} Im(S_B g)+|g|^2 Im S_C)/Im w.
Part 3: for n=0,...,2R0+5, w=(n-5)/2+i eta, eta>=0, |w|<=R0:  Phi(w)>0 (after removing the removable singularity at eta=0 for n=0,2,4).
Together: m_n(tau)>0 for all n>=0, tau != 0, with uniform lower bounds."""
import sys, time
from common15 import *
from flint import fmpq, fmpq_poly, arb, acb, arb_poly, acb_series, arb_mat, ctx
ctx.prec=220; R0=int(sys.argv[1]) if len(sys.argv)>1 else 20; parts=sys.argv[2] if len(sys.argv)>2 else '123'
q_=lambda x: fmpq(x.numerator,x.denominator); T0=time.time(); beta=load(sys.argv[3] if len(sys.argv)>3 else 'form15.json')
KAP=1/arb.pi().sqrt()
# ---------------------------------------------------------------- Part 1
def part1():
    B={}
    for (k,u,v),be in beta.items():
        assert k in (0,1,2) and u>v>=0 and u+v<=H+k and u.denominator in (1,2) and v.denominator in (1,2)
        c=1-u-v; E={}
        for a,b,sg in ((u-H,v-H,1),(v-H,u-H,-1)):              # V(P^aQ^bR^c)=(a-b)P^aQ^bR^c+c(P-Q)P^aQ^bR^{c-1}
            for key,x in (((a,b,c),sg*(a-b)),((a+1,b,c-1),sg*c),((a,b+1,c-1),-sg*c)): E[key]=E.get(key,0)+x
        for _ in range(k):                                      # V commutes with multiplication by D/(PQ)
            N={}
            for (a,b,c_),x in E.items():
                for (i,j,l),y in (((1,-1,0),1),((-1,1,0),1),((-1,-1,2),1),((0,0,0),-2),((-1,0,1),-2),((0,-1,1),-2)): N[(a+i,b+j,c_+l)]=N.get((a+i,b+j,c_+l),0)+x*y
            E=N
        for key,x in E.items(): B[key]=B.get(key,0)+be*x
    B={k:v for k,v in B.items() if v}; assert all(B.get((b,a,c))==x for (a,b,c),x in B.items())
    S={}                                                        # B(P,Q,R)+B(P,R,Q)+B(Q,R,P)
    for (a,b,c),x in B.items():
        for key in ((a,b,c),(a,c,b),(c,a,b)): S[key]=S.get(key,0)+x
    S={k:v for k,v in S.items() if v}; ps={}
    for t in range(3):                                          # 28 p_s, p_s=1/2[(P+Q-R)(PQ)^{-H}+...]
        for key,x in (((1-H,-H,Fr(0)),14),((-H,1-H,Fr(0)),14),((-H,-H,Fr(1)),-14)): key=key[t:]+key[:t]; ps[key]=ps.get(key,0)+x
    assert S==ps, 'vertex sum'
    for k in (0,1,2):
        assert sum(b for (kk,u,v),b in beta.items() if kk==k and v==0)==0
        assert beta.get((k,HALF,Fr(0)),0)==sum(b for (kk,u,v),b in beta.items() if kk==k and v==HALF)
    print(f'Part 1: {len(beta)} coefficients, |beta|<={float(max(map(abs,beta.values()))):.3g}; vertex sum of VL = 28 p_15 (identity between {len(S)} monomials); all linear conditions hold exactly. {time.time()-T0:.0f}s',flush=True)
SA,SB,SC=polys(beta)
# ---------------------------------------------------------------- Part 2
E0=26; MAXD=14
assert max(a+b for a,b in SA)<=14 and max(a+b for a,b in SB)<=13 and max(a+b for a,b in SC)<=13
def bern(n):
    A=[Fr(0)]*(n+1)
    for m in range(n+1):
        A[m]=Fr(1,m+1)
        for j in range(m,0,-1): A[j-1]=j*(A[j-1]-A[j])
    return A[0]
KS=9; J=2*KS-1; B2=[None]+[bern(2*k) for k in range(1,KS+1)]
ck=[None]+[B2[k]*(Fr(2)**(1-2*k)-2)/(2*k*(2*k-1)) for k in range(1,KS)]          # log g = (1/2)log w + sum c_k w^{1-2k} + R
def expser(c,N):
    a=[Fr(0)]*N
    for k in range(1,KS):
        if 2*k-1<N: a[2*k-1]=c[k]
    e=[Fr(1)]+[Fr(0)]*(N-1)
    for m in range(1,N): e[m]=sum(j*a[j]*e[m-j] for j in range(1,m+1))/m
    return e
rho=expser(ck,J)
def part2():
    cmin=-arb(5)/(2*R0); hmin=((1+cmin)/2).sqrt(); sec2=1/hmin**2
    CR=(2+arb(2)**(1-2*KS))*arb(q_(abs(B2[KS])))/(2*KS*(2*KS-1))*sec2**KS            # |R(w)|<=CR |w|^{-J}
    def errconst(r1):               # |exp(...)-sum_{j<J}rho_j w^{-j}|<=CE |w|^{-J} for |w|>=r1
        t0=1/arb(r1); ca=[None]+[abs(x) for x in ck[1:]]; maj=expser(ca,J); lam=sum((arb(q_(ca[k]))*t0**(2*k-1) for k in range(1,KS)),arb(0))
        tail=(lam.exp()-sum((arb(q_(maj[j]))*t0**j for j in range(J)),arb(0)))/t0**J; Rm=CR*t0**J
        return tail+lam.exp()*CR*Rm.exp()
    CE=errconst(arb(466)/1000*R0); CEi=arb(5)/2*(arb(1000)/466)**J*CE                 # |E|<=CE r^{-J}, |Im E|/sin(phi)<=CEi r^{-J}
    X=fmpq_poly([0,2]); U={-1:fmpq_poly([0]),0:fmpq_poly([1])}
    for n in range(1,2*(MAXD+J)+4): U[n]=X*U[n-1]-U[n-2]
    for n in range(0,2*(MAXD+J)+3): U[-n-2]=-U[n]
    Tc={0:fmpq_poly([1]),1:fmpq_poly([0,1])}
    for n in range(2,2*J+2): Tc[n]=X*Tc[n-1]-Tc[n-2]
    PA,PB,bA,bB,errc={},{},{},{},{}; zero=fmpq_poly([0])
    def put(P,b,e,poly,bound): assert e>=0; P[e]=P.get(e,zero)+poly; b[e]=b.get(e,Fr(0))+bound
    for (a,b),s in SA.items(): put(PA,bA,E0+2-2*(a+b),q_(s)*U[2*(b-a)-1],abs(s)*2*abs(b-a))
    for (a,b),s in SB.items():
        for j in range(J): put(PB,bB,E0+1-2*(a+b)+2*j,q_(s*rho[j])*U[2*(b-a-j)],abs(s*rho[j])*abs(2*(b-a-j)+1))
        e=E0+1-2*(a+b)+2*J; errc[e]=errc.get(e,arb(0))+KAP*arb(q_(abs(s)))*((2*abs(b-a)+1)*CE+2*CEi)
    G,gb={},{}
    for i in range(J):
        for j in range(J-i): G[i+j]=G.get(i+j,zero)+q_(rho[i]*rho[j])*Tc[2*abs(i-j)]; gb[i+j]=gb.get(i+j,Fr(0))+abs(rho[i]*rho[j])
    t0=1/arb(R0); rmax=sum((arb(q_(abs(rho[j])))*t0**j for j in range(J)),arb(0)); rest=sum((arb(q_(abs(rho[i]*rho[j])))*t0**(i+j-J) for i in range(J) for j in range(J) if i+j>=J),arb(0))
    CG=rest+(2*rmax+CE*t0**J)*CE                                                     # | |g|^2/r - sum_{m<J} r^{-m}G_m | <= CG r^{-J}
    CU,cb={},{}
    for (a,b),s in SC.items(): put(CU,cb,E0-2*(a+b),q_(s)*U[2*(b-a)-1],abs(s)*2*abs(b-a)); e=E0-2*(a+b)+2*J; errc[e]=errc.get(e,arb(0))+arb(q_(abs(s)))*2*abs(b-a)*CG
    for e,p in CU.items():
        for m,gm in G.items(): put(PA,bA,e+2*m,p*gm,cb[e]*gb[m])
    e0=1/arb(R0).sqrt(); one=fmpq_poly([1])
    # exact divisibility at h=1
    def divis(p,k):
        for _ in range(k):
            if p(fmpq(1))!=0: return False
            p=p//fmpq_poly([1,-1])
        return True
    for P in (PA,PB):
        for e,k in ((0,2),(1,2),(2,1),(3,1)): assert divis(P.get(e,zero),k), (e,k)
    ECUT=30; err=sum((c*e0**(e-4) for e,c in errc.items()),arb(0))+sum((arb(q_(b))*e0**(e-4) for e,b in bA.items() if e>ECUT),arb(0))+KAP*sum((arb(q_(b))*e0**(e-4) for e,b in bB.items() if e>ECUT),arb(0))
    print(f'   error (Stirling remainder and terms eps^e, e>{ECUT}) divided by eps^4: {float(err.upper()):.2e}',flush=True)
    sub=fmpq_poly([1,-1]); Q={}                                                       # P_e(1-sigma)=sum_l Q[e,l] sigma^l
    for e in range(ECUT+1):
        pa=PA.get(e,zero)(sub) if e in PA else zero; pb=PB.get(e,zero)(sub) if e in PB else zero
        for l in range(max(pa.degree(),pb.degree())+1):
            x=arb(pa[l])+KAP*arb(pb[l])
            if pa[l]!=0 or pb[l]!=0: Q[(e,l)]=x
    def matrix(ex): 
        M={}
        for (e,l),x in Q.items(): k=ex(e,l); M[k]=M.get(k,arb(0))+x
        a=max(k[0] for k in M)+1; b=max(k[1] for k in M)+1; assert min(k[0] for k in M)>=0 and min(k[1] for k in M)>=0
        A=arb_mat(a,b)
        for k,x in M.items(): A[k[0],k[1]]=x
        return A
    from math import comb as C_
    cache={}
    def shift(n,c,d):              # matrix (n x n): t^i=(c+d s)^i -> coefficients in s
        key=(n,c,d)
        if key not in cache:
            A=arb_mat(n,n); cc=arb(q_(c)); dd=arb(q_(d)); pc=[arb(1)]; pd=[arb(1)]
            for i in range(n): pc.append(pc[-1]*cc); pd.append(pd[-1]*dd)
            for i in range(n):
                for j in range(i+1): A[j,i]=C_(i,j)*pc[i-j]*pd[j]
            cache[key]=A
            if len(cache)>4000: cache.clear(); cache[key]=A
        return cache[key]
    def cover(G,x0,x1,y0,y1,skip,name,DEL):
        nx,ny=G.nrows(),G.ncols(); st=[(x0+(x1-x0)*Fr(i,8),x0+(x1-x0)*Fr(i+1,8),y0+(y1-y0)*Fr(j,8),y0+(y1-y0)*Fr(j+1,8)) for i in range(8) for j in range(8)]; cnt=0; mn=None
        while st:
            a,b,c,d=st.pop()
            if skip(a,b,c,d): continue
            S=shift(nx,(a+b)/2,(b-a)/2)*G*shift(ny,(c+d)/2,(d-c)/2).transpose(); c0=S[0,0]; tot=arb(0); gx=arb(0); gy=arb(0)
            for i in range(nx):
                row=arb(0)
                for j in range(ny):
                    if i or j: row+=abs(S[i,j])
                tot+=row
            cnt+=1; low=c0-tot-err-DEL
            if low>0: f=float(c0.mid()); mn=f if mn is None else min(mn,f); continue
            if max(b-a,d-c)<Fr(1,10**6): raise SystemExit(f'Part 2 fails ({name}) near {float(a)},{float(c)}: centre value {c0}')
            for i in range(1,nx): gx+=abs(S[i,0])
            for j in range(1,ny): gy+=abs(S[0,j])
            if gx>gy: st+=[(a,(a+b)/2,c,d),((a+b)/2,b,c,d)]
            else: st+=[(a,b,c,(c+d)/2),(a,b,(c+d)/2,d)]
        print(f'   {name}: {cnt} rectangles, smallest centre value {mn:.3g}. {time.time()-T0:.0f}s',flush=True)
    eu=Fr(int(float(e0)*10**6)+1,10**6); assert arb(q_(eu))>e0
    DEL=arb(1)/10**7
    # chart 1: 1-h=kappa eps^2, 0<=kappa<=1: F/eps^4
    cover(matrix(lambda e,l:(l,e+2*l-4)),Fr(0),Fr(1),Fr(0),eu,lambda a,b,c,d:False,'chart 1 (1-h=kappa*eps^2)',DEL)
    # chart 2: eps=mu*sigma, 1-h=sigma^2, 0<=mu<=1: F/sigma^4
    smax=(1-hmin).sqrt(); su=Fr(int(float(smax)*10**6)+1,10**6); assert arb(q_(su))>smax
    def skip(a,b,c,d):             # a<=mu<=b, c<=sigma<=d : eps>=a*c>eu, or Re w<-5/2 on the whole rectangle: cos(phi)=2h^2-1, h=1-sigma^2
        if a*c>eu: return True
        h=1-c*c; return 2*h*h-1+Fr(5,2)*(b*d)**2<0
    cover(matrix(lambda e,l:(e,2*l+e-4)),Fr(0),Fr(1),Fr(0),su,skip,'chart 2 (eps=mu*sigma, 1-h=sigma^2)',DEL)
    print(f'Part 2: r>={R0}, Re w>=-5/2: 2h r^(-13) Phi >= 1e-7 max(eps^2,1-h)^2. {time.time()-T0:.0f}s',flush=True)
# ---------------------------------------------------------------- Part 3
def part3():
    E=fmpq_poly([0,1]); M=10; total=0; worst=(9e9,None)
    def m(p,q): return (p[0]*q[0]-E*p[1]*q[1],p[0]*q[1]+p[1]*q[0])
    def realform(S,y):             # S(wbar,w) at w=y+i eta = A(e)+i eta B(e), e=eta^2
        one=(fmpq_poly([1]),fmpq_poly([0])); yy=fmpq_poly([q_(y)]); W=[one]; Wb=[one]
        for _ in range(max(max(a,b) for a,b in S)): W.append(m(W[-1],(yy,fmpq_poly([1])))); Wb.append(m(Wb[-1],(yy,fmpq_poly([-1]))))
        A,B=fmpq_poly([0]),fmpq_poly([0])
        for (a,b),s in S.items(): p=m(Wb[a],W[b]); A+=q_(s)*p[0]; B+=q_(s)*p[1]
        return A,B
    for n in range(0,2*R0+6):
        y=Fr(n-5,2); top2=Fr(R0*R0)-y*y
        if top2<=0: continue
        _,BA=realform(SA,y); SBr=realform(SB,y); _,BC=realform(SC,y)
        N=(fmpq_poly([1]),fmpq_poly([0])); D2=fmpq_poly([1]); Db=(fmpq_poly([1]),fmpq_poly([0]))
        for t in (Fr(0),Fr(1),Fr(2)): N=m(N,(fmpq_poly([q_(y+t)]),fmpq_poly([1])))                                  # N=w(w+1)(w+2)
        for t in (HALF,Fr(3,2),Fr(5,2)): Db=m(Db,(fmpq_poly([q_(y+t)]),fmpq_poly([-1]))); D2=D2*(fmpq_poly([q_((y+t)**2)])+E)   # conj of (w+1/2)(w+3/2)(w+5/2), |..|^2
        N2=N[0]*N[0]+E*N[1]*N[1]; X=m(m(SBr,N),Db)                                                                  # S_B*N*conj(Den)=X0+i eta X1
        # Psi=Phi*D2 = BA*D2+pi^{-1/2}(X1 Gr+X0 Gi/eta)+(Gr^2+Gi^2) N2 BC,  g(w+3)=Gr+i Gi
        sing=n in (0,2,4)
        if sing:                    # Psi(0)=0: X0(0)=0 and X1(0)+sqrt(pi) g(w0+3) N2(0) BC(0)=0 at w0=y; sqrt(pi)*Gamma(a+1/2)/Gamma(a), a=y+3 half-integer, is rational
            a=y+3; x=Fr(1); b=HALF     # sqrt(pi)*Gamma(1)/Gamma(1/2)=1
            while b<a: x*=(b+HALF)/b; b+=1
            assert X[0][0]==0 and X[1][0]+q_(x)*N2[0]*BC[0]==0 and D2[0]==0
        sq=fmpq_poly([0,0,1]); F=lambda p: arb_poly(p(sq)); a_=F(BA*D2); x0=F(X[0]); x1=F(X[1]); c_=F(N2*BC); g0=arb(n+1)/2; xk=arb(q_(y+3))
        def g_series(ball,order):
            z=acb_series([acb(xk,ball),acb(0,1)],prec=order); return ((z+acb(arb(1)/2)).lgamma()-z.lgamma()).exp()
        def series(al,be):          # real Taylor coefficients (scaled) of Gr, Gi on [al,be]
            c=arb(q_((al+be)/2)); hh=arb(q_((be-al)/2)); ball=c+hh*arb(0,1); ctr=g_series(c,M); wid=g_series(ball,M+1)
            re=[ctr[j].real*hh**j for j in range(M)]+[wid[M].real*hh**M]; im=[ctr[j].imag*hh**j for j in range(M)]+[wid[M].imag*hh**M]
            return arb_poly([c,hh]),arb_poly(re),arb_poly(im)
        def low(al,be):             # lower bound of eta*Psi on [al,be], al>0
            sh,re,im=series(al,be); p=sh*a_(sh)+KAP*(sh*x1(sh)*re+x0(sh)*im)+(re*re+im*im)*sh*c_(sh); co=[p[i] for i in range(p.degree()+1)]
            return co[0]-sum((abs(z) for z in co[1:]),arb(0)),co[0]
        def low0(be):               # lower bound of Psi (or Psi/eta^2 for n=0,2,4) on [0,be]
            hh=arb(q_(be)); ctr=g_series(arb(0),M); wid=g_series(hh*arb(0,1),M+1)
            re=arb_poly([ctr[j].real if j%2==0 else arb(0) for j in range(M)]+[wid[M].real]); im1=arb_poly([ctr[j+1].imag if j%2==0 else arb(0) for j in range(M-1)]+[wid[M].imag])   # Gi/eta
            et=arb_poly([0,1]); p=a_+KAP*(x1*re+x0*im1)+(re*re+et*et*im1*im1)*c_; k=2 if sing else 0
            co=[p[i] for i in range(p.degree()+1)]
            return co[k]-sum((abs(z)*hh**(i-k) for i,z in enumerate(co) if i>k),arb(0)),co[k]
        top=Fr(int(float(top2)**.5*1000)+2,1000); assert top*top>=top2
        be=Fr(1,16); cnt=0
        while True:
            L,v=low0(be); cnt+=1
            if L>0: break
            be/=2
            if be<Fr(1,2**20): raise SystemExit(f'Part 3 fails at eta=0, n={n}: {v}')
        v0=float(v.mid()); st=[]; x=be
        while x<top: x2=min(x+max(Fr(1,4),x/8),top); st.append((x,x2)); x=x2
        while st:
            al,b2=st.pop(); L,v=low(al,b2); cnt+=1
            if L>0:
                et=float((al+b2)/2); yf=float(y); d2=1.0
                for t in (.5,1.5,2.5): d2*=(yf+t)**2+et**2
                phi=float(v.mid())/et/d2; z2=1+(yf+2)**2+et**2; nrm=phi/((yf**2+et**2)*((yf+1)**2+et**2))/z2**3.5/(1+et**2/z2**.5)**2
                if nrm<worst[0]: worst=(nrm,(n,et))
                continue
            if b2-al<Fr(1,2**22): raise SystemExit(f'Part 3 fails: n={n}, eta in [{float(al)},{float(b2)}], {L} {v}')
            mid=(al+b2)/2; st+=[(al,mid),(mid,b2)]
        total+=cnt; print(f'   n={n}: {cnt} intervals, value at eta=0 {v0:.3g}',flush=True)
    print(f'Part 3: n=0,...,{2*R0+5}, |w|<={R0}: Phi>0 ({total} intervals; smallest normalized value at a midpoint {worst[0]:.3g} at (n,eta)={worst[1]}). {time.time()-T0:.0f}s',flush=True)
if __name__=='__main__':
    if '1' in parts: part1()
    if '3' in parts: part3()
    if '2' in parts: part2()
    print('ALL REQUESTED CHECKS PASSED')
