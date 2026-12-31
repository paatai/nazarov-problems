# Curated by Paata Ivanisvili
"""Audit: own certification of the zone statements used in Prop. 4.1, Lemma 5.1, Prop. 6.3, Prop. 7.2 of constructor_A.md.
Written from the text (not from cert_zones.py), with ownlib.py (values at midpoints straight from the definitions + mean value theorem).
Units: theta=(sqrt3-x)/T, lambda/T^4, V/(phi(sqrt3)T^5), curvature/T^3."""
import sys,time
import ownlib as L
from ownlib import *
import own_chain
ONE=arb(1)
import builtins
def _chk(xs):
    for x in xs:
        if isinstance(x,arb): assert x.is_finite(),'non-finite ball in a min/max tracker'
def _args(a): return list(a[0]) if len(a)==1 else list(a)
def min(*a,**k): xs=_args(a); _chk(xs); return builtins.min(xs,**k)
def max(*a,**k): xs=_args(a); _chk(xs); return builtins.max(xs,**k)
PAR={0:('1.03','1.112','1.0915','0.93','0.0045'),1:('0.765','0.893','0.838','0.71','0.0022'),2:('0.685','0.815','0.742','0.635','0.0012'),
     3:('0.665','0.795','0.712','0.61','0.001'),4:('0.662','0.79','0.706','0.605','0.001')}
