# Curated by Paata Ivanisvili
"""N034 paper audit 1: own rigorous check of (C6a)-(C6e) (Lemma 7.3), interval class of own_tree.py, own formulas:
R^ = int_0^H k^2 Nr/(d^2 V) dk, g^ = 2 int_0^H k^2 Ng/(UV) dk (a fixed), psi^ = int int k^2 f dC dk with the density of Proposition 2.4 (second order in C).
Zones i=0,...,6 one by one, all zones i>=7 at once (T in [0,3.8e-5]).  G is bounded above by chords through points M(p,q), below by the two tangents (7.6)."""
import numpy as np
from scipy.special import erfc
from own_tree import I,J_,S3,grid,box,dn,up,der,yM
W=1e-13
def Exp(x): return I(np.exp(x.l)*(1-W),np.exp(x.u)*(1+W))
def Em(x,T4):
    """(1-exp(-x T4))/T4 for x in [0,1]: x(1-x T4/2) <= . <= x"""
    return I(np.maximum(dn(x.l*(1-x.l*T4.u/2*(1+1e-12))),0),x.u)
def th(T,Y):
    """t^(Y) = int_0^Y exp(sqrt3 T s - T^2 s^2/2) ds, Y>=0"""
    if T.l>1e-3 and T.u-T.l<1e-8:
        F=lambda y,t: np.sqrt(np.pi/2)*(erfc((np.sqrt(3)-t*y)/np.sqrt(2))-erfc(np.sqrt(1.5)))/(np.exp(-1.5)*t); e=1e-9
        return I(np.maximum(F(Y.l,T.l)-e,0),F(Y.u,T.u)+e)
    return I(Y.l,Y.u*(1+1.7321*T.u*Y.u*1.001)*(1+1e-14))
NK=16
def mid(T,Y1,Y2):
    """for a number T>=0.02: R^, g^, psi^ at the midpoints from the definitions in double precision; the total error of the formulas is below 3e-14 before division by
    T^4, T^5 (about 20 operations and library calls with values of size at most 4)"""
    t=.5*(T.l+T.u); y1=.5*(Y1.l+Y1.u); y2=.5*(Y2.l+Y2.u); s=np.sqrt(3.); a=s-t*y1; b=s-t*y2; h=t*(y1-y2)/2; d=1+h*h; m=(a+b)/2/np.sqrt(d); ld=1.5*np.log(d); V=1-a*h; V=np.where(V>0,V,np.nan)
    R=np.log(V)-ld+(b*b-m*m)/2; P=np.log(1+b*h)-ld+(a*a-m*m)/2; F=lambda x: np.sqrt(np.pi/2)*erfc(x/np.sqrt(2)); ps=(F(a)+F(b))/2-F(m); e=3e-14; f3=np.exp(-1.5)
    dT=(T.u-T.l)*20                                                                   # T-derivatives of the scaled functions are below 20
    return I(R/t**4-e/t**4-dT,R/t**4+e/t**4+dT),I((R-P)/t**4-2*e/t**4-dT,(R-P)/t**4+2*e/t**4+dT),I(ps/(f3*t**5)-e/(f3*t**5)-dT,ps/(f3*t**5)+e/(f3*t**5)+dT)
def RG(T,Y1,Y2):
    if T.l>.02:
        R,g,_=mid(T,Y1,Y2); bad=~((1.-(S3-T*Y1)*(T*(Y1-Y2)*.5)).l>0)|np.isnan(R.l); r1=I(-.5,.5)*(Y1.u-Y1.l); r2=I(-.5,.5)*(Y2.u-Y2.l)
        with np.errstate(all='ignore'):
            Yb=I(np.where(bad,Y1.l,Y2.l),np.where(bad,Y1.u,Y2.u)); mRa,mPb,Rb,Pa,*_=der(T,Y1,Yb)     # dR/dY1=-R_a, dR/dY2=-R_b, dP/dY1=-P_a, dP/dY2=-P_b (unit T^3)
            R=R+mRa*r1+Rb*r2; g=g+(mRa+Pa)*r1+(Rb+mPb)*r2
        return I(np.where(bad,-9.,R.l),np.where(bad,9.,R.u)),I(np.where(bad,-9.,g.l),np.where(bad,9.,g.u))
    H=(Y1-Y2)*.5; a=S3-T*Y1; A=a*Y1*(S3+a); q=a.sq()-1.; R=I(0.); G=I(0.); H3=H*H.sq()
    for j in range(NK):
        x,y=j/NK,(j+1)/NK; k=H*I(x,y); h=T*k; d=1.+h.sq(); V=1.-a*h; U=1.+(a+2.*h)*h
        w2=H3*((y**3-x**3)/3); w3=H3*H*((y**4-x**4)/4); V=I(np.where(V.l>0,V.l,1e-9),np.where(V.l>0,V.u,9.)); c=1./(d.sq()*V); e=1./(U*V)
        R=R+(w2*(A-4.*a*T*k.sq()-(2.*a.sq()-4.)*T.sq()*k*k.sq()-4.*a*T*T.sq()*k.sq().sq())-w3*(5.*q))*c; G=G+2.*(w2*(A-4.*a*T*k.sq())-w3*(4.*q))*e
    return R,G
