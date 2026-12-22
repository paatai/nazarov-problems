# Curated by Paata Ivanisvili
"""Second proof for n = 6: verification of second_n6_certificates.json (Section 7.5 of the paper "The eighth Busemann-Petty problem in dimensions
five and six") in ball arithmetic (python-flint, 200 bits).
All functions of x=rho are polynomials on finitely many intervals.  P>0 on [m-r,m+r] is proved by P(m+rt)=c_0+c_1t+..., c_0>|c_1|+|c_2|+...
The inequalities for the sections (variable t=1-c) and for the moment constants (variable beta) are proved with Taylor polynomials and an interval
bound of the remainder.  The parameters are read as exact decimal numbers.  usage: python3 second_n6.py second_n6_certificates.json [first last]"""
import json,sys,time
from fractions import Fraction as Fr
from math import comb,factorial
from flint import arb,arb_poly,arb_series,fmpq,ctx
ctx.prec=200; NB=[0,0]; PS=(1,3,4,6,8,12,20)
A=lambda f: arb(fmpq(Fr(f).numerator,Fr(f).denominator))
dnf=lambda z: float(z.lower())*(1-1e-15)
upf=lambda z: float(z.upper())*(1+1e-15)
q=lambda a,b=1: arb(a)/b
third=q(2,3); nu4s=q(9,1225); nud=q(1,25)-nu4s; PI=arb.pi(); kap5=8*PI**2/15; kap6=PI**3/6; phB=kap5/(kap6*arb(8).sqrt()); X1=arb_poly([0,1])
def positive(P,a,b,lim=20000):
    """P>0 on [a,b], a<=b floating-point numbers"""
    st=[(a,b)]; n=0
    while st:
        u,v=st.pop(); NB[0]+=1; n+=1; m=(u+v)/2; r=max(v-m,m-u)*(1+1e-15); c=P(arb_poly([arb(m),arb(r)])).coeffs()
        if not c: return False
        s=c[0]
        for z in c[1:]: s=s-abs(z)
        if s>0: continue
        if v-u<1e-10 or n>lim: return False
        st+=[(u,m),(m,v)]
    return True
def lower(f,m,r,n=4):
    try: return lower_(f,m,r,n)
    except ValueError: return arb(-1)                      # a denominator or radicand is not bounded away from 0 on this interval
def lower_(f,m,r,n):
    t=f(arb_series([arb(m),1],prec=n)).coeffs(); w=f(arb_series([arb(m,r),1],prec=n+1)).coeffs(); s=t[0] if t else arb(0); R=arb(r); p=arb(1)
    for z in t[1:]: p=p*R; s=s-abs(z)*p
    if len(w)>n: s=s-abs(w[n])*R**n
    return s
def pos1(f,a,b,wmax=.13,wmin=1e-7):
    """f>0 on [a,b], f built from arb_series operations"""
    st=[(a,b)]
    while st:
        u,v=st.pop(); NB[1]+=1; m=(u+v)/2; r=max(v-m,m-u)*(1+1e-15)
        if v-u<=wmax and lower(f,m,r)>0: continue
        if v-u<wmin: return False
        st+=[(u,m),(m,v)]
    return True
# ---- Lemma 3.2(b): moment constants
def Jp(p,b):
    s=b**(p+1)*q(1,p+1); c=1-b; bp=[arb(1)]; cp=[arb(1)]
    for _ in range(p): bp.append(bp[-1]*b); cp.append(cp[-1]*c)
    for j in range(p+1): s=s+c*bp[p-j]*cp[j]*q(comb(p,j)*factorial(j)*120,factorial(j+6))
    return s
def bpc(p): return (q(p+1,2)).gamma()*2/(q(1,2).gamma()*(q(6+p,2)).gamma())*q(6,6+p)*arb(8).sqrt()**p
def check_table(T,used):
    ok=True
    for p in PS:
        c=1/bpc(p)
        for i in sorted(used[p]):
            a,l=A(T[str(p)][i][0]),A(T[str(p)][i][1]); sg=1 if p>2 else -1
            def f(b):
                j0,j2,jp=Jp(0,b),Jp(2,b),Jp(p,b); w=(j0/j2).sqrt(); return sg*(a-jp/j0*w**p*c)+l/(2*j0*w*phB)      # Phi=(J2/J0)^(1/2)/(2J0)
            good=l>=0 and pos1(f,0.,1.,.02); ok&=bool(good)
            if not good: print('  moment constant fails p=%d i=%d'%(p,i))
    return ok
