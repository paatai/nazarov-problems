# Curated by Paata Ivanisvili
# Independent (constructor H) evaluation of (4.3) of constructor_R_NR1.md at random points, 60 digits, directly from the definitions.
import random,sys
from mpmath import mp,mpf,sqrt,exp,cos,sin,pi,matrix,eigsy,diag
mp.dps=90
L=[l.split() for l in open('cert_s1400.txt').read().split('\n')[1:] if l.strip()]
s,s1,e,m,i0,j0,eta,eta1,eta2=[mpf(int(v))/1000 for v in L[0][:9]]; T=[(t[0],int(t[1]),mpf(int(t[2]))/1000,mpf(int(t[3]))/1000,mpf(int(t[4]))/1000,int(t[5]),mpf(int(t[6]))/10**9) for t in L[1:]]
assert len(T)==int(L[0][9]); kap=s1-s;n0=1-kap/2;N=s1+1
print('kappa,n0,N',kap,n0,N,' sum of the p rho^(-s-1) coefficients of F_b minus n0 e/2:',mp.nstr(sum(t[6] for t in T if t[0]=='B' and t[1]==0 and t[2]==-s-1)-n0*e/2,5))
def fun(P,p,r2,R2,l,j,g,k,c2=2):
    # value and gradient of rho^l |p|^j ((1+|p|^2)/c2)^(g/2) (|p|^2-1)^k ; P=p-x, p vectors (2 comps)
    w=R2-1; base=r2**(l/2)*R2**(j/2)*((1+R2)/c2)**(g/2); q=w**k if k>0 else mpf(1); f=base*q; dk=(k*w**(k-1) if k>0 else mpf(0))
    G=[f*(l*P[i]/r2+j*p[i]/R2+g*p[i]/(1+R2))+base*dk*2*p[i] for i in range(2)]; return f,G
def Mat(P,p):
    r2=P[0]**2+P[1]**2;R2=p[0]**2+p[1]**2;r=sqrt(r2); M=matrix(4,4)   # variables (W1,W2,W,c)
    def add(u,v,co):   # co * u.v symmetrised ; u,v 4-vectors
        for i in range(4):
            for j in range(4): M[i,j]+=co*(u[i]*v[j]+u[j]*v[i])/2
    chi=1/sqrt(1+r2); dchi=[-chi**3*P[i] for i in range(2)]; e1=[1,0,0,dchi[0]];e2=[0,1,0,dchi[1]]; ph=[P[0]/r,P[1]/r]
    omc=r2/(1+r2+sqrt(1+r2)); kchi=-chi**3*r+n0*omc/r
    DW=[ph[0],ph[1],-n0/r,kchi]; add(DW,DW,(s+1)*r**(-s-1))
    H=mpf(0);dH=[mpf(0)]*2;H0=[mpf(0)]*2
    for t in T:
        if t[0]!='H': continue
        _,c,l,j,g,k,co=t; f,G=fun(P,p,r2,R2,l,j,g,k); H+=co*f; dH=[dH[i]+co*G[i] for i in range(2)]
        # H_0(p)=|p|^{e-s-1}H(p/|p|^2): rho->rho/|p|, |p|->1/|p|, (1+1/|p|^2)=(1+|p|^2)/|p|^2
        f,G=fun(P,p,r2,R2,l,e-s-1-l-j-g,g,0); H0=[H0[i]+co*G[i] for i in range(2)]
    Wv=[0,0,1,chi]; add(e1,e1,H);add(e2,e2,H); add(Wv,[dH[0],dH[1],0,dH[0]*dchi[0]+dH[1]*dchi[1]],1)
    # c grad(h0-n0 rho^{-s-1}) : n0 rho^{-s-1}(|p|^e-1)
    f,G=fun(P,p,r2,R2,-s-1,e,mpf(0),0); f1,G1=fun(P,p,r2,R2,-s-1,mpf(0),mpf(0),0); g0=[H0[i]+n0*(G[i]-G1[i]) for i in range(2)]
    add([0,0,0,1],[g0[0],g0[1],0,g0[0]*dchi[0]+g0[1]*dchi[1]],-1)
    for (ty,c,l,j,g,k,co) in T:
        if ty=='H': continue
        f,G=fun(P,p,r2,R2,l,j,g,k); v=P if c==1 else p; F=[v[i]*f*co for i in range(2)]; dv=co*(N*f+v[0]*G[0]+v[1]*G[1])
        if ty=='A': add([0,0,1,0],[F[0],F[1],0,0],2); M[2,2]+=dv
        elif ty=='B': add([0,0,0,1],[F[0],F[1],0,0],2); add([0,0,1,0],[0,0,0,1],2*dv)
        else: M[3,3]+=dv
    return M,H,r,sqrt(R2)
