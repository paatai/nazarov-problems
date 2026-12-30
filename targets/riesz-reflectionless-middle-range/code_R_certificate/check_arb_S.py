# Curated by Paata Ivanisvili
# Independent evaluation of the scaled matrix at random points (p,s) directly from formula (4.3) with 300-bit ball arithmetic (python-flint);
# comparison with the intervals of verify_S_tests ("evali"). python3 check_arb_S.py CERT points seed
import sys,subprocess,random
from fractions import Fraction as Fr
from flint import arb,ctx,fmpq
ctx.prec=300
fn=sys.argv[1]; L=open(fn).read().strip().split('\n'); h=[int(x) for x in L[1].split()]; sref=h[0]; par=[(h[1+2*i],h[2+2*i]) for i in range(8)]; sm,hm,n=[int(x) for x in L[2].split()]; T=[l.split() for l in L[3:]]; assert len(T)==n
def q(x): x=Fr(x); return arb(fmpq(x.numerator,x.denominator))
Q14=q(Fr(sref,1000))
def setup(sf):   # sf: exact rational s
    global s,s1,e,m,i0,j0,eta,eta1,eta2,N,n0,TT; ex=lambda a,b:q(Fr(a,1000)+Fr(b,1000)*(sf-Fr(sref,1000))); s=q(sf); s1,e,m,i0,j0,eta,eta1,eta2=[ex(*p) for p in par]; N=s1+1; n0=1-(s1-s)/2; TT=[]
    for w in T: v=[int(x) for x in w[1:]]; TT.append((w[0],v[0],ex(v[1],v[2]),ex(v[3],v[4]),ex(v[5],v[6]),v[7],q((Fr(v[8])+Fr(v[9])*(sf-Fr(sm,10**6))/Fr(hm,10**6))/10**9)))
def mat(a,b,frame,z,sg,isx):
    P=(a-1,b); p=(a,b); r2=P[0]**2+P[1]**2; R2=a*a+b*b; r=r2.sqrt(); R=R2.sqrt(); lr,lR,lG=r.log(),R.log(),((1+R2)/2).log()
    def f(l,j,g,k):   # value, gradient
        v=(lr*l+lR*j+lG*g/2).exp(); w=R2-1; d=[v*(l*P[i]/r2+j*p[i]/R2+g*p[i]/(1+R2)) for i in (0,1)]
        if k==0: return v,d
        return v*w**k,[d[i]*w**k+v*k*w**(k-1)*2*p[i] for i in (0,1)]
    chi=1/(1+r2).sqrt(); gc=[-P[i]*chi**3 for i in (0,1)]; Ph=[P[i]/r for i in (0,1)]; kchi=Ph[0]*gc[0]+Ph[1]*gc[1]+n0*(1-chi)/r
    M=[[arb(0)]*4 for _ in range(4)]
    def add(i,j,x): 
        M[i][j]=M[i][j]+x
        if i!=j: M[j][i]=M[j][i]+x
    b0=(s+1)*(-(s+1)*lr).exp(); v=[Ph[0],Ph[1],-n0/r,kchi]; O=arb(0)
    for i in range(4):
        for j in range(i,4): add(i,j,b0*v[i]*v[j])
    def lin(g,c): add(0,3,c*g[0]/2); add(1,3,c*g[1]/2); add(3,3,c*(g[0]*gc[0]+g[1]*gc[1]))
    lin(f(-s-1,O,O,0)[1],n0); lin(f(-s-1,e,O,0)[1],-n0); H=arb(0)
    for ty,c,l,j,g,k,co in TT:
        F,d=f(l,j,g,k)
        if ty=='H':
            H+=co*F; add(0,0,co*F); add(1,1,co*F)
            for i in (0,1): add(i,3,co*(F*gc[i]+chi*d[i]/2)); add(i,2,co*d[i]/2)
            dd=d[0]*gc[0]+d[1]*gc[1]; add(2,3,co*dd/2); add(3,3,co*(F*(gc[0]**2+gc[1]**2)+chi*dd)); lin(f(l,e-s-1-l-j-g,g,0)[1],-co)
        else:
            X=P if c==1 else p; V=[X[0]*F,X[1]*F]; dv=N*F+X[0]*d[0]+X[1]*d[1]
            if ty=='A': add(0,2,co*V[0]);add(1,2,co*V[1]);add(2,2,co*dv)
            elif ty=='B': add(0,3,co*V[0]);add(1,3,co*V[1]);add(2,3,co*dv)
            else: add(3,3,co*dv)
    c_,s_=frame; G=[[c_,-s_,O,O],[s_,c_,O,O],[O,O,arb(1),O],[O,O,O,arb(1)]]
    if isx: G[0][2]=c_*n0/z; G[1][2]=s_*n0/z                 # d_rho W = D + (n0/rho) W
    X=[[sum(G[k][i]*M[k][l]*G[l][j] for k in range(4) for l in range(4)) for j in range(4)] for i in range(4)]; sc=[(-z.log()*x/2).exp() for x in sg]
    return [X[i][j]*sc[i]*sc[j] for i in range(4) for j in range(i,4)],H*sc[1]*sc[1]