# ---- sections, variable t=1-c
def m0(t): return (((((t+1)*t+1)*t+1)*t+1)*t+1)*q(1,6)
def m2(t): return (((((21*t+15)*t+10)*t+6)*t+3)*t+1)*q(1,168)
bU=lambda t: m2(t).sqrt()/(2*m0(t)*m0(t).sqrt()*phB)
hU=lambda t: (m0(t)/m2(t)).sqrt()
val=lambda b,y: b*(1/y-y)+(1-1/y**6)*q(1,3)
def ystar(b):
    """interval containing the solution of b(y^5+y^7)=2"""
    g=lambda y: b*(arb(y)**5+arb(y)**7)-2
    lo,hi=.3,4.
    for _ in range(60):
        m=(lo+hi)/2; z=g(m)
        if z<0: lo=m
        elif z>0: hi=m
        else: break
    return lo,hi
CG={}
def G0(a):
    """upper bound of sup_y val at the number a (floating-point), and b=a^7"""
    if a not in CG:
        b=arb(a)**7; lo,hi=ystar(b); assert (b*(arb(lo)**5+arb(lo)**7)<=2) and (b*(arb(hi)**5+arb(hi)**7)>=2); CG[a]=(b,b*(1/arb(lo)-arb(lo))+(1-1/arb(hi)**6)*q(1,3))
    return CG[a]
def chord(phi,a1,a2):
    """phi(a)-G0(a)>0 on [a1,a2]; G0 is convex in b=a^7, so G0<=chord in b; a^7 is convex, so chord(b(a))<=chord in a if its slope is >=0, else use the tangent bound by intervals"""
    b1,g1=G0(a1); b2,g2=G0(a2); sl=(g2-g1)/(b2-b1); m=(a1+a2)/2; r=(a2-a1)/2*(1+1e-15)
    P=phi(X1)-g1-sl*(X1**7-b1); c=P(arb_poly([arb(m),arb(r)])).coeffs(); s=c[0]
    for z in c[1:]: s=s-abs(z)
    return s>0
def low(phi,a1,a2):
    st=[(a1,a2)]
    while st:
        u,v=st.pop(); NB[1]+=1
        if v-u<.06 and chord(phi,u,v): continue
        if v-u<1e-7: return False
        m=(u+v)/2; st+=[(u,m),(m,v)]
    return True
def gamma_ok(phi,K,L,alow,ztab,near=None):
    """phi(a)-g_i>=Gamma(a,max(H,z_i)), a=K b(t), H=L h(t), 0<=t<=1, and phi(a)-g_i>=Gamma(a,z_i) for alow<=a<=K b(1), all i"""
    a=lambda t:K*bU(t); H=lambda t:L*hU(t); at={}
    def aend(t):
        if t not in at: at[t]=a(arb(t))
        return at[t]
    for z,g in ztab:
        zz=arb(0) if z is None else A(z); gg=A(g); ph=lambda s:phi(s)-gg
        fz=lambda t: ph(a(t))-val(a(t)**7,zz); fH=lambda t: ph(a(t))-val(a(t)**7,H(t)); st=[(0.,1.)]
        while st:
            u,v=st.pop(); NB[1]+=1; m=(u+v)/2; r=(v-u)/2*(1+1e-15)
            if near and z is None and aend(v)>near[0] and aend(u)<near[1]: continue        # here the value psi of Section 7.5 is used
            if v-u<=.13:
                amin=aend(v); amax=aend(u); Hmin=L*hU(arb(v)); done=False          # a and H decrease in t
                bm=dnf(amin); bq=arb(bm)**7
                if Hmin>=zz or z is None:
                    if bq*(Hmin**5+Hmin**7)>2 and lower(fH,m,r)>0: done=True
                else:
                    if bq*(zz**5+zz**7)>2 and lower(fz,m,r)>0: done=True           # Gamma(a,max(H,z))<=Gamma(a,z)
                    if not done and bq*(Hmin**5+Hmin**7)>2 and lower(fH,m,r)>0: done=True
                if not done and chord(ph,bm,upf(amax)): done=True
                if done: continue
            if v-u<1e-7: return False
            st+=[(u,m),(m,v)]
        a1,a2=dnf(alow),upf(aend(1.))
        if a1<a2:                                                                  # sections smaller than K b(1)
            if z is None or not (arb(a1)**7*(zz**5+zz**7)>2): 
                if not low(ph,a1,a2): return False
            else:
                if not pos1(lambda s:ph(s)-val(s**7,zz),a1,a2): return False
    return True
