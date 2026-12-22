# Curated by Paata Ivanisvili
"""SECOND, independent verification of certificate5.json (Lemma 7 of the report), in ball arithmetic (python-flint, 160 bits). It shares no code with
verify5.cpp and uses another method.  In the variable s=(ra+x)^(1/2) we have x=s^2-ra and W=ra^(1/2)[(2/3)s^3-2ra s]-const, so every function of x in
Section 6 is a POLYNOMIAL in s (degree at most 28).  A polynomial P is positive on [m-r,m+r] if P(m+rt)=c_0+c_1t+... has c_0>|c_1|+|c_2|+...
The inequalities for the sections (variable t=1-c) are proved with Taylor polynomials of degree 4 and an interval bound of the fifth Taylor coefficient.
In the cell of the ball the factor (x-1)^2 is cancelled algebraically.  The covering is checked in exact rational arithmetic.
usage: python3 verify5.py [certificate5.json] [first last]     (records first..last-1 only)"""
import json,sys,time
from fractions import Fraction as Fr
from flint import arb,arb_poly,arb_series,fmpq,ctx
ctx.prec=160; NB=0; LIM=200000
A=lambda f: arb(fmpq(Fr(f).numerator,Fr(f).denominator))
def dnf(z): return float(z.lower())*(1-1e-15)
def upf(z): return float(z.upper())*(1+1e-15)
def positive(P,a,b):
    """P>0 on [a,b] (a,b>0 floating-point numbers)"""
    global NB
    st=[(a,b)]; n=0
    while st:
        u,v=st.pop(); NB+=1; n+=1; m=(u+v)/2; r=max(v-m,m-u)*(1+1e-15); c=P(arb_poly([arb(m),arb(r)])).coeffs(); s=c[0]
        for z in c[1:]: s=s-abs(z)
        if s>0: continue
        if v-u<1e-11 or n>LIM: return False
        st+=[(u,m),(m,v)]
    return True
# with t=1-c: 5m0=1+t+t^2+t^3+t^4 and 105m2=1+3t+6t^2+10t^3+15t^4
def m0(t): return ((((t+1)*t+1)*t+1)*t+1)*(arb(1)/5)
def m2(t): return ((((15*t+10)*t+6)*t+3)*t+1)*(arb(1)/105)
b0=8*arb(7).sqrt()/15/arb(3).sqrt()
def lower(f,m,r,n=5):
    """lower bound of f on [m-r,m+r]: Taylor polynomial at m, remainder from the series over the whole interval"""
    t=f(arb_series([arb(m),1],prec=n)).coeffs(); q=f(arb_series([arb(m,r),1],prec=n+1)).coeffs(); s=t[0]; R=arb(r); p=arb(1)
    for z in t[1:]: p=p*R; s=s-abs(z)*p
    if len(q)>n: s=s-abs(q[n])*R**n
    return s
def sections(phi,K,L,quick=None):
    """phi(a)>=Gamma(a,x) for a=K m2^(1/2)m0^(-3/2), x=L(m0/m2)^(1/2), 0<=c<=1, in the variable t=1-c; a, x and a x=K L/m0 decrease in t"""
    global NB
    a=lambda c:K*m2(c).sqrt()/(m0(c)*m0(c).sqrt()); x=lambda c:L*(m0(c)/m2(c)).sqrt(); g0=lambda z:z**5*(z-arb(6)/5)+arb(1)/5
    f1=lambda c:phi(a(c))-g0(a(c))
    def f2(c): z,w=a(c),x(c); iw=1/w; return phi(z)-z**6*(1-w)-(1-iw**5)*(arb(1)/5)
    st=[(0.,1.)]
    while st:
        u,v=st.pop(); NB+=1; m=(u+v)/2; r=(v-u)/2
        if quick and quick(a(arb(u))): continue
        if v-u<=.125 and lower(f1,m,r)>0: continue
        if v-u<=.125 and K*L/m0(arb(v))>1 and lower(f2,m,r)>0: continue
        if v-u<1e-7: return False
        st+=[(u,m),(m,v)]
    return True
