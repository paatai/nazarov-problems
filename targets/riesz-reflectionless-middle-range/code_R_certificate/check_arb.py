# Curated by Paata Ivanisvili
# Independent evaluation of the scaled matrix M' at random points directly from formula (4.3) of constructor_R_NR1.md with 300-bit ball arithmetic
# (python-flint), and comparison with the intervals printed by verify_M_tests ("evali"). No scaling tricks, no cancellation treatment.
import sys,subprocess,random
from flint import arb,ctx,fmpq
ctx.prec=300
fn=sys.argv[1]; L=open(fn).read().strip().split('\n'); h=[int(x) for x in L[1].split()]; Q=lambda k:arb(fmpq(k,1000))
s,s1,e,m,i0,j0,eta,eta1,eta2=[Q(k) for k in h[:9]]; N=s1+1; n0=1-(s1-s)/2; T=[]
for l in L[2:]:
    w=l.split(); T.append((w[0],int(w[1]),int(w[2]),int(w[3]),int(w[4]),int(w[5]),arb(fmpq(int(w[6]),10**9))))
def mat(a,b,frame,z,sg,isx):
    P=(a-1,b); p=(a,b); r2=P[0]**2+P[1]**2; R2=a*a+b*b; r=r2.sqrt(); R=R2.sqrt()
    def f(l,j,g,k):   # value, gradient
        v=(r.log()*Q(l)+R.log()*Q(j)+((1+R2)/2).log()*Q(g)/2).exp(); w=R2-1; d=[v*(Q(l)*P[i]/r2+Q(j)*p[i]/R2+Q(g)*p[i]/(1+R2)) for i in (0,1)]
        if k==0: return v,d
        return v*w**k,[d[i]*w**k+v*k*w**(k-1)*2*p[i] for i in (0,1)]
    chi=1/(1+r2).sqrt(); gc=[-P[i]*chi**3 for i in (0,1)]; Ph=[P[i]/r for i in (0,1)]; kchi=Ph[0]*gc[0]+Ph[1]*gc[1]+n0*(1-chi)/r
    M=[[arb(0)]*4 for _ in range(4)]
    def add(i,j,x): 
        M[i][j]=M[i][j]+x
        if i!=j: M[j][i]=M[j][i]+x
    b0=(s+1)*(-(s+1)*r.log()).exp(); v=[Ph[0],Ph[1],-n0/r,kchi]
    for i in range(4):
        for j in range(i,4): add(i,j,b0*v[i]*v[j])
    def lin(g,c):    # c * (grad g . grad U) * c_x
        add(0,3,c*g[0]/2); add(1,3,c*g[1]/2); add(3,3,c*(g[0]*gc[0]+g[1]*gc[1]))
    S=h[0]; E=h[2]
    lin(f(-S-1000,0,0,0)[1],n0); lin(f(-S-1000,E,0,0)[1],-n0); H=arb(0)
    for ty,c,l,j,g,k,co in T:
        F,d=f(l,j,g,k)
        if ty=='H':
            H+=co*F; add(0,0,co*F); add(1,1,co*F)
            for i in (0,1): add(i,3,co*(F*gc[i]+chi*d[i]/2)); add(i,2,co*d[i]/2)
            dd=d[0]*gc[0]+d[1]*gc[1]; add(2,3,co*dd/2); add(3,3,co*(F*(gc[0]**2+gc[1]**2)+chi*dd)); lin(f(l,E-S-1000-l-j-g,g,0)[1],-co)
        else:
            X=P if c==1 else p; V=[X[0]*F,X[1]*F]; dv=N*F+X[0]*d[0]+X[1]*d[1]
            if ty=='A': add(0,2,co*V[0]);add(1,2,co*V[1]);add(2,2,co*dv)
            elif ty=='B': add(0,3,co*V[0]);add(1,3,co*V[1]);add(2,3,co*dv)
            else: add(3,3,co*dv)
    c_,s_=frame; G=[[c_,-s_,arb(0),arb(0)],[s_,c_,arb(0),arb(0)],[arb(0),arb(0),arb(1),arb(0)],[arb(0),arb(0),arb(0),arb(1)]]   # columns: frame vectors
    if isx: G[0][2]=c_*n0/z; G[1][2]=s_*n0/z                 # d_rho W = D + (n0/rho) W
    X=[[sum(G[k][i]*M[k][l]*G[l][j] for k in range(4) for l in range(4)) for j in range(4)] for i in range(4)]; sc=[(-z.log()*q/2).exp() for q in sg]
    return [X[i][j]*sc[i]*sc[j] for i in range(4) for j in range(i,4)],H*sc[1]*sc[1]
random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 1); pts=[]; inp=''
for r in range(4):
    for _ in range(int(sys.argv[2]) if len(sys.argv)>2 else 15):
        if r<3: u,v=random.uniform(-30,-1) if random.random()<.5 else random.uniform(-6,-1),random.uniform(0,3.14159)
        else: u,v=random.uniform(-2.7,2.7),random.uniform(0.01,2.7)
        pts.append((r,u,v)); inp+='%d %.17g %.17g\n'%(r,u,v)
out=subprocess.run(["./verify_M_tests",fn,"evali"],input=inp,capture_output=True,text=True).stdout.strip().split('\n'); bad=0; wd=0
jd=s+1-e-m; cz=-2*jd-2+j0
for (r,u,v),l in zip(pts,out):
    w=[float(x) for x in l.split()]; U,V=arb(u),arb(v)
    if r==0: z=U.exp(); a,b=1+z*V.cos(),z*V.sin(); fr=(V.cos(),V.sin()); sg=[-(s+1),-i0,-s-3+eta,-s-1-eta1]
    elif r==1: z=U.exp(); a,b=z*V.cos(),z*V.sin(); fr=(V.cos(),V.sin()); sg=[-j0,-j0,-j0-2,cz]
    elif r==2: z=U.exp(); a,b=V.cos()/z,V.sin()/z; fr=(V.cos(),V.sin()); sg=[m,m,m+2,N+eta2]
    else: z=arb(1); a,b=U,V; fr=(arb(1),arb(0)); sg=[arb(0)]*4
    X,H=mat(a,b,fr,z,sg,r==0)
    for k,x in enumerate(X+[H]):
        lo,hi=arb(w[2*k]),arb(w[2*k+1]); wd=max(wd,w[2*k+1]-w[2*k])
        if not (x>=lo and x<=hi) and not (abs(x)<arb('1e-60') and w[2*k]<=0<=w[2*k+1]): bad+=1; print('NOT CONTAINED',r,u,v,k,x,w[2*k],w[2*k+1])
print('points %d, entries %d, not contained %d, largest interval width %.2e'%(len(pts),11*len(pts),bad,wd))