# ---- caps on S^5
capV=lambda b: q(8)/(3*PI)*(q(3)*b/8-(2*b).sin()/4+(4*b).sin()/32)
def capb(M):
    """upper and lower bound of the radius of the cap of measure M"""
    lo,hi=0.,3.14159
    for _ in range(50):
        m=(lo+hi)/2; z=capV(arb(m))
        if z<M: lo=m
        elif z>M: hi=m
        else: break
    return lo,hi
def Bconst(xj,Mj,ztab,s6):
    """lower bound of B_j/M_j; V(beta(M)+th)/M decreases in M, so M_j may be increased"""
    if Mj>=1: M=arb(1); blo=PI
    else: M=Mj; blo=arb(capb(Mj)[0])
    s=arb(0); g0=arb(0)
    for z,g in ztab:
        if z is None: continue
        c=A(z)*s6/xj; gg=A(g)
        if c<1: b=blo+c.acos(); s=s+(gg-g0)*(capV(b) if b<PI else (arb(1) if b>PI else capV(arb(dnf(b)) if arb(dnf(b))<PI else PI)))
        g0=gg
    return s/M
def ball(r,lo,hi,comb_,l1,l2,N1,N2,y,X):
    """F_1(x)-(16/5)(1-m_1)y>=t0 (x-1)^2 on [lo,hi], inequality (7.4)"""
    bp=lambda v: (float(Fr(v))*(1+1e-15),float(Fr(v))*(1-1e-15)); Z=arb_poly([0]); F=X1*X1; xa,xb=Fr(r['x1']),Fr(r['x2']); Xa=A(xa)**8-1; Xf=X-Xa; dd=A(r['dd']); GG=y-dd*X; G2=(A(xb)**5-1)-dd*(A(xb)**8-1); Gf=GG-G2
    def cert(c,pieces):
        P=comb_(c,A(c[0])*arb_poly([1])); return P is not None and all(u>=v or positive(P-f,u,v) for f,u,v in pieces)
    ok=[cert(r['cd'],[(Z-F,lo,hi)]),cert(r['cX'],[(Z,lo,bp(xa)[0]),(Xf,bp(xa)[1],hi)]),cert(r['cY'],[(Z,lo,bp(xb)[0]),(Gf,bp(xb)[1],hi),(Z-Gf,bp(xb)[1],hi)]),xa>1,xb>1,all(v>1 for v in r['lev'])]
    B1=-A(r['cd'][0]); BX=A(max(0,r['cX'][0])); Bf=A(max(0,r['cY'][0])); C=A(r['C']); ok.append(B1<=1); ztab=[(None,Fr(0))]; g0=Fr(0)
    for z,g in zip(r['z'],r['gl']):
        if g>g0: ztab.append((z,g)); g0=g
    ok.append(all(p[0]<s[0] for p,s in zip(ztab[1:],ztab[2:]))); near=(q(97,100),q(103,100)); ys=arb(ystar(near[0]**7)[1]); GY=ys**4*(1+ys*ys)**3/(2*(5+7*ys*ys)); ok.append(near[0]**7*(ys**5+ys**7)>=2 and GY/2*sum((near[1]**j for j in range(7)),arb(0))**2<=C)
    th2=arb(1) if Fr(r['N2'])**2>=Fr(r['l1']) else N2/l1.sqrt(); s6=N2**q(1,6); ok.append(gamma_ok(lambda s:C*(s-1)*(s-1),th2,(l1/8).sqrt()/s6,N1/l2.sqrt()*bU(arb(1)),ztab,near))
    v1=N1**third; v2=N2**third; ok.append(sum(r['om'])<=1 and min(r['om'])>=0 and r['ep']>0 and r['ey']>0 and r['t0']>0); steps=[]
    for xj,om,c in zip(r['lev'],r['om'],r['cM']): ok.append(cert(c,[(Z,lo,bp(xj)[0]),(arb_poly([1]),bp(xj)[1],hi)]) and c[0]>0); steps.append((Fr(xj),v1*A(om)*Bconst(A(xj),A(c[0]),ztab,s6)))
    if not all(ok): print('   ball: conditions',[bool(v) for v in ok]); return False
    k,ep,ey=A(r['k']),A(r['ep']),A(r['ey']); cy=v2*C*nud; base=9*F*F-8*(1+B1)*F+8*B1-1-third*(F*F*F-1)-v2*C*nu4s*y*y-q(16,5)*(1-B1)*y-A(r['t0'])*(X1-1)*(X1-1)
    br=sorted(set([xa,xb]+[s[0] for s in steps])); br=[b for b in br if float(b)<hi]; ed=[None]+br+[None]
    for i in range(len(ed)-1):
        L,U=ed[i],ed[i+1]; u=lo if L is None else bp(L)[1]; v=hi if U is None else bp(U)[0]; a_far=L is not None and L>=xa; b_far=L is not None and L>=xb; W=F-k*(Xa if a_far else X)-1; Y=G2 if b_far else GG
        P=base-5*(1+ep)*W*W-cy*(1+ey)*Y*Y
        if a_far: P=P-100*(1+1/ep)*k*k*BX*Xf
        for s,h in steps:
            if L is not None and L>=s: P=P+h
        if L is None:                                  # double zero at x=1: P(1+u)=c_0+c_1u+c_2u^2+..., c_0=c_1=0
            c=P(arb_poly([1,1])).coeffs()
            if not (c[0].contains(0) and c[1].contains(0) and abs(c[0])<arb(10)**-40 and abs(c[1])<arb(10)**-40): return False
            if not positive(arb_poly(c[2:]),float(arb(u-1).lower())*(1+1e-14),(v-1)*(1+1e-14)): return False
        else:
            for sg in ((1,-1) if b_far else (0,)):
                if not positive(P-sg*20*cy*(1+1/ey)*Bf*Gf if sg else P,u,v): return False
    return True
