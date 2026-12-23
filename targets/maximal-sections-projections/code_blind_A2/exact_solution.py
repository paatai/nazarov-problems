# Curated by Paata Ivanisvili
# End-to-end test (evidence only), d = 4: Newton's method for N_eps(g) = 1 on [0.4,0.6] with the RIGHT INVERSE OF SECTION 3: equation (3.4), solved forward (for alpha = 1 the kernel is 1), then f from beta.
import numpy as np, sys, time
from scipy.interpolate import CubicSpline, BSpline, make_lsq_spline
from scipy.special import gamma, roots_jacobi
from scipy.optimize import brentq
bump=lambda t: np.where(t>0,np.exp(-1/np.maximum(t,1e-12)),0.); step=lambda t: bump(t)/(bump(t)+bump(1-t))
x=np.linspace(0,1,2401); S0,S1=.4,.6
class Body:                                                          # everything by cubic splines on [0,1]; upper half (+) and lower half (-)
    def __init__(s,d,eps,g):
        s.d,s.eps=d,eps; dg=CubicSpline(x,g).derivative(); I=CubicSpline(x,x*dg(x)).antiderivative()(x); b=-(d-1)*eps*I; s.half=[]
        for sg in (1,-1):
            p=(1+sg*b)**(1/(d-1)); q=np.zeros_like(x); k=x>.02; q[k]=(p[k]-1)/x[k]**2; J=CubicSpline(x,q).antiderivative()(x); h=1+sg*eps*g[0]*x-x*J; dh=eps*g[0]*sg-J; dh[k]-=(p[k]-1)/x[k]      # derivative with respect to |xi|
            X=x*h+(1-x*x)*dh; r2=(1-x*x)*p*p; XS=CubicSpline(x,X); s.half.append((XS,CubicSpline(x,p),XS.derivative()))    # X(+-x) = +- XS
    def A(s,S,tau):
        d=s.d; C=np.sqrt(1-S*S); al=(d-2)/2; tot=0; t,W=roots(al)
        for (XS,PS,R),sg in zip(s.half,(1,-1)):
            E=lambda y: C*XS(y)-S*np.sqrt(1-y*y)*PS(y)-sg*tau; z=S
            for _ in range(6): z-=E(z)/((E(z+1e-5)-E(z-1e-5))/2e-5)
            y=z*(1+t)/2; N=S*S*(1-y*y)*PS(y)**2-(sg*tau-C*XS(y))**2; tot+=(W*(z/2)*(N/(1-t))**al*R(y)).sum()
        return np.pi**al/gamma(al+1)*S**(1-d)*tot
    def M(s,S,T=1.3):
        for hh in (.3,.1,.03):
            a,b,c=(s.A(S,s.eps*(T+q)) for q in (-hh,0,hh)); T,v=T+hh*(a-c)/(2*(a-2*b+c)),b-(a-c)**2/(8*(a-2*b+c))
        return v
_c={}
def roots(al):
    if al not in _c: _c[al]=roots_jacobi(400,al,0)
    return _c[al]
def start():                                                         # Var g(St) = 1/(1-S^2) on [S0,S1] for d=4 (explicit), used as a rough start for d=3
    s=np.linspace(1e-4,.985,20001); W=(1+s**2)/(1-s**2)**2; cut=step((s-.02)/.36); bp=step((s-.02)/.18)*(1-step((s-.2)/.18)); idx=np.searchsorted(s,S0); f=lambda c: W*(cut+c*bp)**2
    c=brentq(lambda c: np.trapezoid(f(c)[:idx+1],s[:idx+1])-s[idx]/(1-s[idx]**2),0,9); ph=np.sqrt(f(c)); m=np.concatenate([[0],np.cumsum((ph[1:]/s[1:]+ph[:-1]/s[:-1])/2*np.diff(s))]); g=m+ph
    dg=np.gradient(g,s)*(1-step((s-.64)/.34)); g=np.concatenate([[0],np.cumsum((dg[1:]+dg[:-1])/2*np.diff(s))]); return CubicSpline(np.append(s,[.99,.995,1.]),np.append(g,[g[-1]]*3))(x)

def cubic(F,h,y):                                                    # 4-point Lagrange weights: rows of an interpolation matrix from the grid i*h to the points y
    n=len(F) if hasattr(F,'__len__') else F; M=np.zeros((len(y),n)); k=np.clip(np.floor(y/h).astype(int)-1,0,n-4); u=y/h-k
    for a in range(4):
        w=np.ones(len(y))
        for b in range(4):
            if b!=a: w*=(u-b)/(a-b)
        M[np.arange(len(y)),k+a]=w
    return M
def ends(K,S,T):
    C=np.sqrt(1-S*S); out=[]
    for (XS,PS,R),sg in zip(K.half,(1,-1)):
        E=lambda y: C*XS(y)-S*np.sqrt(1-y*y)*PS(y)-sg*K.eps*T; z=S
        for _ in range(7): z-=E(z)/((E(z+1e-5)-E(z-1e-5))/2e-5)
        out.append(z)
    return out
def Mt(K,S,T=-1.3):
    for hh in (.3,.1,.03):
        a,b,c=(K.A(S,K.eps*(T+q)) for q in (-hh,0,hh)); T,v=T+hh*(a-c)/(2*(a-2*b+c)),b-(a-c)**2/(8*(a-2*b+c))
    return v,T