def scaled(reg,u,th):
    z=exp(mpf(u)); c,q=cos(mpf(th)),sin(mpf(th))
    if reg=='x': P=[z*c,z*q];p=[1+P[0],P[1]]
    elif reg=='0': p=[z*c,z*q];P=[p[0]-1,p[1]]
    else: p=[c/z,q/z];P=[p[0]-1,p[1]]
    M,H,r,R=Mat(P,p)
    # frame: radial, tangential ; at x the radial variable is D_W : W_r = D_W + n0 W/r - (nothing in c)
    B=matrix(4,4); B[0,0]=c;B[1,0]=q;B[0,1]=-q;B[1,1]=c;B[2,2]=1;B[3,3]=1
    if reg=='x': B[0,2]=c*n0/r;B[1,2]=q*n0/r
    Q=B.T*M*B
    sg={'x':(-s-1,-i0,-s-3+eta,-s-1-eta1),'0':(-j0,-j0,-j0-2,-2*(s+1-e-m)-2+j0),'i':(m,m,m+2,N+eta2)}[reg]
    for i in range(4):
        for j in range(4): Q[i,j]*=z**(-(sg[i]+sg[j])/2)
    return min(eigsy((Q+Q.T)/2,eigvals_only=True)), H*z**(-{'x':-i0,'0':-j0,'i':m}[reg])
if __name__=="__main__":
    random.seed(int(sys.argv[1])); n=int(sys.argv[2]); out={}
    for reg in 'x0i':
        lo=(mpf(9),None);h=mpf(9)
        for k in range(n):
            u=-1-random.random()*79 if k%2 else -1-random.random()*8; th=random.random()*float(pi) if k%4 else 10**(-6*random.random()); th=th if k%8 else float(pi)-10**(-6*random.random())
            ev,H=scaled(reg,u,th); h=min(h,H)
            if ev<lo[0]: lo=(ev,(round(u,2),round(th,4)))
        print('region',reg,n,'points: min eigenvalue of the scaled matrix',mp.nstr(lo[0],5),'at (log z,theta)',lo[1],' min scaled H',mp.nstr(h,5),flush=True)
    lo=(mpf(9),None);h=mpf(9);cnt=0
    while cnt<n:
        a=random.uniform(-2.72,2.72);b=random.uniform(0,2.72) if cnt%5 else 10**(-6*random.random()); r=((a-1)**2+b*b)**.5;R=(a*a+b*b)**.5
        if R>2.7183 or R<.3679 or r<.3679: continue
        cnt+=1; M,H,_,_=Mat([mpf(a)-1,mpf(b)],[mpf(a),mpf(b)]); ev=min(eigsy((M+M.T)/2,eigvals_only=True)); h=min(h,H)
        if ev<lo[0]: lo=(ev,(round(a,3),round(b,3)))
    print('region middle',n,'points: min eigenvalue of M (unscaled)',mp.nstr(lo[0],5),'at',lo[1],' min H',mp.nstr(h,5),flush=True)