def moments(l1,l2,N1,N2,ki,T,hi):
    """the functions H of the list used in Section 7.5"""
    x=X1; x2=x*x; x6=x2*x2*x2; x8=x6*x2; smax=l2.sqrt()/N1; G=[x8-l2*x6,l1*x6-x8,x6-N2,N1-x6]
    for p,i in zip(PS,ki):
        a,l=A(T[str(p)][i][0]),A(T[str(p)][i][1])
        if not (a+l*smax>0 if p>2 else a-l*smax>0): raise SystemExit('moment constant not positive')
        G.append((x**(6+p)-(a+l*smax)*l2.sqrt()**p*x6)*(1/arb(hi)**p) if p>2 else (a-l*smax)*l1.sqrt()*x6-x6*x)
    return G
def covering(z):
    """the intervals of lambda cover [1,8/3]; for each of them 1<=N<=lambda^(1/2) gives N-<N<N+, and the cells cover [N-,N+]"""
    S,C,T=z['strips'],z['cells'],z['K']; ok=S[0]['l1']==1 and all(a['l2']==b['l1'] for a,b in zip(S,S[1:])) and S[-1]['l2']>=Fr(8,3); used=0; print('intervals of lambda:',len(S),'cover [1,8/3]' if ok else 'DO NOT COVER')
    for s in S:
        l1,l2=A(s['l1']),A(s['l2']); lo,hi=dnf((q(3,8)*l1).sqrt()),upf((q(7,2)*l2).sqrt()); G=moments(l1,l2,arb(1),l2.sqrt(),s['ki'],T,hi); y=X1**5-1; x6=X1**6; good=s['l1']<s['l2']
        for c,sg in ((s['lo'],1),(s['hi'],-1)):
            P=A(c[0])+A(c[1])*y+sg*x6
            for b,g in zip(c[2:],G): P=P+A(b)*g
            good&=min(c[2:])>=0 and positive(P,lo,hi)
        c=[r for r in C if r['l1']==s['l1'] and r['l2']==s['l2']]; used+=len(c); good&=len(c)>0 and c[0]['N1']<=max(1,-s['lo'][0]) and c[-1]['N2']>=s['hi'][0] and all(a['N2']==b['N1'] for a,b in zip(c,c[1:])) and all(r['N1']<r['N2'] for r in c)
        if not good: print('  covering fails at lambda =',float(s['l1'])); ok=False
    return bool(ok and used==len(C))
