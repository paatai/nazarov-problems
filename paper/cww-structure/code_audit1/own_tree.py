# Curated by Paata Ivanisvili
"""N034 paper audit 1: own rigorous check of the conditions behind Theorem 5.4 (statement (C4)), with an own interval arithmetic
(IEEE doubles, every operation rounded outward by one unit in the last place, numpy) and with the second form (2.7) of R_b, P_a.
Input from (C2): enclosures of T_i, z_i, Lambda_i.  Everything else (window N_i, slopes of X_0, X_1, domains, tree) is computed here."""
import numpy as np, sys
dn=lambda x: np.nextafter(x,-np.inf); up=lambda x: np.nextafter(x,np.inf)
class I:
    __slots__=("l","u")
    def __init__(s,l,u=None): s.l=np.asarray(l,float); s.u=np.asarray(l if u is None else u,float)
    def __add__(a,b): b=J_(b); return I(dn(a.l+b.l),up(a.u+b.u))
    __radd__=__add__
    def __neg__(a): return I(-a.u,-a.l)
    def __sub__(a,b): return a+(-J_(b))
    def __rsub__(a,b): return J_(b)+(-a)
    def __mul__(a,b):
        b=J_(b); p=[a.l*b.l,a.l*b.u,a.u*b.l,a.u*b.u]; return I(dn(np.minimum.reduce(p)),up(np.maximum.reduce(p)))
    __rmul__=__mul__
    def inv(a): assert np.all(a.l>0) or np.all(a.u<0); return I(dn(1/a.u),up(1/a.l))
    def __truediv__(a,b): return a*J_(b).inv()
    def __rtruediv__(a,b): return J_(b)*a.inv()
    def sq(a): m=np.maximum(abs(a.l),abs(a.u)); z=(a.l<=0)&(a.u>=0); n=np.where(z,0.,np.minimum(abs(a.l),abs(a.u))); return I(np.maximum(dn(n*n),0.),up(m*m))
    def sqrt(a): return I(dn(np.sqrt(a.l)),up(np.sqrt(a.u)))
    def mag(a): return float(np.max(np.maximum(abs(a.l),abs(a.u))))
    def max(a): return float(np.max(a.u))
    def min(a): return float(np.min(a.l))
def J_(x): return x if isinstance(x,I) else I(x)
S3=I(3.).sqrt()
def grid(a,b,n): e=np.linspace(a,b,n+1); e[0]=a; e[-1]=b; return e[:-1],e[1:]
def box(A,B,n,m):
    a0,a1=grid(*A,n); b0,b1=grid(*B,m); x=np.repeat(np.arange(n),m); y=np.tile(np.arange(m),n); return I(a0[x],a1[x]),I(b0[y],b1[y])
def der(T,Y1,Y2):
    """-R_a, -P_b, R_b, P_a (unit T^3), |J| (unit T^6), M_a, M_b, d for coordinates Y1>=Y2"""
    k=(Y1-Y2)*.5; C=(Y1+Y2)*.5; h=T*k; mu=S3-T*C; k2=k.sq(); d=1.+h.sq(); V=d-mu*h; U=d+mu*h; q=mu.sq()-d; A=C*(S3+mu); n=mu*(A+3.*T*k2)*k2/(2.*d.sq())
    B=mu*(A+T*k2)/d; e=k*q/d; Rb=k2*.5*(B/V-e*(1./V+1./d)); Pa=k2*.5*(B/U+e*(1./U+1./d)); sd=d.sqrt()
    return n/V,n/U,Rb,Pa,k2*k2.sq()*((q/d).sq())/(U*V),U/(2.*d*sd),V/(2.*d*sd),d
def yM(T,Y1,Y2):
    k=(Y1-Y2)*.5; C=(Y1+Y2)*.5; r=(1.+(T*k).sq()).sqrt(); return C+T*(S3-T*C)*k.sq()/(r*(1.+r))
def gr(T,Y1,Y2,n=24):
    """enclosures of Rh, |Ph| as integrals over k (Riemann sums of interval bounds): Rh = 2 int_0^H (-R_a)(Y2+2k,Y2) dk, |Ph| = 2 int_0^H (-P_b)(Y1,Y1-2k) dk"""
    H=(Y1-Y2)*.5; R=I(0.); P=I(0.)
    for j in range(n): kk=H*I(j/n,(j+1)/n); R=R+der(T,Y2+2.*kk,Y2)[0]; P=P+der(T,Y1,Y1-2.*kk)[1]
    f=H*2./float(n); return R*f,P*f