def psi(T,Y1,Y2,n=6):
    if T.l>.02:
        p=mid(T,Y1,Y2)[2]; R,g=RG(T,Y1,Y2); P=R-g; wa=Exp((3.-(S3-T*Y1).sq())*.5); wb=Exp((3.-(S3-T*Y2).sq())*.5); t4=T.sq().sq(); r1=I(-.5,.5)*(Y1.u-Y1.l); r2=I(-.5,.5)*(Y2.u-Y2.l)
        ex=lambda x: (Exp(x*t4)-1.)/t4
        return p-wa*ex(P)*.5*r1+wb*ex(R)*.5*r2                                             # psi_Y1 = wa (1-e^P)/(2T^4), psi_Y2 = wb (1-e^R)/(2T^4)
    H=(Y1-Y2)*.5; C=(Y1+Y2)*.5; tot=I(0.); H2=H.sq()
    for j in range(n):
        x,y=j/n,(j+1)/n; w=I((y**3-x**3)/3-(y**4-x**4)/4)*I(1-1e-14,1+1e-14); k=H*I(x,y); d=1.+(T*k).sq(); d35=d.sq()*d*d.sqrt(); mu=S3-T*C; s=C*(S3+mu)+3.*T*k.sq()
        f=mu*s*Exp(T*s/(2.*d))/(2.*d35); r=H*I(0,1-x); Cr=C+I(-1.,1.)*r; mr=S3-T*Cr; sr=Cr*(S3+mr)+3.*T*k.sq(); E=Exp(T*sr/(2.*d))/(2.*d35)
        f2=T*E*(-6.*mr+(2.*mr*mr.sq()-2.*T*mr*sr)/d+(-T*sr+2.*mr.sq()+mr.sq()*sr*T/d)*mr/d); tot=tot+w*(2.*f+r.sq()/3.*f2)
    return H2.sq()*tot