def strip(s):
    l1,l2=A(s['l1']),A(s['l2']); x=arb_poly([0,1]); x2=x*x; x5=x2*x2*x; x7=x5*x2; y=x2*x2-1; G=(x7-l2*x5,l1*x5-x7); lo,hi=dnf((3*l1/7).sqrt()),upf((3*l2).sqrt()); ok=True
    for key,sg in (('lo',1),('hi',-1)):
        d=s[key]
        if d is None: continue
        ok&=min(d[2:])>=0 and positive(A(d[0])+A(d[1])*y+A(d[2])*G[0]+A(d[3])*G[1]+sg*x5,lo,hi)
    return ok
def record(r):
    l1,l2,N1,N2,ra=[A(r[k]) for k in ('l1','l2','N1','N2','ra')]; rb=r['rb']; R=ra; sq=R.sqrt(); s1=(1+R).sqrt(); s=arb_poly([0,1]); x=arb_poly([-R,0,1]); x2=x*x; x4=x2*x2; x5=x4*x; x7=x5*x2; y=x4-1; X=x7-1
    W=sq*(arb(2)/3*s*s*s-2*R*s)-sq*(arb(2)/3*s1**3-2*R*s1); a1=sq/s1; Q=a1/4*y-W; one=arb_poly([1]); zero=arb_poly([0]); G=[x5-N2,N1-x5,x7-l2*x5,l1*x5-x7]
    if rb is not None:
        assert 0<rb<1; b=A(rb); c0=arb(3)/2*(arb(2)/3+b-2*b*b+b**3/3+2*b*b.log()); Gl=G+[c0-(1-x)*(1-x)]; Gr=G+[c0*one]
    else: Gl=Gr=G+[zero]
    slo,shi=dnf((2*R).sqrt()),upf((R+(3*l2).sqrt()).sqrt()); sm=(dnf(s1),upf(s1)); ok=[]
    def both(base,mult):
        if min(mult)<0: return False
        L=base; Rr=base
        for m,g,h in zip(mult,Gl,Gr): L=L+A(m)*g; Rr=Rr+A(m)*h
        return (slo>=sm[1] or positive(L,slo,sm[1])) and positive(Rr,max(slo,sm[0]),shi)
    if r['kind']=='empty': return both(A(r['E'][0])*y,r['E'][1:])
    v2=N2**(arb(4)/5); q=r['Q']; ok=both(A(q[0])+A(q[1])*y-Q,q[2:])
    if r['kind']=='ball':
        C,(k,d),Qb=A(r['Cs']),map(A,r['F']),A(q[0]); ok&=r['Cs']>=3 and q[0]>=0 and r['l1']==1 and r['N1']==1 and rb is None
        j=lambda z:(((z+arb(4)/5)*z+arb(3)/5)*z+arb(2)/5)*z+arb(1)/5
        ok&=sections(lambda z:C*(z-1)*(z-1),8*arb(7).sqrt()/15,(arb(1)/7).sqrt()/N2**(arb(1)/5),quick=lambda z:j(z)<=C)
        # S=W/(x-1)=Sh/(s+s1); (Q/(x-1)^2)(s+s1)^2=(a1/4)(x^2+2x+3)(s+s1)^2-(2/3)ra^(1/2)(s+e), e=2s1-3/(2s1)
        T=s+s1; Sh=sq*(arb(2)/3*(s*s+s1*s+s1*s1)-2*R); e=2*s1-3/(2*s1); qh=a1/4*(x2+2*x+3)*T*T-arb(2)/3*sq*(s+e); P=1+x+x2+x2*x+x4+x5+x5*x; Y=1+x+x2+x2*x
        assert all(abs(z)<arb(10)**-35 for z in (Sh*(s-s1)-W).coeffs()) and all(abs(z)<arb(10)**-35 for z in (qh*(s-s1)*(s-s1)-Q).coeffs())
        F=28*Sh*Sh-28*Qb*qh-18*(Sh-k*P*T)*(Sh-k*P*T)-T*T*(arb(4)/5*x2*x+arb(3)/5*x2+arb(2)/5*x+arb(1)/5+arb(1)/10+v2*C/64*(Y*Y+3*(Y-d*P)*(Y-d*P)))
        return bool(ok and positive(F,slo,shi))
    p=r['P']; w0,hh=A(r['w0']),A(r['hh']); ok&=both(A(p[0])+A(p[1])*y+Q,p[2:]) and r['w0']-r['hh']<=-q[0] and r['w0']+r['hh']>=p[0] and r['hh']>=0
    de,al,ga=r['g']; ok&=de>=0 and ga>=0; de,al,ga=A(de),A(al),A(ga); th2=arb(1) if N2*N2>=l1 or r['N2']**2>=r['l1'] else N2/l1.sqrt(); th1=N1/l2.sqrt(); phi=lambda z:(z-1)*((z-1)*ga+al)+de
    ok&=sections(phi,th2*8*arb(7).sqrt()/15,(l1/7).sqrt()/N2**(arb(1)/5)); z=arb_poly([0,1]); ok&=positive(phi(z)-z*z*z*z*z*(z-arb(6)/5)-arb(1)/5,dnf(th1*b0),upf(th2*b0))
    k,k0,d,d0,mu=[A(v) for v in r['F'][:5]]; Nh=A(r['Nh']); vh=Nh**(arb(4)/5); sl=arb(4)/5/Nh**(arb(1)/5); U=W-k*X-k0; V=y-d*X-d0
    return bool(ok and both(1-28*hh*hh-vh-v2*de+28*(W-w0)*(W-w0)-18*U*U-sl*(x5-Nh)-v2*ga/64*(y*y+3*V*V)-mu*y,r['F'][5:]))
