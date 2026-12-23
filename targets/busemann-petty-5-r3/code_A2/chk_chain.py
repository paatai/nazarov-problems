# Curated by Paata Ivanisvili
# numerical test of the chain in Sections 2-4 of constructor_A2.md:
# (A) for zonal X (no degree 2) and G=cRX:  LHS-RHS of Lemma 3+4 combination >= sum F_k y_k ;  (B) Lemmas 3 and 4 for polytopes
import numpy as np
from numpy.polynomial.legendre import legval,legder,leggauss
from scipy.spatial import ConvexHull
be,fp,tau=2,2.6,.65
P0=lambda k: legval(0.,np.eye(k+1)[k])
x,w=leggauss(400);w=w/2;s2=1-x*x                          # mean over S^2 of zonal functions
def Fk(k,om,s):
    m=2*P0(k);v=((1+be*(1-om))*np.exp(-4*om)-be*tau/2*(np.exp(3*om)-1))/m**2+be/m-be/(2*tau)*(np.exp(3*om)-1)-(1+2*np.exp(om)+2*be)*np.exp(2*om)
    v-=42*fp*s*(.15*np.exp(2*om)+np.exp(4*om))+78*s*fp**2*np.exp(5*om)/(2+be)
    return v+(2*fp-fp**2*np.exp(4*om)/(2+be) if k==6 else 0)
rng=np.random.default_rng(0);worst=1e9
for trial in range(300):
    ks=np.array([4,6,8,10,12,14,16]);amp=10**rng.uniform(-3.5,-1.5);a=rng.normal(size=7)*amp/ks**rng.uniform(0,2)
    if trial%3==0: a=np.zeros(7);a[rng.integers(0,7)]=amp*rng.choice([-1,1])
    cx=np.zeros(17);cx[0]=1;cx[ks]=a;cg=np.array([cx[k]*P0(k) if k%2==0 else 0 for k in range(17)])
    X=legval(x,cx);G=legval(x,cg);X1=legval(x,legder(cx));G1=legval(x,legder(cg));G2=legval(x,legder(cg,2))
    t=np.linspace(-1,1,4001);Xt=legval(t,cx);Gt=legval(t,cg)
    r=min(np.sqrt(Xt).min(),(1/Gt).min());R0=max(np.sqrt(Xt).max(),(1/Gt).max());om=np.log(R0/r)
    M=lambda f:(w*f).sum()
    Dph=M(s2*X1**2/(4*X**2));Dps=M(s2*G1**2/G**2);cr=M(-s2*G1*X1/(2*G*X))
    h=1/G;h1=-G1/G**2;R2=h*h+s2*h1**2
    c6=np.zeros(7);c6[6]=cg[6];V=legval(x,c6);V1=legval(x,legder(c6));V2=legval(x,legder(c6,2))
    ts=np.abs(legval(t,c6)).max()
    # Q_V: grad V=V1*grad x ; div(grad V x grad V)=[LapV + Hess V(e,e)] grad V along the meridian; Hess(e,e)=s2*V2-x*V1
    LapV=-42*V;He=s2*V2-x*V1
    hQ=M(h*s2*V1**2)-M(s2*h1*V1*(LapV+He))
    kap=np.exp(3*om)/(2+be)
    val=(1+be*(1-om))*Dph-be*cr-(1+2*np.exp(om)+2*be)*Dps-(42*fp*M(R2*V)+kap*fp**2*hQ)
    y=np.array([k*(k+1)*cg[k]**2/(2*k+1) for k in ks]);low=sum(Fk(k,om,ts)*yy for k,yy in zip(ks,y))
    worst=min(worst,(val-low)/y.sum())
print('(A) min over 300 trials of (LHS-RHS-sum F_k y_k)/Y = %.4f (must be >= 0)'%worst)
M_=100000;i=np.arange(M_)+.5;z=1-2*i/M_;ph=np.pi*(1+5**.5)*i;U=np.c_[np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph),z]
def poly(name,P):
    P=np.vstack([P,-P]);H=ConvexHull(P);A=H.equations[:,:3]/(-H.equations[:,3:]);A=np.unique(np.round(A,10),axis=0)
    ih=np.concatenate([(U[s:s+10000]@P.T).argmax(1) for s in range(0,M_,10000)]);ia=np.concatenate([(U[s:s+10000]@A.T).argmax(1) for s in range(0,M_,10000)])
    X_=P[ih];h=(X_*U).sum(1);Aa=A[ia];g=(Aa*U).sum(1);rho=1/g
    gps=X_/h[:,None]-U;gph=-(Aa/g[:,None]-U)
    Dps=(gps**2).sum(1).mean();Dph=(gph**2).sum(1).mean();cr=(gps*gph).sum(1).mean();e=np.log(h/rho).mean();om=np.log(h.max()/h.min())
    a=np.array([.36,.48,.8]);s=U@a;R2=(X_**2).sum(1);R0=h.max();best=1e9
    for b in np.linspace(-.3,.3,13): best=min(best,(1+2*np.exp(om)+2*be)*Dps+(R2*b*(2-6*s*s)).mean()+R0**3/(2+be)*(h*4*b*b*(2-20*s*s+24*s**4)).mean()-Dph-2*be*e)
    print('(B) %-12s Lemma 3: 2e-(1-w)D_phi+<..> = %.4f   Lemma 4: slack %.4f  (D_psi %.4f)'%(name,2*e-(1-om)*Dph+cr,best,Dps))
gg=(1+5**.5)/2
poly('icosahedron',np.array([(0,1,gg),(0,-1,gg),(1,gg,0),(-1,gg,0),(gg,0,1),(gg,0,-1)]));poly('cube',np.array([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1.]]))
for k in (30,100): Q=rng.normal(size=(k,3));Q/=np.linalg.norm(Q,axis=1)[:,None];poly('random %d'%k,Q)
r_=np.linspace(0,2*np.pi,300,endpoint=False)
poly('ball, 2 caps',np.vstack([np.c_[np.sqrt(1-zz**2)*np.cos(r_),np.sqrt(1-zz**2)*np.sin(r_),0*r_+zz] for zz in np.linspace(0,.9,40)]))