P_=lambda y: I(np.atleast_1d(np.asarray(y,float)))
class Far:
    def __init__(s,i,T,rho,Lam,LamN,Gi,Gn,K,dm,dp,z,zc,zs,Lp,Lm,LpN):
        s.i,s.T,s.K,s.Lam,s.G=i,T,K,Lam,Gi; s.c=(i==0); s.N=(1.,1.) if s.c else (1-dm,1+dp); s.T4=T.sq().sq(); s.Lp,s.Lm=Lp,Lm; s.name=str(i) if i<10 else ">=7"
        # graph on [zc,z]: cells, monotone in zeta
        ze=np.linspace(zc,z+.0035 if i else z+.003,4001); Zc=I(ze[:-1],ze[1:]); Ya,g,Yb,R,Ym,G1=s.graph(Zc); s.Ym,s.R,s.G1=Ym,R,G1
        r4=rho.sq().sq(); Y4=Ym.sq().sq(); lb=float((LpN*r4).max())
        # D_1(Lambda^-) from above: maximum of xi t^ - G_1 over the cells with |lambda-xi| small (outside the function is smaller, since lambda is monotone)
        k=(R.u>=Lm-.004)&(R.l<=Lm+.004); assert k[0]==False or i>=0; v=Em(P_(Lm),s.T4)*th(T,I(Ym.l[k],Ym.u[k]))-I(G1.l[k],G1.u[k]); D1=float(np.max(v.u)); s.D1=D1
        jr=np.where(R.l>=Lm)[0].max(); jl=np.where(R.u<=Lm)[0].min(); s.yr=(float(Ym.l[jl]),float(Ym.u[jr]))                                   # enclosure of the coordinate of rho_{i+1}
        q=(R/Y4); e=(np.arange(len(ze)-1)>=jr)&(ze[:-1]<=z-(.003 if i else .0007));      # nearer to z_i: own_tree.py (monotone quotient)
        ce=float(np.min(q.l[e])); assert ce>.48                      # (C6e)
        # lower bounds of G
        w0=float(Exp((3.-(S3-T).sq())*.5).max()); s.cor=0. if s.c else float(up((float(Lam.u)-Lp)**2/(2*K)*w0*(1+1e-12))); s.t1=th(T,P_(1.))
        # points for the upper bound of G
        j0=[0,300,700,1200,1800]+[int(jr)]; Yp=[1.]+[float(Ym.l[j]) for j in j0]+[float(rho.min())*(1-1e-12),0.]; Gp=[float(Gi.u)]+[float(G1.u[j]) for j in j0]+[float((rho.sq().sq()*rho*Gn).max()),0.]
        for rounds in range(4):
            o=np.argsort(Yp); Yp=[Yp[t] for t in o]; Gp=[Gp[t] for t in o]; m=len(Yp); new=[]
            top=[t for t in range(m) if Yp[t]>=float(Ym.l[0])-1e-15]                          # points between a_i and x_c
            for a,b in zip(top[1:],top[:-1]): new.append((a,b))
            if rounds==0: new+=[(m-1,t) for t in range(m-1) if Yp[t]>float(rho.max())]
            for a,b in new: y=yM(T,P_(Yp[a]),P_(Yp[b])); Yp.append(float(y.l[0])); Gp.append(float(up(.5*(Gp[a]+Gp[b])-psi(T,P_(Yp[a]),P_(Yp[b])).l[0])))
        o=np.argsort(Yp); Yp=np.array(Yp)[o]; Gp=np.array(Gp)[o]; keep=[0]                      # lower convex hull in the coordinate (nodes only; chords are taken in t^)
        tY=.5*(th(T,P_(Yp)).l+th(T,P_(Yp)).u)
        for j in range(1,len(Yp)):
            if Yp[j]-Yp[keep[-1]]<1e-6: continue
            while len(keep)>1 and (Gp[keep[-1]]-Gp[keep[-2]])*(tY[j]-tY[keep[-2]])>=(Gp[j]-Gp[keep[-2]])*(tY[keep[-1]]-tY[keep[-2]]): keep.pop()
            keep.append(j)
        s.Yp=Yp[keep]; s.Gp=Gp[keep]; s.tp=th(T,P_(s.Yp)); assert np.all(np.diff(s.Gp)>0) and s.Yp[-1]==1.
        s.lb=lb; s.rho=rho; s.ce=ce; s.zs,s.zc=zs,zc
    def graph(s,Z):
        T=s.T; Yb=1.-2.*Z; one=I(np.ones_like(Z.l))
        if s.c: Y=one; Gh=s.G; g=RG(T,one,Yb)[1]
        else:
            N=I(np.full_like(Z.l,s.N[0]),np.full_like(Z.l,s.N[1])); a0,_,_,p0,*_=der(T,N,Yb); D=s.K-(a0+p0).max(); assert D>0
            gN=RG(T,N,Yb)[1]; N4=N.sq().sq(); assert np.all(gN.l>.09*N4.u) and np.all(gN.u<.48*N4.l)
            g=RG(T,one,Yb)[1]; e=(g-s.Lam)/D; lo=np.minimum(e.l,0); hi=np.maximum(e.u,0); Y=I(np.maximum(1+lo,s.N[0]),np.minimum(1+hi,s.N[1]))
            gY=RG(T,Y,Yb)[1]; L=I(np.minimum(gY.l,s.Lam.l),np.maximum(gY.u,s.Lam.u)); w=I(1.,float(Exp((3.-(S3-T*1.001).sq())*.5).max())); Gh=s.G+I(lo,hi)*(Em(L,s.T4)*w)
        R=RG(T,Y,Yb)[0]; return Y,g,Yb,R,yM(T,Y,Yb),Gh*.5-psi(T,Y,Yb)
    def c3d(s,zE):
        """(C3), Proposition 4.4 (c),(d): R<0 and R_b<0 at zeta_E for all a in N_i; the coordinate of x_E lies between rho/2 and rho(1-0.0025)"""
        e=np.linspace(s.N[0],s.N[1],2 if s.c else 41); Y=I(e[:1],e[:1]) if s.c else I(e[:-1],e[1:]); Yb=I(np.full_like(Y.l,1-2*zE)); R=RG(s.T,Y,Yb)[0]; Rb=der(s.T,Y,Yb)[2]; x=s.graph(I(np.array([zE])))[4]
        assert np.all(R.u<0) and np.all(Rb.u<0) and x.l[0]>s.rho.max()/2 and x.u[0]<s.rho.min()*(1-(.0005 if s.c else .00242)); return float(np.max(R.u))
    def GU(s,Y):
        """upper bound of G on the interval Y (G is non-decreasing in the coordinate, convex in t^)"""
        y=np.maximum(Y.u,0.); j=np.clip(np.searchsorted(s.Yp,y,side='right')-1,0,len(s.Yp)-2); f1=(y-s.Yp[j])/(s.Yp[j+1]-s.Yp[j])*(1+1e-12)
        t=th(s.T,I(y)); num=t.u-s.tp.l[j]; den=s.tp.l[j+1]-s.tp.u[j]; f2=np.where(den>0,num/np.where(den>0,den,1)*(1+1e-12),2.) if s.T.l>1e-3 else f1
        return np.where(y>1.,np.inf,(s.Gp[j]+(s.Gp[j+1]-s.Gp[j])*np.clip(np.minimum(f1,f2),0,1))*(1+1e-14))
    def GL(s,Y):
        t=th(s.T,I(np.maximum(Y.l,0))); a=Em(P_(s.Lp),s.T4)*(t-s.t1)+s.G-s.cor; b=Em(P_(s.Lm),s.T4)*t-s.D1; return np.maximum(np.maximum(a.l,b.l),0.)
    def one(s):
        T=s.T
        ze=np.linspace(.5,s.zs,2001); Y,g,Yb,R,Ym,G1=s.graph(I(ze[:-1],ze[1:]))       # G_1 = G(a)/2-psi^, so E = 2 G_1 - 2 G(m)
        ma=float(np.min(2*G1.l-2*s.GU(Ym)))
        ze=np.linspace(s.zs,s.zc,2001); Y,g,Yb,R,Ym,G1=s.graph(I(ze[:-1],ze[1:])); gl=(Em(P_(s.Lm),s.T4)*th(T,Ym)-s.D1); best=np.full(len(ze)-1,np.inf)
        tm=th(T,Ym)
        for y0,g0,k in zip(s.Yp,s.Gp,range(99)):
            den=dn(s.tp.l[k]-tm.u); ok=den>.004; best=np.where(ok,np.minimum(best,up(up(g0-(Em(P_(s.Lm),s.T4)*I(tm.l)-s.D1).l)/np.where(ok,den,1))),best)
        mb=float(np.min(Em(I(np.maximum(R.l,0),np.maximum(R.u,0)),s.T4).l-best)); return ma,mb
    def ref(s,A,B,test,depth=9,n=48):
        a,b=box(A,B,n,n); cnt=0
        for lev in range(depth):
            ok=np.concatenate([test(I(a.l[p:p+60000],a.u[p:p+60000]),I(b.l[p:p+60000],b.u[p:p+60000])) for p in range(0,len(a.l),60000)]); cnt+=len(ok); a=I(a.l[~ok],a.u[~ok]); b=I(b.l[~ok],b.u[~ok])
            if len(a.l)==0: return cnt,lev
            am=(a.l+a.u)/2; bm=(b.l+b.u)/2; a,b=(I(np.concatenate([a.l,am,a.l,am]),np.concatenate([am,a.u,am,a.u])),I(np.concatenate([b.l,b.l,bm,bm]),np.concatenate([bm,bm,b.u,b.u])))
        print("   NOT proved: %d boxes left, e.g. Y1=%.5f Y2=%.5f"%(len(a.l),a.l[0],b.l[0])); return None
    def tc(s,Y1,Y2):
        R,g=RG(s.T,Y1,Y2); y=yM(s.T,Y1,Y2); r=(R.u<0)|(g.u<s.Lm)|(g.l>s.Lp)|(y.u<0); k=~r; r[k]=(s.GL(I(Y1.l[k],Y1.u[k]))-2*s.GU(I(y.l[k],y.u[k]))-2*psi(s.T,I(Y1.l[k],Y1.u[k]),I(Y2.l[k],Y2.u[k])).u)>0; return r
    def td(s,Y1,Y2):
        R,g=RG(s.T,Y1,Y2); y=yM(s.T,Y1,Y2); r=((g.u+s.lb*(1+1e-12)<s.Lm)&((Y1.u<1.) | (not s.c)))|((y.l>s.yr[1])&(R.u+s.lb*(1+1e-12)<s.Lm)); k=~r
        r[k]=(s.GL(I(Y1.l[k],Y1.u[k]))-2*s.GU(I(y.l[k],y.u[k]))-2*psi(s.T,I(Y1.l[k],Y1.u[k]),I(Y2.l[k],Y2.u[k])).u)>0; return r
    def two(s):
        zM=1.16 if s.c else 1.02; y=np.linspace(s.yr[0],1.,2001); Y=I(y[:-1],y[1:]); Y2=Y*(1.-2.*I(zM)); R,_=RG(s.T,Y,Y2); Rb=der(s.T,Y,Y2)[2]; assert np.all(R.u<0) and np.all(Rb.u<0)
        c=s.ref((s.yr[0],1.),(1.-2.*zM-1e-12,0.),s.tc); d=s.ref((s.yr[0],s.N[1]),(0.,float(s.rho.max())),s.td); return c,d