class Zone:
    def __init__(s,i,F,z,V,K,Kup,eps,rat,Lnext):
        s.i=i; s.F=F; s.T=F.T; s.z=z; s.V=V; s.K=K; s.Kup=Kup; s.eps=eps; s.rat=rat; s.Lnext=Lnext; s.c=(i==0)
        s.zm,s.zL,s.zr,s.zc,s.zeta=[arb(t) for t in PAR[min(i,4)]]
        s.Lam=own_chain.gz(F,z); s.ok=True; s.out=[]
    def chk(s,name,cond,info=''):
        cond=bool(cond); s.ok=s.ok and cond; print('   %-52s %-5s %s'%(name,'ok' if cond else 'FAIL',info),flush=True)
    def Ja(s): return ONE if s.c else hull(1-s.eps,1+s.eps)
    # curve b -> a(b), |theta_a-1| <= e(z)
    def ta(s,z):
        if s.c: return ONE
        g=s.F.RPg(ONE,1-2*z)[2]; e=sup(amag(g-s.Lam)/(s.K-s.Ga)); s.emax=max(s.emax,e.upper()); return hull(1-e,1+e)
    def curve(s,z):
        a=s.ta(z); b=1-2*z; R,P,g=s.F.RPg(a,b); return a,b,R,g,s.F.TM(a,b)
    def Vi(s,a,g):
        """V_i at theta_a on the curve: V + int_1^a w (1-e^{-lambda})/T^4, lambda between Lam and g(a(b),b)"""
        if s.c: return s.V
        lm=hull(s.Lam,g).union(s.Lam.union(g)); return s.V+(a-1)*s.F.w(a.union(ONE))*s.F.lh(lm)
    def V1(s,z):
        a,b,R,g,x=s.curve(z); return s.Vi(a,g)/2-s.F.psi(a,b)
    def kap(s,z):
        a=s.ta(z); b=1-2*z; Ra,Rb,Pa,Pb,Ma,Mb=s.F.D(a,b)
        if s.c:
            assert Mb>0; return -Rb/Mb
        t=hull(0,1/(s.K-s.Ga)); gb=Rb-Pb; den=Mb-Ma*gb*t; assert den>0; return (-Rb+Ra*gb*t)/den     # den>0: x(b) strictly increasing
    def run(s):
        F=s.F; T=s.T; J=s.Ja(); s.emax=arb(0); far=s.z+arb('0.05')
        print('zone %s: T=%s z=%s V=%s Lam=%s'%(s.i if s.i<10 else '>=10',T.str(6),s.z.str(7),s.V.str(7),s.Lam.str(7)))
        # Q0: |g_a| on J x b(z), z in [0,z_i+0.05]
        s.Ga=arb(0)
        if not s.c:
            for z in cells(0,far,160):
                Ra,Rb,Pa,Pb,_,_=F.D(J,1-2*z); s.Ga=max(s.Ga,amag(Ra-Pa),key=lambda t:t.upper())
            s.chk('Q0  K>20 sup|g_a| (z up to z_i+0.05)',s.K>20*s.Ga,s.Ga.str(5))
            for z in cells(arb('0.5'),far,200): s.ta(z)
            s.chk('Q1b |a(b)-a_i|<=eps T for z in [1/2,z_i+0.05]',s.emax<s.eps,'max e=%s eps=%s'%(s.emax.str(4),s.eps.str(4)))
        # Q1 curvature of H_{i+1}
        k0=None; s.kc=[]
        for z in cells(s.zm,s.z+s.zeta,400):
            k=s.kap(z); s.kc.append((z,k)); k0=min([k.lower()]+([] if k0 is None else [k0]))
        s.k0=arb(k0); s.chk('Q1  kappa_{i+1}>=k0>0',s.k0>arb('0.15'),s.k0.str(6))
        s.k0L=arb(min(k.lower() for z,k in s.kc if z.lower()<=s.zL))
        r3=s.rat*s.rat*s.rat; Kn=[s.kap(z)/r3 for z in cells(s.z-s.zeta,s.z+s.zeta,40)]
        s.Kn=arb(min(k.lower() for k in Kn)); s.Kx=arb(max(k.upper() for k in Kn))
        if s.i>=9:
            s.chk('Q2  156<=K_{i+1}<=K^up<=165',s.Kn>156 and s.Kx<165,s.Kn.str(6)); s.Kn=arb(156); s.Kx=arb(165)
        s.en=sup(arb('0.47')/s.Kn)
        s.xl=s.curve(s.z-s.zeta)[4]; s.xr=s.curve(s.z+s.zeta)[4]
        s.chk('Q2  J^R_{i+1} inside x(b[z_i-zeta,z_i+zeta])',s.xl>s.rat*(1+s.en) and s.xr<s.rat*(1-s.en),'K=%s eps=%s'%(s.Kn.str(6),s.en.str(4)))
        a,b,s.lm,g,s.xm=s.curve(s.zm); a,b,s.lL,g,s.xL=s.curve(s.zL); a,b,s.lr,g,s.xr_=s.curve(s.zr)
        s.Vm=s.V1(s.zm); s.VL=s.V1(s.zL); s.Vr=s.V1(s.zr)
        print('     theta(J^-)=%s lam=%s | rho %s lam=%s V=%s | J^L+ %s lam=%s V=%s'%tuple(t.str(6) for t in (s.xm,s.lm,s.xr_,s.lr,s.Vr,s.xL,s.lL,s.VL)))
        s.tree(); s.q4(); s.q5(); s.q67(); s.points(); s.q8(); s.q9(); s.q10(); s.q11(); s.q12()
        return s.ok
    # ---------------- Lemma 5.1 --------------------------------------------------------------------------------------
    def tree(s):
        F=s.F; J0=(ONE,ONE) if s.c else (inf(1-s.eps),sup(1+s.eps)); J1=(inf(s.xL),sup(s.xm))    # theta-intervals
        mid=lambda A,B:(inf(F.TM(A[0],B[0])),sup(F.TM(A[1],B[1])))
        # level 1: local curvature; also uniqueness of the maximiser: (K-Ga) > sup (M_a/M_b)(g_b-kappa_b)
        k1=None; un=True; Kb=s.K-s.Ga if not s.c else None
        for z,kb in s.kc:
            if z.lower()>s.zL: break
            x=s.curve(z)[4]
            Ra,Rb,Pa,Pb,Ma,Mb=F.D(s.Ja(),x)
            if s.c: v=(kb-Rb)/Mb
            else:
                t=(kb-(Rb-Pb))*hull(0,1/Kb); den=Mb+Ma*t; assert den>0; v=(kb-Rb-Ra*t)/den; un=un and bool(Kb>(Ma/Mb)*amag(Rb-Pb-kb)) and bool((s.K-Pa)/Ma>1)
            k1=min([v.lower()]+([] if k1 is None else [k1]))
        k=arb(min(k1,s.k0L.lower())); s.chk('Q3a level 1 curvature, uniqueness',k>arb('0.1') and un,arb(k1).str(6))
        lab={0.0:J0,1.0:J1,0.5:mid(J0,J1)}
        dis=bool(lab[1.0][1]<lab[0.5][0]) and bool(lab[0.5][1]<lab[0.0][0])
        D1=max((lab[0.0][1]-lab[0.5][0]).upper(),(lab[0.5][1]-lab[1.0][0]).upper())/2
        good=True; info=[]
        for lev in (2,3,4,5):
            keys=sorted(lab); new={}; kn=k
            for p,q in zip(keys[:-1],keys[1:]):
                A,B=lab[p],lab[q]; X=dict.fromkeys(('ga','gb','Pa','Rb','sa','sb','Ma','Mb'),arb(0)); n=8 if lev<5 else 4
                for ta in cells(A[0],A[1],n) if not (s.c and p==0.0) else [ONE]:
                    for tb in cells(B[0],B[1],n):
                        if tb.lower()>ta.upper(): continue
                        Ra,Rb,Pa,Pb,Ma,Mb=F.D(ta,tb)
                        for nm,v in zip(('ga','gb','Pa','Rb','sa','sb','Ma','Mb'),(abs(Ra-Pa),abs(Rb-Pb),abs(Pa),abs(Rb),abs(Pa+Ra),abs(Pb+Rb),Ma,Mb)):
                            X[nm]=arb(max(X[nm].upper(),v.upper()))
                if p==0.0 and s.c: v=(k-X['Rb'])/X['Mb']
                elif p==0.0:         # kappa_a >= K: (kb-Rb-Ra t)/(Mb+Ma t), increasing in kb; t in [-(gb)/(K-Ga),(k+gb)/(K-Ga)] at kb=k
                    v=(k-X['Rb']-X['ga']*X['gb']/Kb)/(X['Mb']+X['Ma']*(k+X['gb'])/Kb); good=good and bool(Kb>10*X['gb'])
                else:
                    good=good and bool(k>X['ga']) and bool(k>X['gb'])
                    m2=arb(max(X['Ma'].upper(),X['Mb'].upper()))
                    v=arb(min((( k-arb(max(X['sa'].upper(),X['sb'].upper())))/(2*m2)).lower(),((k-X['Pa'])/X['Ma']).lower(),((k-X['Rb'])/X['Mb']).lower()))
                kn=arb(min(kn.lower(),v.lower())); new[(p+q)/2]=mid(A,B)
            lab.update(new); k=kn; info.append(k.str(4))
        keys=sorted(lab); S=arb(max((lab[p][1]-lab[q][0]).upper() for p,q in zip(keys[:-1],keys[1:])))
        # constants on the whole range: theta_a in [theta(J^L+),1+eps], hhat in [0,S/2] resp. [0,0.25]
        hM=sup(S/2); c2=c3=cR=arb(0)
        for ta in cells(J1[0],J0[1],40):
            for kk in cells(0,hM,8):
                tb=ta-2*kk
                if tb.upper()<J1[0]: continue
                x=s.fac(ta,kk); c2=arb(max(c2.upper(),*[v.upper() for v in x[:4]])); c3=arb(max(c3.upper(),x[4].upper(),x[5].upper()))
            for kk in cells(0,'0.25',40):
                if (ta-2*kk).upper()<J1[0]: continue
                cR=arb(max(cR.upper(),s.cub(ta,kk).upper()))
        s.chk('Q3efg constants: |g_a|..<=8h^2, |R|,|P|<=2.6h^3, |P_a+R_a|<=4.5h^3',c2<8 and cR<arb('2.6') and c3<arb('4.5'),'%s %s %s'%(c2.str(4),cR.str(4),c3.str(4)))
        kst=k; s0=S; un5=bool(kst>8*hM*hM)
        for n in range(6,80):
            h=S/2
            for _ in range(20): h=sup(S/2+arb('2.6')*h*h*h/kst)
            good=good and bool(kst>8*h*h); kst=inf((kst-arb('4.5')*h*h*h)/(1+2*s.T*h)); S=sup(S/2+arb('1.3')*h*h*h/kst+arb('0.87')*s.T*h*h)
        s.kst=kst; s.chk('Q3b curvature on all levels',good and un5 and kst>arb('0.15'),'levels 2-5: %s, k*=%s, S5=%s S79=%s'%(' '.join(info),kst.str(5),s0.str(4),S.str(3)))
        s.chk('Q3c single crossing k*(1-2Th)>2.6h^2, level-1 sets disjoint',dis and kst*(1-2*s.T*D1)>arb('2.6')*D1*D1 and D1<arb('0.25'),'h2=%s'%arb(D1).str(4))
        W=arb(max((J1[1]-J1[0]).upper(),(J0[1]-J0[0]).upper())); s.chk('Q3d M-concavity k*>2.6(W/2)^2',kst>arb('2.6')*W*W/4,W.str(4))
        s.lab=lab
    def fac(s,ta,k):
        """|g_a|,|g_b|,2.2|P_a|,2.2|R_b| over k^2 and |P_a+R_a|,|P_b+R_b| over k^3"""
        T=s.T; th=ta-k; tb=ta-2*k; mu=S3-T*th; h=T*k; d=1+h*h; a=S3-T*ta; b=a+2*h; V=d-mu*h; U=d+mu*h
        c=mu*(th*(S3+mu)+3*T*sq(k)); q=2*d*d
        A=a*(S3+a)*ta-5*(a*a-1)*k-4*a*T*sq(k)-(2*a*a-4)*T*T*k*k*k-4*a*T*T*T*sq(sq(k)); B=b*(S3+b)*tb+5*(b*b-1)*k-4*b*T*sq(k)+(2*b*b-4)*T*T*k*k*k-4*b*T*T*T*sq(sq(k))
        Ra=-c/(q*V); Pb=-c/(q*U); Rb=A/(q*V); Pa=B/(q*U)
        # (P_a+R_a)/k^3: value at k=0 is 0; derivative in k bounded by a difference: write (F(k)-F(0))/k with F(k)=B/U-c/V, mean value over [0,k] using exact algebra
        # B-c = k*(q1), with b=mu+h, tb=th-k
        q1=-mu*(S3+mu)+T*(S3+2*mu+h)*(th-k)+5*(b*b-1)-4*b*T*k+(2*b*b-4)*T*T*sq(k)-4*b*T*T*T*k*k*k-3*mu*T*k
        q2=mu*(S3+mu)-T*(S3+2*mu-h)*(th+k)-5*(a*a-1)-4*a*T*k-(2*a*a-4)*T*T*sq(k)-4*a*T*T*T*k*k*k-3*mu*T*k
        s1=(q1*d-mu*T*(B+c))/(q*U*V); s2=(q2*d+mu*T*(A+c))/(q*U*V)
        return amag(Ra-Pa),amag(Rb-Pb),arb('2.2')*amag(Pa),arb('2.2')*amag(Rb),amag(s1),amag(s2)
    def cub(s,ta,k):
        """sup(|R|,|P|)/k^3 on the box via |R|<= int |R_a| etc: R/k^3 = 8 * average over p of ((p-b)/(a-b))^2 (3/ (..)) ... direct bound"""
        # R(a,b)/T^4 = int_0^{2k} (u/2)^2 r(u) du with r = c/(2 d^2 V) at the pair (theta_b+u, theta_b); int_0^{2k}(u/2)^2 du = 2k^3/3
        T=s.T; tb=ta-2*k; best=arb(0)
        for j in range(4):
            u=2*k*hull(arb(j)/4,arb(j+1)/4)
            for side in (0,1):       # R: moving p (left point), P: moving q (right point)
                if side==0: x=tb+u; y=tb
                else: x=ta; y=ta-u
                kk=u/2; th=(x+y)/2; mu=S3-T*th; h=T*kk; d=1+h*h; W=(d-mu*h) if side==0 else (d+mu*h)
                v=amag(mu*(th*(S3+mu)+3*T*sq(kk))/(2*d*d*W)); best=arb(max(best.upper(),v.upper()))
        return best*2/3
    # ---------------- Prop. 6.3 --------------------------------------------------------------------------------------
    def S(s,m0,x,J=9):
        """sum_{j>=1} 2^j psi(m_{j-1},x), m_j=M(m_{j-1},x), m_0=theta m0 left of x"""
        F=s.F; tot=arb(0); m=m0; f=arb(2)
        for j in range(J): tot=tot+f*F.psi(m,x); f=2*f; m=F.TM(m,x)
        D=amag(m-x); return tot+hull(0,4*f*D*D*D*D)       # psih <= D^4 (see report), ratio of consecutive terms <= 2*0.6^4
    def Sp(s,r,q,J=9):
        F=s.F; tot=arb(0); m=q; f=arb(2)
        for j in range(J): tot=tot+f*F.psi(r,m); f=2*f; m=F.TM(r,m)
        D=amag(m-r); return tot+hull(0,4*f*D*D*D*D)
    def q4(s):
        """q_{i+1}<rho_{i+1}: Xi(x)>0 for x=x(b(z)), z in [z^rho,z^L]"""
        F=s.F; worst=None; T4=s.T*s.T*s.T*s.T
        ks=[(z,k) for z,k in s.kc if z.upper()>=s.zr and z.lower()<=s.zL]
        for z in cells(s.zr,s.zL,160):
            a,b,lam,g,x=s.curve(z); v=s.V1(z)
            cor=arb(0) if s.c else sq(s.Lam-lam)/(2*s.K)*F.w(ONE)
            kb=arb(min(k.lower() for zz,k in ks if zz.upper()>=z.lower()))*(-lam*T4).exp()
            dm=sup(x-s.xL); m=ONE; f=arb(2); gain=arb(0)
            for j in range(9):
                nd=40 if j==0 else (16 if j<3 else 4); best=arb(0)
                for q in range(nd):
                    d0=dm*q/nd; d1=dm*(q+1)/nd
                    R=F.RPg(m,hull(inf(x-d1),sup(x)))[0]; R=sup(R)
                    # sup over delta in [d0,d1] of 1/2 delta w (e^R-1)/T^4 - kb delta^2/4
                    c=F.w(x)*R*expm1r(R*T4)/2; val=c*d1-kb*d0*d0/4; val2=c*c/kb
                    best=arb(max(best.upper(),min(val.upper(),val2.upper())))
                gain+=f*best; f=2*f; m=F.TM(m,x)
            D=amag(m-x); gain+=f*20*D*D*D*D*D*D/kb      # j>=10: R<=2.6((D+d)/2)^3, see report
            xi=s.V-cor-v-s.S(ONE,x)-gain-F.lh(lam)*F.dF(ONE,x)
            worst=min([xi.lower()]+([] if worst is None else [worst]))
        s.chk('Q4  q_{i+1}<rho_{i+1}: min Xi',worst>0,arb(worst).str(5))
    def q5(s):
        F=s.F; T4=s.T*s.T*s.T*s.T
        def bound(rs,Vr,gain):
            best=arb(0)
            for r in rs:
                for z in cells(s.zm,s.zL,60):
                    q=s.curve(z)[4]; v=s.V1(z); val=(Vr(r)-v+s.Sp(r,q)+gain)/F.dF(r,q); best=arb(max(best.upper(),val.upper()))
            return sup(best*(1+best*T4))
        if s.c: s.Lp=bound([ONE],lambda r:s.V,arb(0)); s.chk("Q5  Lambda'",s.Lp<arb('0.1686'),s.Lp.str(6)); return
        lmax=s.Lam+s.Kup*s.eps
        l1=bound(list(cells(1-s.eps,1+s.eps,3)),lambda r:s.V+amag(r-1)*lmax*F.w(r),arb('0.02')/s.K)
        s.chk('Q5a lambda(r_i)<=(Lam-0.05) => r_i>a_i',l1<s.Lam-arb('0.05'),l1.str(6))
        s.Lp=bound(list(cells(1-s.eps,ONE,2)),lambda r:s.V,arb('0.02')/s.K)
        lim=['','0.1468','0.1341','0.13'][s.i] if s.i<4 else '0.1297'
        s.chk("Q5  Lambda' <= %s"%lim,s.Lp<arb(lim),s.Lp.str(6))
        pm_=amag(F.RPg(1+s.eps,s.xL)[1]); s.chk("Q5b Lambda'+sup|P|<Lam",s.Lp+pm_<s.Lam,pm_.str(5))
        # V>0 used in 'r not the right end': (1/2)max V_i < min V_i on J^R
        s.chk('Q5d half of max V_i < min V_i on J^R_i',(s.V+s.eps*lmax*F.w(1+s.eps))/2<s.V-s.eps*lmax*F.w(1+s.eps)*(1+T4))
        # sum of gains: j<=8 with p_j = sup |P(a,m_{j-1})| w/2 over a in J^R (largest for the leftmost a and the rightmost m); j>=9: |P|<=2.6((D+delta)/2)^3, D=distance of m_{j-1}
        tot=arb(0); f=arb(2); m=inf(s.xL)
        for j in range(1,9):
            p=amag(F.RPg(1+s.eps,m)[1])*F.w(1+s.eps)/2; tot+=f*p*p/(arb('0.95')*s.K); f=2*f; m=inf(F.TM(1-s.eps,m))
        D=sup(1+s.eps-s.xL)/256        # distance (m_{j-1}-r)/T for j=9: m_j-r <= (m_{j-1}-r)/2
        for j in range(9,200):   # |P|<=2.6((D+delta)/2)^3; delta<=D: gain <= 2^j (1.3 w D^3)^2/(0.95K); delta>D: negative because 2.6 w (2 eps)^2 < 0.475 K
            p=arb('1.3')*F.w(1+s.eps)*D*D*D; tot+=f*p*p/(arb('0.95')*s.K); f=2*f; D=D/2
        s.chk('Q5c total gain <= 0.02/K',tot<arb('0.02')/s.K and arb('2.6')*F.w(1+s.eps)*4*s.eps*s.eps<arb('0.475')*s.K,(tot*s.K).str(4))
    def q67(s):
        F=s.F; l=F.lh(s.lm); W=-s.V+s.Vm+l*F.dF(ONE,s.xm)+(-s.lm*s.T*s.T*s.T*s.T).exp()*s.S(ONE,s.xm)
        s.chk('Q6  left end of J_{i+1} beaten, W>0',W>0,W.str(4))
        m=arb(0)
        for a in cells(inf(s.xL),1+s.eps if not s.c else ONE,120): m=arb(max(m.upper(),F.RPg(a,s.xL)[0].upper()))
        s.chk('Q7  lam(J^L+)+sup R<lam(rho)',s.lL+m<s.lr,'%s+%s<%s'%(s.lL.str(4),m.str(4),s.lr.str(4)))
    # ---------------- bounds for V ------------------------------------------------------------------------------------
    def points(s):
        F=s.F; pts=[(arb(0),arb(0))]            # V(sqrt3)=0
        for j in range(0,25): z=s.zL+(s.zm-s.zL)*j/24; pts.append((s.curve(z)[4],s.V1(z)))
        tr=[]; Y=[s.zm+(s.zL-s.zm)*j/6 for j in range(7)]
        yy=[(s.curve(y)[4],s.V1(y)) for y in Y]
        mm=lambda p,q:(F.TM(p[0],q[0]),(p[1]+q[1])/2-F.psi(p[0],q[0])); a0=(ONE,s.V)
        for y in yy:
            h=mm(a0,y); tr.append(h); q1=mm(a0,h); tr.append(q1); tr.append(mm(a0,q1)); tr.append(mm(q1,h))
            for y2 in yy[::2]: q3=mm(h,y2); tr.append(q3); tr.append(mm(q3,y2)); tr.append(mm(h,q3))
        s.tree_pts=tr; pts+=tr+[a0]
        pts.sort(key=lambda p:float(p[0].mid())); s.pts=pts; s.u=[F.dF(p[0],arb(0)) for p in pts]
    def Vup(s,t):
        F=s.F; best=None; ut=F.dF(t,arb(0)); P=s.pts; tl,tu=t.lower(),t.upper()
        left=[k for k in range(len(P)) if P[k][0].upper()<=tl]; right=[k for k in range(len(P)) if P[k][0].lower()>=tu]
        if not right: return None
        for k in right:
            v=P[k][1].upper(); best=v if best is None else min(best,v)
        for k in left[-14:]:
            for l in right[:14]:
                den=s.u[l]-s.u[k]
                if not den>0: continue
                fr=(ut-s.u[k])/den; fl=max(arb(0),fr.lower()); fu=min(arb(1),fr.upper()); v1=P[k][1]; v2=P[l][1]
                for f in (fl,fu): 
                    v=(v1*(1-f)+v2*f).upper(); 
                    if f is fl: a=v
                    else: best=min(best,max(a,v))
        return arb(best)
    def Vlow(s,t):
        F=s.F; cor=arb(0) if s.c else s.Lam*s.Lam/(2*s.K)*F.w(ONE); u=hull(min(t.lower(),arb(1)),min(t.upper(),arb(1)))
        return s.V-cor-F.lh(s.Lp)*F.dF(ONE,u)
    # ---------------- Prop. 7.2 ----------------------------------------------------------------------------------------
    def q8(s):
        F=s.F; worst=None; lr=F.lh(s.lr)
        for z in cells(s.zc,s.zm,100):
            a,b,R,g,x=s.curve(z); vm=s.Vr+lr*F.dF(x,s.xr_); bd=None
            for t0,v0 in s.tree_pts:
                if t0.lower()>x.upper()+arb('0.02'):
                    q=((v0-vm)/F.dF(t0,x)).upper(); bd=q if bd is None else min(bd,q)
            mg=(F.lh(R)-arb(bd)).lower(); worst=min([mg]+([] if worst is None else [worst]))
        s.chk('Q8  R>lambda(m-) for z in [z^c,z^-]',worst>0,arb(worst).str(5))
        ok=True
        for z in cells(s.z+s.zeta,s.z+arb('0.05'),200):
            a=s.ta(z); R=F.RPg(a,1-2*z)[0]; ok=ok and (bool(R<0) or (bool(F.RPg(a,1-2*inf(z))[0]<0) and bool(F.D(a,1-2*z)[1]<0)))
        zz=s.z+arb('0.05'); ok=ok and bool(F.RPg(s.Ja(),1-2*zz)[0]<0) and bool(F.D(s.Ja(),1-2*zz)[1]<0)
        s.chk('Q8b R(a(b),b)<0 on [z_i+zeta,z_i+0.05]; R,R_b<0 at z_i+0.05 on J^R',ok)
    def q9(s):
        F=s.F; worst=None
        for z in cells('0.5',s.zc,100):
            a,b,R,g,x=s.curve(z); m=(s.Vi(a,g)-2*s.Vup(x)-2*F.psi(a,b)).lower(); worst=min([m]+([] if worst is None else [worst]))
        s.chk('Q9  E>0 on the curve, z in [1/2,z^c]',worst>0,arb(worst).str(5))
    def q10(s):
        """r_i<a<rho_{i+1}, b>=sqrt3: boxes in (theta_a,z), b=a+2(sqrt3-a)z"""
        F=s.F; zM=arb('1.16') if s.c else arb('1.02'); far=True; T=s.T
        lo=inf(s.xr_)
        for ta in cells(lo,ONE,300): b=ta*(1-2*zM); far=far and bool(F.RPg(ta,b)[0]<0) and bool(F.D(ta,b)[1]<0)
        st=[(ta,z,0) for ta in cells(lo,ONE,12) for z in cells('0.5',zM,12)]; n=0; worst=None; fail=None
        while st:
            ta,z,dep=st.pop(); n+=1; tb=ta*(1-2*z)
            tb=hull(max(tb.lower(),(ta.upper()*(1-2*arb(z.upper()))).lower()),min(tb.upper(),arb(0))) if tb.lower()<0 else hull(tb.lower(),arb(0))
            R,P,g=F.RPg(ta,tb); m=F.TM(ta,tb)
            if m.upper()<0 or R.upper()<0 or g.upper()<s.lr.lower() or g.lower()>s.Lp.upper(): continue
            v=s.Vup(hull(max(arb(0),m.lower()),m.upper()))
            if v is not None:
                e=s.Vlow(ta)-2*v-2*F.psi(ta,tb)
                if e>0: worst=e.lower() if worst is None else min(worst,e.lower()); continue
            if dep>18: fail=(ta,z); break
            if 2*ta.rad()>z.rad(): c=ta.mid(); st+=[(hull(ta.lower(),c),z,dep+1),(hull(c,ta.upper()),z,dep+1)]
            else: c=z.mid(); st+=[(ta,hull(z.lower(),c),dep+1),(ta,hull(c,z.upper()),dep+1)]
        s.chk('Q10 r_i<a<rho, b>=sqrt3',fail is None and far,'boxes %d'%n if fail is None else 'fail at %s %s'%(fail[0].str(5),fail[1].str(5)))
    def q11(s):
        """a<rho_{i+1}, J^L+<b<sqrt3"""
        F=s.F; r4=s.rat*s.rat*s.rat*s.rat; lc=sup(s.Lnext*r4); st=[]; n=0; fail=None; cnt=[0,0,0]
        for ta in cells(inf(s.xr_),ONE if s.c else 1+s.eps,12):
            for tb in cells(0,sup(s.xL),6): st.append((ta,tb,0))
        while st:
            ta,tb,dep=st.pop(); n+=1; lb=lc if tb.upper()<s.rat.lower() else sup(s.lL)
            R,P,g=F.RPg(ta,tb); m=F.TM(ta,tb)
            if (not s.c or ta.upper()<1) and g+lb<s.lr: cnt[0]+=1; continue           # (7.1) impossible (a>1)
            if m.lower()>s.xr_.upper():
                if R+lb<s.lr: cnt[1]+=1; continue                                        # (7.2) impossible
                v=s.Vup(m)
                if v is not None and s.Vlow(ta)-2*v-2*F.psi(ta,tb)>0: cnt[2]+=1; continue
            if dep>18: fail=(ta,tb); break
            if ta.rad()>tb.rad(): c=ta.mid(); st+=[(hull(ta.lower(),c),tb,dep+1),(hull(c,ta.upper()),tb,dep+1)]
            else: c=tb.mid(); st+=[(ta,hull(tb.lower(),c),dep+1),(ta,hull(c,tb.upper()),dep+1)]
        s.chk('Q11 a<rho, J^L+<b<sqrt3',fail is None,'boxes %d (by 7.1/7.2/E>0: %s)'%(n,cnt) if fail is None else 'fail at %s %s'%(fail[0].str(6),fail[1].str(6)))
    def q12(s):
        """rho_{i+1}<=a<J^{R,-}_{i+1}, all b: (i) b<=r_{i+1}: k0>2.6 h^2; (ii) z<=1.02: lambda(a)>g+0.16 rat^4; (iii) z>=1.02: R<0"""
        F=s.F; r4=s.rat*s.rat*s.rat*s.rat; lo=inf(s.rat); hi=sup(s.xr_)
        hm=(hi-lo*(1-s.en))/2; c=bool(s.k0>arb('2.6')*hm*hm); cR=arb(0)
        for ta in cells(lo,hi,20):
            for kk in cells(0,hm,20):
                if (ta-2*kk).upper()<lo*(1-s.en): continue
                cR=arb(max(cR.upper(),s.cub(ta,kk).upper()))
        c=c and bool(cR<arb('2.6')); s.chk('Q12a k0>2.6 h^2 for a,b in I_{i+1}',c,'hmax=%s cR=%s'%(hm.str(4),cR.str(4)))
        far=True
        for ta in cells(lo,hi,60): b=ta*(1-2*arb('1.02')); far=far and bool(F.RPg(ta,b)[0]<0) and bool(F.D(ta,b)[1]<0)
        s.chk('Q12c R,R_b<0 at z=1.02',far)
        worst=None; zend=s.z-s.zeta/3; c=bool(s.curve(zend)[4]<s.rat*(1+s.en))
        # sup_b g(a,b)/theta_a^4 as a function of theta_a: evaluated on theta-cells
        G=[]
        for ta in cells(lo,hi,12):
            m=arb(0)
            for zz in cells(0,'1.02',400): m=arb(max(m.upper(),F.RPg(ta,ta*(1-2*zz))[2].upper()/1))
            G.append((ta,m))
        for z in cells(s.zr,zend,400):
            x=s.curve(z)[4]
            if x.upper()<(s.rat*(1+s.en)).lower(): continue
            lam=s.curve(z)[2]; gm=max((m.upper() for ta,m in G if ta.overlaps(x)))
            # gm is a bound of g on the whole theta-cell; refine by scaling: g(a,b)<= (theta/theta_low)^4 not used
            mg=(lam-arb(gm)-arb('0.16')*r4).lower(); _chk([mg]); worst=(mg,z) if worst is None or mg<worst[0] else worst
        s.chk('Q12b lambda_{i+1}(a)>sup_b g+0.16 T_{i+1}^4',c and worst[0]>0,arb(worst[0]).str(4)+' at z='+worst[1].str(5))
def main(which=None):
    t0=time.time(); d=own_chain.run(verbose=False); print('chain',d['ok'],d['c'].str(30)); allok=d['ok']
    L.ctx.prec=420
    K=Kx=None; eps=arb(0)
    for i in range(11):
        if i<10:
            F=Fn(d['T'][i]); rat=own_chain.tz(F,d['Z'][i]); Z=Zone(i,F,d['Z'][i],d['V'][i],K,Kx,eps,rat,own_chain.gz(Fn(d['T'][i+1]),d['Z'][i+1]))
        else:
            F=Fn(d['T'][10],True); z=hull('0.7994812','0.7994815'); Z=Zone(10,F,z,hull('0.08197','0.081975'),K,Kx,eps,hull('0.200517','0.200520'),own_chain.gz(F,z))
        r=Z.run(); allok=allok and r; K,Kx,eps=Z.Kn,Z.Kx,Z.en
        print('  => zone',i if i<10 else '>=10','CERTIFIED' if r else 'NOT CERTIFIED','(%.0f s)'%(time.time()-t0),flush=True)
        if which is not None and i>=which: break
    print('ALL:',allok)
if __name__=="__main__": main(int(sys.argv[1]) if len(sys.argv)>1 else None)
