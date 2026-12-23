# Curated by Paata Ivanisvili
# end-to-end test for any certificate file of qcheck: floating point values (own implementation lp.py: Fam.rows) at random points of random cells against the certified lower bounds
import sys, numpy as np, subprocess, os
import lp
from lp import Fam, sigf_v, betaf, NF, phi
certf,tab,e,mu,ncell=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
L=[l for l in open(certf) if l[0]!='#']; t=L[0].split(); var=t[0]; spec=tuple(int(z) for z in t[1:]); fam=Fam(*spec); x=np.array([float(z) for z in L[1:] if z.strip()]); assert len(x)==fam.n
T=np.array([[float(z) for z in l.split()] for l in open(tab) if l[0]!='#']); Lf=lambda r:np.interp(r,T[:,0],T[:,1])-e
env=dict(os.environ,QDUMP='cells_e2e.txt'); out=subprocess.run(['./qcheck3',certf,tab,str(e),str(mu),'0','1',os.environ.get('TGT','0.002')],capture_output=True,text=True,env=env).stdout; print(out.split('\n')[-5])
C=np.loadtxt('cells_e2e.txt'); rng=np.random.default_rng(3); M=np.sqrt(np.pi**2/4-1); nn=viol=0; gaps=[[],[],[]]
def wrows(y,X):
    'rows for the variable w: chain rule through a change of the basis functions (powers of w=rho-1), done numerically by a Taylor basis change in y at the point'
    r=np.exp(y); w=r-1; f1=Fam(1,spec[1],1,1,spec[4],1,spec[6]); R,Z=f1.rows(y,X); n=f1.n; dh,J,dg,py,pj,ey,ej=spec; LL=np.zeros((4,fam.n+1)); ZZ=np.zeros((5,fam.n+1,NF)); LL[:,-1]=R[:,-1]; ZZ[:,-1]=Z[:,-1]; LL[:,0]=R[:,0]; ZZ[:,0]=Z[:,0]
    # a function s^i has value w^i and y-derivative i w^(i-1) rho; in the basis (1,y): value a+b y, derivative b
    def put(dst,blk0,blk1,i): v=w**i; d=(i*w**(i-1)*r if i else 0.); a,b=v-d*y,d; LL[:,dst]=a*R[:,blk0]+b*R[:,blk1]; ZZ[:,dst]=a*Z[:,blk0]+b*Z[:,blk1]
    k=1; 
    for i in range(dh+1): put(k,1,2,i); k+=1
    o=3
    for i in range(dg+1):
        for j in range(J): put(k,o+j,o+J+j,i); k+=1
    o+=2*J
    for i in range(py+1):
        for q in range(pj+1): put(k,o+q,o+pj+1+q,i); k+=1
    o+=2*(pj+1)
    for i in range(ey+1):
        for q in range(ej+1): put(k,o+q,o+ej+1+q,i); k+=1
    return LL,ZZ
def val(y,X,bets):
    A,Z=(fam.rows if var=='y' else wrows)(y,X); X1=np.append(x,1.); l=A@X1; z=np.einsum('i,kij->kj',X1,Z); r=np.exp(y); W=(sigf_v(r,np.sqrt(X)*np.cos(phi))-Lf(r))/NF; neg=lambda a:(W*np.minimum(a,0)).sum()
    q0=l[0]+(1+x[0])*(r-1)**2/X+neg(z[0]); q2=l[3]+neg(z[4]); q1=min(l[1]*np.cos(b)**2+l[2]*np.sin(b)**2+.5*(neg(z[1]*np.cos(b)**2+z[2]*np.sin(b)**2+z[3]*np.sin(b)*np.cos(b))+neg(z[1]*np.cos(b)**2+z[2]*np.sin(b)**2-z[3]*np.sin(b)*np.cos(b))) for b in bets); return q0,q1,q2
bets=np.linspace(0,np.pi/2,33)
for i in rng.permutation(len(C))[:ncell]:
    y1,y2,v1,v2,need,bad=C[i][:6]; cert=C[i][6:]; m=[9]*3
    for _ in range(8):
        y=rng.choice([y1,y2,rng.uniform(y1,y2)]); v=rng.choice([v1,v2,rng.uniform(v1,v2)]); y=min(max(y,np.log(mu)),np.log(M)-1e-12); r=np.exp(y); X=np.exp(v)-1; Xm=r*r/mu**2-1
        if r>=1: Xm=min(Xm,r*r/betaf(r)**2)
        if X>Xm or X<1e-9: continue
        q=val(y,X,bets); nn+=1; m=[min(a,b) for a,b in zip(m,q)]
    for k in range(3):
        if int(need)>>k&1 and m[k]<9 and cert[k]>-8: gaps[k].append(m[k]-cert[k]); viol+=m[k]<cert[k]-2e-5
print(certf,': points',nn,'violations',viol,' smallest gap (sample minus certified) Q0,Q1,Q2: ',' '.join('%.5f'%min(g) for g in gaps),' median',' '.join('%.4f'%np.median(g) for g in gaps))