def covering(z):
    S,C=z['strips'],z['cells']; ok=S[0]['l1']==1 and all(a['l2']==b['l1'] for a,b in zip(S,S[1:])); x=arb(3)/7; a=x**2*x.sqrt()*(1-x); b=18*arb(3).sqrt(); lm=1/(arb(9)/49+(9-arb(9)/49)*a/(a+b)).sqrt(); print('lambda_max =',lm.str(12)); ok&=bool(A(S[-1]['l2'])>lm); used=0
    for s in S:
        c=[r for r in C if r['l1']==s['l1'] and r['l2']==s['l2']]; used+=len(c); Ns=sorted(set((r['N1'],r['N2']) for r in c)); ok&=Ns[0][0]<=max(1,-s['lo'][0] if s['lo'] else 1) and Ns[-1][1]>=s['hi'][0] and all(p[1]==q[0] for p,q in zip(Ns,Ns[1:]))
        for n in Ns:
            d=sorted([r for r in c if (r['N1'],r['N2'])==n],key=lambda r:r['ra']); ok&=d[0]['ra']**2<=Fr(3)*Fr(s['l1'])/7 and all(p['rb']==q['ra'] for p,q in zip(d,d[1:])) and d[-1]['rb'] is None
    return ok and used==len(C)
if __name__=='__main__':
    f=sys.argv[1] if len(sys.argv)>1 else 'certificate5.json'; z=json.load(open(f),parse_float=Fr); n=len(z['cells']); a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,n); t=time.time()
    cov=covering(z); print('covering of (lambda,N,r0):','complete' if cov else 'INCOMPLETE'); st=[strip(s) for s in z['strips']]; print('strips %d of %d proved'%(sum(st),len(st)),flush=True); bad=[]
    for i in range(a,min(b,n)):
        if not record(z['cells'][i]): bad.append(i); print('FAILED record',i,{k:str(z['cells'][i][k]) for k in ('kind','l1','N1','ra','rb')},flush=True)
        if (i+1)%50==0: print('record %d, %d failed, %.0fs'%(i+1,len(bad),time.time()-t),flush=True)
    print('records %d..%d of %d checked, %d failed, %d boxes, %.0f s'%(a,min(b,n)-1,n,len(bad),NB,time.time()-t)); print('ALL VERIFIED' if cov and all(st) and not bad and (a,b)==(0,n) else ('verified in this range' if cov and all(st) and not bad else 'SOMETHING FAILED'))