random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 1); pts=[]; inp=''
for r in range(4):
    for _ in range(int(sys.argv[2]) if len(sys.argv)>2 else 15):
        if r<3: u,v=random.uniform(-30,-1) if random.random()<.5 else random.uniform(-6,-1),random.uniform(0,3.14159)
        else: u,v=random.uniform(-2.7,2.7),random.uniform(0.01,2.7)
        sv=random.uniform((sm-hm)/1e6,(sm+hm)/1e6); pts.append((r,u,v,sv)); inp+='%d %.17g %.17g %.17g\n'%(r,u,v,sv)
out=subprocess.run(['./verify_S_tests',fn,'evali'],input=inp,capture_output=True,text=True).stdout.strip().split('\n'); bad=0; wd=0; assert len(out)==len(pts)
for (r,u,v,sv),l in zip(pts,out):
    setup(Fr(sv)); jd=s+1-e-m; cz=-2*jd-2+j0; w=[float(x) for x in l.split()]; U,V=arb(u),arb(v)
    if r==0: z=U.exp(); a,b=1+z*V.cos(),z*V.sin(); fr=(V.cos(),V.sin()); sg=[-(s+1),-i0,-s-3+eta,-s-1-eta1]
    elif r==1: z=U.exp(); a,b=z*V.cos(),z*V.sin(); fr=(V.cos(),V.sin()); sg=[-j0,-j0,-j0-2,cz]
    elif r==2: z=U.exp(); a,b=V.cos()/z,V.sin()/z; fr=(V.cos(),V.sin()); sg=[m,m,m+2,N+eta2]
    else: z=arb(1); a,b=U,V; fr=(arb(1),arb(0)); sg=[arb(0)]*4
    X,H=mat(a,b,fr,z,sg,r==0)
    rr,RR=((a-1)**2+b*b).sqrt(),(a*a+b*b).sqrt(); w_=2*rr*RR/(1+RR**2); fac=((w_/z if r<2 else w_).log()*(s-Q14)).exp(); X=[x*fac for x in X]; H=H*fac   # the program multiplies by (rho|p|/G)^{s-sref}; near x and 0 the power of z is moved to the scales
    for k,x in enumerate(X+[H]):
        lo,hi=arb(w[2*k]),arb(w[2*k+1]); wd=max(wd,w[2*k+1]-w[2*k])
        if not (x>=lo and x<=hi) and not (abs(x)<arb('1e-60') and w[2*k]<=0<=w[2*k+1]): bad+=1; print('NOT CONTAINED',r,u,v,sv,k,x,w[2*k],w[2*k+1])
print('points (p,s) %d, entries %d, not contained %d, largest interval width %.2e'%(len(pts),11*len(pts),bad,wd))