if __name__=="__main__":
    Tt=["0.7320508075","0.3245442906","0.0986614812","0.0225834520","0.0046693344","0.0009422554","0.0001891822"]; Rt=[.443335745726,.304000051919,.228898367724,.206759109807,.201796524073,.200776018945,.200570321228]
    zt=[1.1227705739,.9116810632,.8289530321,.8059081814,.8007952115,.7997458431,.7995344099]; Lt=[.399490,.420189,.412118,.410216,.409927,.409876,.409866,.409864]; Gt=[.190178,.128879,.094624,.084734,.082537,.082086,.081995,.081977]
    KK=[None,674.,137.,137.,148.,151.,149.]; LP=[.1686,.1468,.1341,.13,.13,.13,.13,.13]; LM=[.1525,.119,.0985,.0922,.0906,.0902,.0902,.0902]; ZS=[.93,.71,.635,.61,.605,.605,.605]; ZC=[1.037,.80,.706,.677,.671,.669,.669]
    ok=True; w=lambda v,e: I(v,v+e)
    for i in range(8):
        if i<7: a=(i,w(float(Tt[i]),1.1e-10),w(Rt[i]-1e-11,2e-11),w(Lt[i],1.1e-6),w(Lt[i+1],1.1e-6),w(Gt[i],1.1e-6),w(Gt[i+1],1.1e-6),KK[i],.0025,.0006,zt[i],ZC[i],ZS[i],LP[i],LM[i],LP[i+1])
        else: a=(10,I(0.,3.8e-5),I(.2005,.20053),w(.409863,2e-6),w(.409863,2e-6),I(.08197,.081978),I(.08197,.081978),149.,.0025,.0006,.79949,.669,.605,.13,.0902,.13)
        F=Far(*a); r=F.c3d(a[10]+[.005,.006,.004,.0025,.002,.002,.002,.002][i]); ma,mb=F.one(); c,d=F.two(); good=ma>0 and mb>0 and c is not None and d is not None; ok=ok and good
        print("zone %-3s: (a) E >= %.5f  (b) margin %.5f  (c) boxes, depth %s  (d) boxes, depth %s  (e) quotient >= %.4f  Y(rho) in [%.5f,%.5f]  R at zeta_E <= %.5f  %s"%(F.name,ma,mb,c,d,F.ce,*F.yr,r,"ok" if good else "FAILED"),flush=True)
    print("(C6a)-(C6e) "+("hold" if ok else "NOT proved"))