def record(r,T):
    l1,l2,N1,N2=[A(r[k]) for k in ('l1','l2','N1','N2')]; x=X1; x2=x*x; x4=x2*x2; x6=x4*x2; x8=x4*x4; y=x4*x-1; X=x8-1; lo,hi=dnf((q(3,8)*l1).sqrt()),upf((q(7,2)*l2).sqrt()); G=moments(l1,l2,N1,N2,r['ki'],T,hi)
    def comb_(c,base):
        if min(c[2:])<0: return None
        P=base+A(c[1])*y
        for b,g in zip(c[2:],G):
            if b!=0: P=P+A(b)*g
        return P
    if r['kind']=='ball': return ball(r,lo,hi,comb_,l1,l2,N1,N2,y,X)
    if r['kind']=='empty': P=comb_([0]+r['E'],arb_poly([0])); return P is not None and positive(P,lo,hi)
    bp=lambda v: (float(Fr(v))*(1+1e-15),float(Fr(v))*(1-1e-15))                    # upper and lower floating-point neighbours of a break point
    def cert(c,pieces):
        P=comb_(c,A(c[0])*arb_poly([1])); return P is not None and all(u>=v or positive(P-f,u,v) for f,u,v in pieces)
    Z=arb_poly([0]); F=x2; xa,xb=Fr(r['x1']),Fr(r['x2']); Xa=A(xa)**8-1; Xf=X-Xa; dd=A(r['dd']); GG=y-dd*X; G2=(A(xb)**5-1)-dd*(A(xb)**8-1); Gf=GG-G2
    ok=[cert(r['cu'],[(F,lo,hi)]),cert(r['cd'],[(Z-F,lo,hi)]),cert(r['cX'],[(Z,lo,min(hi,bp(xa)[0])),(Xf,max(lo,bp(xa)[1]),hi)]),cert(r['cY'],[(Z,lo,min(hi,bp(xb)[0])),(Gf,max(lo,bp(xb)[1]),hi),(Z-Gf,max(lo,bp(xb)[1]),hi)])]
    ok.append(r['w0']+r['hh']>=r['cu'][0] and r['w0']-r['hh']<=-r['cd'][0] and r['hh']>=0); w0,hh=A(r['w0']),A(r['hh'])
    BX=A(max(0,r['cX'][0])); Bf=A(max(0,r['cY'][0])); de,al,gm=[A(v) for v in r['g']]; ok.append(r['g'][0]>=0 and r['g'][2]>=0 and r['ep']>0 and r['ey']>0)
    ztab=[(None,Fr(0))]; g0=Fr(0)
    for z,g in zip(r['z'],r['gl']):
        if g>g0: ztab.append((z,g)); g0=g
    ok.append(all(p[0]<s[0] for p,s in zip(ztab[1:],ztab[2:])))
    th2=arb(1) if Fr(r['N2'])**2>=Fr(r['l1']) else N2/l1.sqrt(); th1=N1/l2.sqrt(); s6=N2**q(1,6); phi=lambda s: (s-1)*((s-1)*gm+al)+de
    ok.append(gamma_ok(phi,th2,(l1/8).sqrt()/s6,th1*bU(arb(1)),ztab))
    v1=N1**third; v2=N2**third; Nh=A(r['Nh']); ok.append(sum(r['om'])<=1 and min(r['om']+[Fr(0)])>=0); steps=[]
    for xj,om,c in zip(r['lev'],r['om'],r['cM']):
        ok.append(cert(c,[(Z,lo,min(hi,bp(xj)[0])),(arb_poly([1]),max(lo,bp(xj)[1]),hi)]) and c[0]>0); steps.append((Fr(xj),v1*A(om)*Bconst(A(xj),A(c[0]),ztab,s6)))
    k,k0,d0,mu=[A(v) for v in r['F']]; ep,ey=A(r['ep']),A(r['ey']); cy=v2*gm*nud; one=arb_poly([1])
    base=x4+8*(F-w0)*(F-w0)-8*hh*hh-Nh**third-third/Nh**q(1,3)*(x6-Nh)-v2*(de+gm*nu4s*y*y); base=comb_([0,-Fr(r['F'][3])]+r['b'],base)
    if base is None: return False
    if not all(ok): print('   conditions not proved:',[i for i,v in enumerate(ok) if not v],'of',len(ok)); return False      # 0-3 cu,cd,cX,cY; 4 centre; 5 signs; 6 levels z; 7 Gamma; 8 om; 9.. cM
    br=sorted(set([xa,xb]+[s[0] for s in steps])); br=[b for b in br if lo<float(b)<hi]; ed=[None]+br+[None]
    for i in range(len(ed)-1):
        L,U=ed[i],ed[i+1]; u=lo if L is None else bp(L)[1]; v=hi if U is None else bp(U)[0]; a_far=L is not None and L>=xa; b_far=L is not None and L>=xb
        P=base-5*(1+ep)*((F-k*(Xa if a_far else X)-k0)*(F-k*(Xa if a_far else X)-k0))-cy*(1+ey)*((G2-d0)*(G2-d0) if b_far else (GG-d0)*(GG-d0))
        if a_far: P=P-100*(1+1/ep)*k*k*BX*Xf
        for s,h in steps:
            if L is not None and L>=s: P=P+h
        for sg in ((1,-1) if b_far else (0,)):
            if not positive(P-sg*20*cy*(1+1/ey)*Bf*Gf if sg else P,u,v): print('   F fails on [%.4f,%.4f]'%(u,v)); return False
    return True
