# Curated by Paata Ivanisvili
# Verifies P(t,phi) > 0 on {0<=t<=t1, cos(phi) >= t(De-2)/2}: Taylor forms on boxes, all errors enclosed. usage: region3_verify.py name kappa M
import sys,time,math
from region3 import *
from flint import arb_poly
from multiprocessing import Pool
KP=1.4                                   # Cauchy radius r = 1/(KP*Amax)
def psi_an(a,z,p,beta):                  # truncated Stirling function (closed form), complex ball z
    one=1+z*A(a); s=(1/z+A(a)-arb(1)/2)*one.log()-A(a); q=z/one; q2=q*q; w=q
    for k in range(1,p): s+=beta[k]*w; w=w*q2
    return s
def tails(F,M,t1):
    """bounds for (tail of the series + Stirling remainder)/sin(phi), divided by t^{2K+1}, at t=t1 (monotone in t)"""
    ctx.prec=300; p=(M+3)//2+1; assert 2*p-1>M; beta=[None]+[arb(fmpq.bernoulli(2*k))/(2*k*(2*k-1)) for k in range(1,p+1)]; r=1/(arb(KP)*A(F.Amax)); n=64; Up={};Lo={}
    zs=[(acb(0,(arb(2*i+1)/2/n+arb(0,0.5/n*(1+1e-12)))*arb.pi()).exp())*r for i in range(n)]            # half circle, the rest by conjugation
    for u,a in F.al.items():
        Up[u]=[(psi_an(a,z,p,beta).real).upper() for z in zs]; Lo[u]=[(-psi_an(1-a,z,p,beta).real).upper() for z in zs]
    S={}
    for (u,v) in F.pairs:
        S[u,v]=max(arb(x+y).exp().upper() for x,y in zip(Up[u],Lo[v])); S[v,u]=max(arb(x+y).exp().upper() for x,y in zip(Up[v],Lo[u]))
    x=(arb(t1)/r); T1=arb(0); T2=arb(0); rho=1/arb(t1); z0=rho-2-A(F.Amax); us=min(F.us); varpi=arb(1)/2-arb(us)/2+1; th=(arb.pi()/2+(varpi/z0).asin()); sec=1/(th/2).cos()
    eps=abs(beta[p])*sec**(2*p)/z0**(2*p-1); assert float(eps)<1e-6; assert (2*p-1)>(2*F.K+2); ex=(4*eps).exp()-1; wmin=min(u+v for u,v in F.pairs)
    kap2=(2*(A(F.De)-arb(min(wmin,0))/2)*(1/(rho-3)+1/(rho-2)**2)).exp()
    for (u,v) in F.pairs:
        off=F.top-u-v; Mw=max(M-off,0); xx=x*(1+arb(2)/(Mw+1)); assert xx<1
        ser=2*S[u,v]*S[v,u]*(Mw+1)*(Mw+2)/2*x**(Mw+1)/(1-xx)
        T1+=abs(F.c[u,v])*arb(t1)**(off-2*F.K-1)*ser; T2+=abs(F.c[u,v])*arb(t1)**(off-2*F.K-1)*S[u,v]*S[v,u]*ex*kap2*rho
    assert M-F.top>2*F.K+2
    return (T1+T2).upper(),float((T1).log().mid()/arb(10).log().mid()),float((T2).log().mid()/arb(10).log().mid())
QQ=10; GL=None              # GL: data of the current form, inherited by the worker processes (fork)
def strip(args):                          # one phi-interval, all t
    ph0,dp=args; F,E,t1,err=GL; ctx.prec=PREC; nr=len(E); np_=len(E[0])-1; ctx.cap=QQ+1
    c=arb_series([arb(ph0),1]).cos(); U=[None,arb_series([1]),2*c]
    for p in range(3,np_+1): U.append(2*c*U[-1]-U[-2])
    # Taylor polynomials in t for each order q in phi; remainder: |d^{q}U_{p-1}|/q! <= p (p-1)^q/q!
    R=[]
    for q in range(QQ+1): R.append(arb_poly([sum((E[n][p]*U[p][q] for p in range(1,np_+1)),arb(0)) for n in range(nr)]))
    fac=arb(dp)**(QQ+1)/arb(math.factorial(QQ+1)); rem=arb_poly([(sum((abs(E[n][p])*p*arb(p-1)**(QQ+1) for p in range(2,np_+1)),arb(0))*fac).upper() for n in range(nr)])
    st=[(0.0,t1)]; cnt=0; mn=math.inf; y_lo=float(F.De-2)/2; cosmax=math.cos(max(ph0-dp,0))+1e-12
    while st:
        a,b=st.pop(); 
        if a*y_lo>cosmax: continue        # outside of the domain cos(phi) >= t(De-2)/2
        t0=(a+b)/2; h=(b-a)/2; cnt+=1; sh=arb_poly([arb(t0),1]); s=arb(0); val=None
        for q in range(QQ+1):
            w=R[q](sh); dq=arb(dp)**q; hh=arb(1)
            for i in range(w.degree()+1):
                if q==0 and i==0: val=w[0]
                else: s+=abs(w[i])*hh*dq
                hh*=h
        low=val-s-rem(arb(b))-err
        if low>0: mn=min(mn,float(low)); continue
        if h<t1*2.0**-14 or val<=0: return (False,ph0,dp,t0,h,float(val),cnt)
        st+=[(a,t0),(t0,b)]
        if cnt>60: return (None,ph0,dp,t0,h,float(val),cnt)      # too many t-boxes: split phi
    return (True,ph0,dp,0,0,mn,cnt)
def verify(F,kappa,M):
    global GL
    ok,_=exact_cancellation(F); assert ok; ctx.prec=PREC; E=build(F,M); t1=float((1/(arb(kappa)*A(F.Amax))).lower()); t1=math.floor(t1*2**40)/2**40; err,l1,l2=tails(F,M,t1); ctx.prec=PREC; GL=(F,E,t1,err); pool=Pool(8)
    n0=48; top=1.5707964; todo=[(top*(2*i+1)/(2*n0),top/(2*n0)*(1+1e-12)) for i in range(n0)]; tot=0; mn=math.inf; strips=0
    while todo:
        new=[]
        for r in pool.imap_unordered(strip,todo):
            tot+=r[-1]; strips+=1
            if r[0]: mn=min(mn,r[5]); continue
            if r[0] is False and r[5]<=0 or r[2]<top/n0*2.0**-9: pool.terminate(); return False,r,t1,err,l1,l2,tot,strips
            new+=[(r[1]-r[2]/2,r[2]/2*(1+1e-12)),(r[1]+r[2]/2,r[2]/2*(1+1e-12))]
        todo=new
    pool.terminate(); return True,mn,t1,err,l1,l2,tot,strips
if __name__=="__main__":
    names=sys.argv[1].split(','); kappa=float(sys.argv[2]); M=int(sys.argv[3])
    if True:
        for f in FILES:
            nm=os.path.basename(f)[:-5]
            if names!=['all'] and nm not in names: continue
            t=time.time(); F=Form(f); r=verify(F,kappa,M)
            print(nm,'region III',('OK, min lower bound %.3g'%r[1]) if r[0] else 'FAILED %s'%(r[1],),'| rho_a = %.2f, M=%d, error bound %.2g (log10 series %.1f, Stirling %.1f), boxes %d, strips %d, %.0fs'%(1/r[2],M,float(r[3]),r[4],r[5],r[6],r[7],time.time()-t),flush=True)