d=4; Sa,Sb,Sc,Sd=.27,.40,.60,.88; ng=1601; h=1/(ng-1); y=np.arange(ng)*h; Cum=np.tril(np.ones((ng,ng)))*h; Cum-=np.diag(np.full(ng,h/2)); Cum[:,0]-=h/2; Cum[0]=0
Sg=np.linspace(Sa,Sd,260); inn=(Sg>=Sb)&(Sg<=Sc); St=np.linspace(Sb,Sc,83)
for eps in (.005,.01,.02):
    g=-start(); hist=[]      # the sign of Section 3.3: E g(St) > g(S), so that xi_- < xi_+ and (3.4) can be solved forward
    kap=4*np.pi/3; g00=g.copy()
    for it in range(3):
        K=Body(d,eps,g); MT=[Mt(K,S) for S in Sg]; res=np.array([2*(kap-v)/(4*np.pi*eps**2)-1 for v,_ in MT]); hist.append(np.abs(res[inn]).max())
        if hist[-1]<2e-9 or it==2: break
        if '-v' in sys.argv: print('   it',it,'res',hist[-1],'T',min(t for _,t in MT),max(t for _,t in MT),flush=True)
        E=np.array([ends(K,S,T) for S,(_,T) in zip(Sg,MT)]); zi=np.where((y>=E[0,0]+h)&(y<=E[-1,0]-h))[0]; Sz=CubicSpline(E[:,0],Sg)(y[zi]); sig=CubicSpline(Sg,E[:,1])(Sz)
        (X1,P1,R1),(X2,P2,R2)=K.half; w=(P1(y)/P2(y))**(d-2); dw=CubicSpline(y,w).derivative()(y); yy=np.maximum(y,h); q1=P1(y)*R1(y); q2=P2(y)*R2(y)
        # unknown Phi = int_0^z q_+ beta: a second kind equation like (3.6); beta = Phi'/q_+
        der=lambda u: CubicSpline(y,u).derivative()(y); k=q2*w/q1; m1=dw/(yy*q1); I_=np.eye(ng); JM=y[:,None]*(np.diag(m1)-Cum*der(m1))
        A=I_[zi]-cubic(ng,h,sig)@(np.diag(k)-Cum*der(k)-Cum@(q2[:,None]*JM))
        cut=step((Sz-Sa)/(Sb-Sa)*1.0)*(1-step((Sz-Sc)/.13)); ch=np.polynomial.chebyshev.Chebyshev.fit(Sg[inn],res[inn],14)                                          # smoothing of the residual on [S0,S1], as in the Nash-Moser scheme
        ext=lambda S: np.where(S<Sb,3*ch(np.clip(2*Sb-S,Sb,Sc))-3*ch(np.clip(3*Sb-2*S,Sb,Sc))+ch(np.clip(4*Sb-3*S,Sb,Sc)),np.where(S>Sc,3*ch(np.clip(2*Sc-S,Sb,Sc))-3*ch(np.clip(3*Sc-2*S,Sb,Sc))+ch(np.clip(4*Sc-3*S,Sb,Sc)),ch(np.clip(S,Sb,Sc))))
        rhs=eps*Sz*ext(Sz)*cut; Phi=np.zeros(ng); Phi[zi]=np.linalg.solve(A[:,zi],rhs)
        co=1-step((y-.65)/.2); yk=y[zi[0]-40:zi[-1]+1]; Ps0=make_lsq_spline(yk,Phi[zi[0]-40:zi[-1]+1],np.r_[[yk[0]]*6,np.linspace(yk[0],yk[-1],22)[1:-1],[yk[-1]]*6],k=5); Ps=lambda t: Ps0(np.clip(t,yk[0],yk[-1]))*step((t-yk[0])/.08)      # smoothing of the correction, as in the Nash-Moser scheme
        beta=np.where(y<=y[zi[-1]],CubicSpline(y,Ps(y)).derivative()(y),0)/q1; bs=CubicSpline(y,beta*co); L=P1(x)**(d-2)*(bs(x)-x*bs.derivative()(x)); xx=np.maximum(x,.05); f=-L/xx-CubicSpline(x,L/xx**2).antiderivative()(x); g=g+f
        shift=(E[:,0]-E[:,1])/eps
        if '-w' in sys.argv: np.savez('/tmp/bl110/d.npz',y=y,Phi=Phi,beta=beta,f=f,x=x,g=g-f,rhs=rhs,z=y[zi],S=Sz,sig=sig,res=res,Sg=Sg); sys.exit()
        if '-v' in sys.argv: print('   shift',shift.min(),shift.max(),'beta',np.abs(beta).max(),'f',np.abs(f).max(),'at',x[np.abs(f).argmax()],'cond-check',np.abs(A[:,zi]@Phi[zi]-rhs).max(),flush=True)
    rt=np.array([2*(kap-Mt(K,S)[0])/(4*np.pi*eps**2)-1 for S in St]); print("d=4 eps=%.3f: max |N_eps(g)-1| on [0.4,0.6] in Newton's iteration: %s; at 83 other points %.1e; max|g-g0| = %.4f; (xi_+-xi_-)/eps in [%.2f,%.2f]; kappa-M = %.3e, spread of M there %.1e"%(eps," ".join("%.1e"%q for q in hist),np.abs(rt).max(),np.abs(g-g00).max(),shift.min(),shift.max(),2*np.pi*eps**2,np.ptp(rt)*2*np.pi*eps**2),flush=True)