def Rpoint(T,Y1,Y2,n=600000):
    """enclosure of Rh for small boxes Y1,Y2: midpoint rule for the integral of -R_a over k with the mean value form of the integrand in k (own derivative by
    interval evaluation on both sides is avoided: plain interval Riemann sum on a fine grid, evaluated at once)"""
    H=(Y1-Y2)*.5; e=np.linspace(0,1,n+1); kk=H*I(e[:-1],e[1:]); v=der(T,Y2+2.*kk,Y2)[0]; f=H*2./float(n); return I(dn(np.sum(v.l)*(1-1e-11)),up(np.sum(v.u)*(1+1e-11)))*f
def cub(T,Hm,CR,CP):
    r=[]
    for sg,Cm in ((-1,CR),(1,CP)):
        C,k=box((.19,Cm),(0.,Hm),80,40); h=T*k; mu=S3-T*C; d=1.+h.sq(); r.append(float(up((mu*(C*(S3+mu)+3.*T*k.sq())/(2.*d.sq()*(d+float(sg)*mu*h))).max()*(2/3*(1+1e-15)))))
    return r
def zone(i,T,rho,Lam,dnx,z,K,dm,dp,zc,zE):
    c=(i==0); N=(1.,1.) if c else (1-dm,1+dp); r0=0. if c else up(1/K); e32=float((S3*.5*T).max())
    # graph of H_{i+1}: cells in zeta; a(b) from |g(1,b)-Lambda|/D, D=K-sup|dg/dY1|
    ze=np.linspace(zc,zE,3001); Zt=I(ze[:-1],ze[1:]); Yb=1.-2.*Zt
    if c: Y1=I(1.)
    else:
        a0,_,_,p0,*_=der(T,I(*N),Yb); D=K-(a0+p0).max(); R1,P1=gr(T,I(1.),Yb); g1=R1+P1; e=(g1-Lam)/D; Y1=I(np.maximum(1+np.minimum(e.l,0),N[0]),np.minimum(1+np.maximum(e.u,0),N[1])); assert D>0
    mRa,mPb,Rb,Pa,J,Ma,Mb,d=der(T,Y1,Yb); vr=I(0.,r0); W=Pa+Rb; den=Mb-vr*(W/d.sqrt()); assert den.min()>0; sl=(-Rb-vr*J)/den; x=yM(T,Y1,Yb)          # (4.7), J<0
    ye=float(rho.min())*(1-dnx); inn=x.u>=ye; yc=float(x.u[0]); k=float(np.min(sl.l[inn])); assert k>0; r1=float(up(1/k))
    assert x.u[-1]<ye                                           # the graph reaches beyond e_{i+1}
    # window N_{i+1} (part of (C3)): slope K_{i+1} in the unit T_{i+1}, quotient lambda/(sqrt3-x)^4 above 0.48 and below 0.09 at the ends of [z-w1,z+w2]
    w1,w2=(.0007,.0029) if c else (.003,.003); e=np.linspace(z-w1,z+w2,601); Zw=I(e[:-1],e[1:]); Yw=1.-2.*Zw
    def ab(Yb):
        if c: return I(1.)
        a0,_,_,p0,*_=der(T,I(*N),Yb); D=K-(a0+p0).max(); R1,P1=gr(T,I(1.),Yb,200); q=((R1+P1)-Lam)/D; return I(np.maximum(1+np.minimum(q.l,0),N[0]),np.minimum(1+np.maximum(q.u,0),N[1]))
    Yq=ab(Yw); _,_,Rq,Pq,Jq,Maq,Mbq,dq=der(T,Yq,Yw); sq_=(-Rq-vr*Jq)/(Mbq-vr*((Pq+Rq)/dq.sqrt())); Kn=float(dn(np.min(sq_.l)/float((rho*rho*rho).max())))
    f=[]
    for zz in (z-w1,z+w2): Yb1=1.-2.*I(zz); Y11=ab(Yb1); f.append(Rpoint(T,Y11,Yb1)/yM(T,Y11,Yb1).sq().sq())
    assert f[0].min()>.48 and f[1].max()<.09, (f[0].min(),f[1].max())
    dom={0:N,16:(ye,yc)}; Rr={0:r0,16:r1}; Q=box(N,dom[16],1 if c else 6,400); mRa,mPb,Rb,Pa,J,Ma,Mb,d=der(T,*Q)
    uniq=lambda q,a,b: 1-a*q[3].max()-b*q[2].max()-a*b*q[1].max()*q[0].max()
    m=[uniq((mRa,mPb,Rb,Pa),r0,r1)]; Dl=1.-Pa*r0-Rb*r1-J*(r0*r1); assert Dl.min()>0
    rh=((Ma*r0*(1.-(Rb+mPb)*r1)+Mb*r1*(1.-(mRa+Pa)*r0))/Dl).max(); Rr[8]=rh; r=max(r0,r1,rh); eta=[]
    for lev in range(1,5):
        st=16>>lev; rn=r; et=1.
        for q in range(st,16,2*st):
            A,B=dom[q-st],dom[q+st]; dom[q]=(yM(T,I(A[0]),I(B[0])).min(),yM(T,I(A[1]),I(B[1])).max()); H=(A[1]-B[0])/2*(1+1e-15); cR,cP=cub(T,H,(A[1]+B[1])/2,A[1])
            et=min(et,1-e32*H-Rr[q-st]*cP*H*H,1-Rr[q+st]*cR*H*H)
            if lev==1: continue
            Ya,Yb=box(A,B,40,40); s=Yb.l<=Ya.u; Ya=I(Ya.l[s],Ya.u[s]); Yb=I(Yb.l[s],np.minimum(Yb.u[s],Ya.u)); w=der(T,Ya,Yb); m.append(uniq(w,Rr[q-st],Rr[q+st])); WW=(w[3]+w[2]).max(); JJ=w[4].max()
            assert 1-r*WW-r*r*JJ>0; Rr[q]=r/(1-r*r*JJ/(1-r*WW))*(1+1e-14); rn=max(rn,Rr[q])
        r=rn; eta.append(et)
    wd=max(v[1]-v[0] for v in dom.values()); D0=max(dom[q][1]-dom[q+1][0] for q in range(16)); assert wd+e32/2*D0*D0<D0; cR,cP=cub(T,D0/2,N[1],N[1]); D=D0
    for n in range(5,61):
        H=D/2; a0,a1=grid(ye,N[1],300); w=der(T,I(a0,a1),I(a0-D,a1)); m.append(uniq(w,r,r)); WW=(w[3]+w[2]).max(); JJ=w[4].max(); assert 1-r*WW-r*r*JJ>0; eta.append(min(1-e32*H-r*cP*H*H,1-r*cR*H*H)); r=r/(1-r*r*JJ/(1-r*WW))*(1+1e-14)
        x=D0
        for _ in range(100): x=(D*(1+e32*D/2)/2+r*(cR+cP)*x**3/8)*(1+1e-14)
        assert x<.6*D; D=x
    q=r*sum(cub(T,wd/2,N[1],N[1]))*wd*wd/8
    print("zone %-4s K=%s K_next>=%.2f slope>=%.4f  r_1=%.4f r_1/2=%.4f r^=%.4f  min of (5.3)=%.3f  min eta=%.3f  D_5=%.4f D_61=%.1e  |dom|<=%.4f  (d): %.4f<1"%(i if i<10 else ">=5",K,Kn,k,r1,rh,r,min(m),min(eta),D0,D,wd,q))
    assert min(m)>0 and min(eta)>0 and q<1 and r<4; return r
if __name__=="__main__":
    Tt=["0.7320508075","0.3245442906","0.0986614812","0.0225834520","0.0046693344","0.0009422554"]; zt=[1.1227705739,0.9116810632,0.8289530321,0.8059081814,0.8007952115,0.7997458431]; Lt=[.399490,.420189,.412118,.410216,.409927,.409876]
    TT=[I(dn(float(t)),up(float(t)+1.1e-10)) for t in Tt]; LL=[I(a,a+1.1e-6) for a in Lt]; K=None; ZC=[1.037,.80,.706,.677,.671]
    KK=[None,674.,137.,137.,148.,151.]
    for i in range(5): zone(i,TT[i],TT[i+1]/TT[i],LL[i],[.0005,.00242,.00241,.00223,.00217][i],zt[i],KK[i],.0025,.0006,ZC[i],zt[i]+[.005,.006,.004,.0025,.002][i])
    # all zones i>=5 at once: T in [0,0.00095], only Lambda_i in [0.409865,0.409877], z_i in [0.79948,0.79975], ratio in [0.2005,0.2019], K_i>=137
    zone(10,I(0.,.00095),I(.2005,.2019),I(.409865,.409878),.0025,.7995,137.,.0025,.0006,.669,.7995+.0022)