if __name__=='__main__':
    z=json.load(open(sys.argv[1]),parse_float=Fr); C=z['cells']; a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,len(C)); t0=time.time(); used={p:set() for p in PS}
    for r in C+z['strips']:
        for p,i in zip(PS,r['ki']): used[p].add(i)
    tk=check_table(z['K'],used); print('moment constants (Lemma 3.2(b)):',sum(len(v) for v in used.values()),'verified' if tk else 'FAILED','%.0fs'%(time.time()-t0),flush=True); cov=covering(z); print('covering of (lambda,N):','complete' if cov else 'INCOMPLETE','%.0fs'%(time.time()-t0),flush=True); bad=[]
    for i in range(a,min(b,len(C))):
        t1=time.time(); g=record(C[i],z['K'])
        if not g: bad.append(i); print('FAILED record',i,C[i]['kind'],float(C[i]['l1']),float(C[i]['N1']),'%.1fs'%(time.time()-t1),flush=True)
        if (i+1)%10==0: print('record',i+1,'failed',len(bad),'%.0fs'%(time.time()-t0),flush=True)
    print('records %d..%d of %d, failed %d, polynomial boxes %d, other boxes %d, %.0fs'%(a,min(b,len(C))-1,len(C),len(bad),NB[0],NB[1],time.time()-t0)); print('ALL VERIFIED' if tk and cov and not bad and (a,b)==(0,len(C)) else 'verified in this range' if tk and cov and not bad else 'SOMETHING FAILED')
