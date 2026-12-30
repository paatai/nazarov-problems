# Curated by Paata Ivanisvili
"""Program F.  Unknowns k and t=phi_U.  W=((sin t-k)^2-k^2/4)/2, mu=(W+cos t-3k^2/8-k(pi/2-t))/(1+sin t+pi/2-t), sin(phi)=sin t-W/mu,
Y=sqrt(k^2/4+2mu(sin psi-sin phi)), I0=int_phi^t mu dpsi/Y, I1=int_phi^t mu sin(psi) dpsi/Y,
G1=1-(3k/2)tan(phi)-cos t-I1,  G2=mu*L-k*A,  L=2+3k/cos(phi)+2 I0+2(pi/2-t),
A=(pi/2-t)+sin t cos t-2(k+mu)cos t+2k-(3/4)k^2 tan(phi)+2mu cos(phi).
Shows: in Q=[k1,k2]x[mu1,mu2] there is exactly one solution of G1=G2=0; encloses it and C=pi*k/L.
Dual numbers (value, d/dk, d/dt) over arb balls; integrals over boxes by ranges on N pieces, point values by acb.integral (ball arithmetic)."""
import sys,time,math
from flint import arb,acb,ctx,arb_mat
ctx.prec=200
PI2=arb.pi()/2
class Du:
    __slots__=("v","a","b")
    def __init__(s,v,a=0,b=0): s.v=arb(v); s.a=arb(a); s.b=arb(b)
    def __add__(s,o): o=du(o); return Du(s.v+o.v,s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return Du(-s.v,-s.a,-s.b)
    def __sub__(s,o): o=du(o); return Du(s.v-o.v,s.a-o.a,s.b-o.b)
    def __rsub__(s,o): return du(o)-s
    def __mul__(s,o): o=du(o); return Du(s.v*o.v,s.a*o.v+s.v*o.a,s.b*o.v+s.v*o.b)
    __rmul__=__mul__
    def __truediv__(s,o): o=du(o); q=s.v/o.v; return Du(q,(s.a-q*o.a)/o.v,(s.b-q*o.b)/o.v)
    def __rtruediv__(s,o): return du(o)/s
    def f(s,v,d): return Du(v,s.a*d,s.b*d)
def du(x): return x if isinstance(x,Du) else Du(x)
def dsin(x): return x.f(x.v.sin(),x.v.cos())
def dcos(x): return x.f(x.v.cos(),-x.v.sin())
def dsqrt(x): r=x.v.sqrt(); return x.f(r,1/(2*r))
def dasin(x): return x.f(x.v.asin(),1/(1-x.v*x.v).sqrt())
def pre(k,t):
    e=dsin(t); ct=dcos(t); W=((e-k)*(e-k)-k*k/4)/2; mu=(W+ct-3*k*k/8-k*(PI2-t))/(1+e+(PI2-t)); sp=e-W/mu; cp=dsqrt(1-sp*sp)
    return e,ct,mu,sp,cp,dasin(sp)
def finish(k,t,e,ct,mu,sp,cp,I0,I1):
    L=2+3*k/cp+2*I0+2*(PI2-t); A=(PI2-t)+e*ct-2*(k+mu)*ct+2*k-3*k*k*sp/(4*cp)+2*mu*cp
    return 1-3*k*sp/(2*cp)-ct-I1, mu*L-k*A, L, A
def G_box(k,t,N):
    """k,t arb balls -> duals G1,G2,L,A enclosing values and derivatives on the box"""
    k=Du(k,1,0); t=Du(t,0,1); e,ct,mu,sp,cp,ph=pre(k,t); h=(t-ph)/N; I0=Du(0); I1=Du(0)
    for i in range(N):
        u=arb(arb(2*i+1)/(2*N),arb(1)/(2*N)); psi=ph+(t-ph)*u; s=dsin(psi); Y=dsqrt(k*k/4+2*mu*(s-sp)); r=mu/Y
        I0=I0+r; I1=I1+r*s
    return finish(k,t,e,ct,mu,sp,cp,I0*h,I1*h)+(mu,)
def G_point(k,t):
    k,t=Du(k),Du(t); e,ct,mu,sp,cp,ph=pre(k,t); m,s0,k0=acb(mu.v),acb(sp.v),acb(k.v)
    def rt(z,an): return z.sqrt(analytic=an)
    f0=lambda x,an: m/rt(k0*k0/4+2*m*(x.sin()-s0),an); f1=lambda x,an: m*x.sin()/rt(k0*k0/4+2*m*(x.sin()-s0),an)
    I0=acb.integral(f0,acb(ph.v),acb(t.v)).real; I1=acb.integral(f1,acb(ph.v),acb(t.v)).real
    return finish(k,t,e,ct,mu,sp,cp,Du(I0),Du(I1))+(mu,)
def ball(a,b): a,b=arb(a),arb(b); return arb((a+b)/2,(b-a)/2)
def main():
    t0=time.time(); k1,k2,m1,m2=map(float,sys.argv[1:5]); boxes=0
    # (1) range of t: sin t >= k+mu (transition level); subboxes are discarded if mu is outside [m1,m2] or G1!=0
    tlo=dnf((arb(k1)+arb(m1)).asin()); thi=1.5707963267949; X=(0.92,0.96); left=[]
    st=[(k1,k2,tlo,X[0]),(k1,k2,X[1],thi)]
    while st:
        a,b,c,d=st.pop(); boxes+=1; kk,tt=ball(a,b),ball(c,d)
        e,ct,mu,sp,cp,ph=pre(Du(kk),Du(tt))
        if bool(mu.v<m1) or bool(mu.v>m2): continue
        g=G_box(kk,tt,40)[0].v
        if bool(g>0) or bool(g<0): continue
        if d-c<1e-4: left.append((a,b,c,d)); continue
        q=(c+d)/2; st+= [(a,b,c,q),(a,b,q,d)]
    print("outside t in [%g,%g]: undecided boxes %d of %d"%(X[0],X[1],len(left),boxes))
    # (2) Jacobian on convex box Q0=[k1,k2]x[0.92,0.96]: preconditioned matrix diagonally dominant => G injective
    kt=(0.42665687144033904,0.9415750364622424); g=G_box(arb(kt[0]),arb(kt[1]),400); J=[[float(g[i].a),float(g[i].b)] for i in (0,1)]
    det=J[0][0]*J[1][1]-J[0][1]*J[1][0]; Y=[[J[1][1]/det,-J[0][1]/det],[-J[1][0]/det,J[0][0]/det]]
    nk,nt=4,16; R=[[None]*2 for _ in range(2)]
    for i in range(nk):
        for j in range(nt):
            g=G_box(ball(k1+(k2-k1)*i/nk-1e-12,k1+(k2-k1)*(i+1)/nk+1e-12),ball(X[0]+(X[1]-X[0])*j/nt-1e-12,X[0]+(X[1]-X[0])*(j+1)/nt+1e-12),100); boxes+=1
            JJ=[[g[r].a,g[r].b] for r in (0,1)]
            for r in (0,1):
                for c in (0,1): R[r][c]=JJ[r][c] if R[r][c] is None else R[r][c].union(JJ[r][c])
    P=[[sum((arb(Y[r][m])*R[m][c] for m in (0,1)),arb(0))-(1 if r==c else 0) for c in (0,1)] for r in (0,1)]
    nm=[float((abs(P[r][0])+abs(P[r][1])).upper()) for r in (0,1)]
    print("norm of Y*DG-I on Q0: rows %.4f, %.4f  injective: %s"%(nm[0],nm[1],max(nm)<1))
    # (3) Newton, then Krawczyk on a tiny box
    k,t=arb(kt[0]),arb(kt[1])
    for it in range(40):
        g=G_point(k,t); k=(k-(arb(Y[0][0])*g[0].v+arb(Y[0][1])*g[1].v)).mid(); t=(t-(arb(Y[1][0])*g[0].v+arb(Y[1][1])*g[1].v)).mid()
    r=arb(2)**-120; g=G_point(k,t); bx=G_box(arb(k,r),arb(t,r),400); boxes+=1
    P=[[sum((arb(Y[a][m])*[bx[m].a,bx[m].b][c] for m in (0,1)),arb(0))-(1 if a==c else 0) for c in (0,1)] for a in (0,1)]
    dk=-(arb(Y[0][0])*g[0].v+arb(Y[0][1])*g[1].v)-P[0][0]*arb(0,r)-P[0][1]*arb(0,r)
    dt=-(arb(Y[1][0])*g[0].v+arb(Y[1][1])*g[1].v)-P[1][0]*arb(0,r)-P[1][1]*arb(0,r)
    print("Krawczyk image in the interior of the box:",bool(abs(dk)<r) and bool(abs(dt)<r))
    kk,tt=k+dk,t+dt; g=G_point(kk,tt); L,A,mu=g[2].v,g[3].v,g[4].v
    e,ct,m_,sp,cp,ph=pre(Du(kk),Du(tt))
    for nme,v in (("k0",kk),("mu0",mu),("phi_U",tt),("phi_T",ph.v),("L0",L),("A0",A),("|g|/L",kk/L),("C=pi k0/L0",arb.pi()*kk/L),("pi mu0/A0",arb.pi()*mu/A)): print("%-11s"%nme,v.str(30))
    print("k0,mu0 in Q:",bool(kk>k1) and bool(kk<k2) and bool(mu>m1) and bool(mu<m2),"  |g|/L > 0.0838715:",bool(kk/L>arb("0.0838715")))
    print("boxes",boxes,"time %.1f s"%(time.time()-t0))
def dnf(x): return math.nextafter(float(x.lower()),-1)
if __name__=="__main__": main()
