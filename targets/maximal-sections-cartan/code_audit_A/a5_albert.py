# Curated by Paata Ivanisvili
# Facts (i)-(iv) of the fifth report on the Albert algebra, tested with explicit 3x3 octonionic Hermitian matrices (floating point, double precision),
# and the section formula (1.1) for m = 8 against random elements of F_4.
import numpy as np, sys
from scipy.linalg import expm, null_space
rng=np.random.default_rng(17)
# octonions by Cayley-Dickson: (p,q)(r,s) = (pr - s*q, sp + q r*)
def conj(x): y=-x.copy(); y[0]=x[0]; return y
def mul(x,y):
    n=len(x)
    if n==1: return x*y
    h=n//2; p,q,r,s=x[:h],x[h:],y[:h],y[h:]
    return np.concatenate([mul(p,r)-mul(conj(s),q),mul(s,p)+mul(q,conj(r))])
# element of J: 27 numbers (x11,x22,x33,x12(8),x13(8),x23(8)); inner product tr(x o y): off-diagonal entries count twice -> use orthonormal coordinates sqrt2*entry
r2=np.sqrt(2)
def mat(v):
    M=np.zeros((3,3,8)); M[0,0,0],M[1,1,0],M[2,2,0]=v[:3]
    M[0,1]=v[3:11]/r2; M[0,2]=v[11:19]/r2; M[1,2]=v[19:27]/r2
    M[1,0]=conj(M[0,1]); M[2,0]=conj(M[0,2]); M[2,1]=conj(M[1,2]); return M
def vec(M): return np.concatenate([[M[0,0,0],M[1,1,0],M[2,2,0]],M[0,1]*r2,M[0,2]*r2,M[1,2]*r2])
def jordan(v,w):
    A,B=mat(v),mat(w); C=np.zeros((3,3,8))
    for i in range(3):
        for j in range(3):
            for k in range(3): C[i,j]+=(mul(A[i,k],B[k,j])+mul(B[i,k],A[k,j]))/2
    return vec(C)
E=np.eye(27); T=np.array([[jordan(E[i],E[j]) for j in range(27)] for i in range(27)])   # T[i,j] = e_i o e_j
def jd(v,w): return np.einsum('i,j,ijk->k',v,w,T)
x,y=rng.normal(size=(2,27)); x2=jd(x,x)
print('Jordan identity (x o y) o x^2 = x o (y o x^2):',np.abs(jd(jd(x,y),x2)-jd(x,jd(y,x2))).max(),'| <x,y> = tr(x o y):',abs(x@y-jd(x,y)[:3].sum()))
def Lm(v): return np.einsum('i,ijk->kj',v,T)
# Lie algebra of derivations: span of [L_a,L_b]
Ls=[Lm(E[i]) for i in range(27)]; D=np.array([(Ls[i]@Ls[j]-Ls[j]@Ls[i]).ravel() for i in range(27) for j in range(i)])
U,s,Vt=np.linalg.svd(D,full_matrices=False); rk=(s>1e-9).sum(); basis=Vt[:rk].reshape(rk,27,27)
X=np.einsum('a,aij->ij',rng.normal(size=rk),basis); print('dim of the algebra of inner derivations:',rk,'(52) | derivation property:',np.abs(X@jd(x,y)-jd(X@x,y)-jd(x,X@y)).max(),'| skew:',np.abs(X+X.T).max())
tr=np.zeros(27); tr[:3]=1; det=lambda v: None
def sharp(v): t1=v[:3].sum(); v2=jd(v,v); return v2-t1*v+(t1*t1-v2[:3].sum())/2*tr
u=np.zeros(27); u[:3]=rng.normal(size=3)
print('(i): diag(u)^# :',np.abs(sharp(u)[:3]-np.array([u[1]*u[2],u[0]*u[2],u[0]*u[1]])).max(),' (x^#)_22 = x11 x33-|x13|^2:',abs(sharp(x)[1]-(x[0]*x[2]-(x[11:19]**2).sum()/2)))
def group(k=12):
    g=np.eye(27)
    for _ in range(k): g=g@expm(np.einsum('a,aij->ij',rng.normal(size=rk)*2.0,basis))
    return g
g=group(); print('     g is an automorphism:',np.abs(g@jd(x,y)-jd(g@x,g@y)).max(),' orthogonal:',np.abs(g@g.T-np.eye(27)).max(),' equivariance of #:',np.abs(sharp(g@x)-g@sharp(x)).max())
# (ii) stabiliser of e_2
e2=E[1]; M=np.array([B@e2 for B in basis]).T; ker=null_space(M,rcond=1e-9); st=np.einsum('ai,ajk->ijk',ker,basis); print('(ii) dim of the stabiliser of e_2:',ker.shape[1],'(36)')
W=np.zeros((9,27)); W[0,0],W[0,2]=1/r2,-1/r2; W[1:,11:19]=np.eye(8)       # traceless part of the 13-block, orthonormal
R9=np.einsum('pi,aij,qj->apq',W,st,W); out=max(np.abs(st@W.T-np.einsum('qi,aqp->aip',W,R9)).max(),np.abs(st@tr).max()); print('     it maps the 9-space into itself:',out,'| rank of the image in so(9):',np.linalg.matrix_rank(R9.reshape(len(st),-1),tol=1e-9),'(36), skew:',np.abs(R9+R9.transpose(0,2,1)).max())
# (iii) complement, action on diagonal elements, Jacobian on E
U2,s2,Vt2=np.linalg.svd(ker.T); comp=Vt2[ker.shape[1]:]; cb=np.einsum('ia,ajk->ijk',comp,basis); print('(iii) dim of the complement:',len(cb),'(16)')
off=np.r_[3:11,19:27]; lam=np.array([1.3,-0.2,-1.1]); dg=np.zeros(27); dg[:3]=lam; A=(cb@dg)[:,off]; sv=np.linalg.svd(A)[1]; print('     singular values of X -> X.diag:',np.unique(np.round(sv/sv[0],9)),' expected ratio',(lam[1]-lam[2])/(lam[0]-lam[1]),' or inverse; components outside x12,x23:',np.abs(np.delete(cb@dg,off,1)).max())
vals=[]
for _ in range(5):
    yy=np.zeros(27); yy[1]=rng.normal(); yy[0]=rng.normal(); yy[2]=-yy[0]-yy[1]; yy[11:19]=rng.normal(size=8); A=(cb@yy); l=yy[1]; detY=(yy[0]-l)*(yy[2]-l)-(yy[11:19]**2).sum()/2
    vals.append(abs(np.linalg.det(A[:,off]))/abs(detY)**8); assert np.abs(np.delete(A,off,1)).max()<1e-12
print('     |det(X -> X.y)|/|det Y|^8 for random y in E:',np.array(vals)/vals[0])
# (iv) law of the diagonal of g e_2 (Dirichlet(4,4,4)), and the moments of <u,g x>
N=int(sys.argv[1]) if len(sys.argv)>1 else 40000
gens=[group(3) for _ in range(60)]; g=group(20); acc=[]; lamx=np.array([0.9,0.25,-1.15]); xd=np.zeros(27); xd[:3]=lamx; ud=np.zeros(27); ud[:3]=np.array([0.8,0.1,-0.9]); ud/=np.linalg.norm(ud); tv=[]
for i in range(N):
    g=gens[rng.integers(60)]@g
    if i%500==0: q,_=np.linalg.qr(g); g=g if np.abs(g@g.T-np.eye(27)).max()<1e-9 else group(20)
    h=g; acc.append(h[:3,1]); tv.append(ud@(h@xd)); 
acc=np.array(acc); tv=np.array(tv)
from math import gamma
def dm(p): # Dirichlet(4,4,4) moments
    s=sum(p); r=gamma(12)/gamma(12+s)
    for k in p: r*=gamma(4+k)/gamma(4)
    return r
print('(iv) moments of (a_1,a_2,a_3), N =',N)
for p in ((1,0,0),(2,0,0),(1,1,0),(3,0,0),(1,1,1),(2,2,0),(4,0,0)):
    f=(acc**np.array(p)).prod(1); print('     ',p,'%.6f +- %.6f  exact %.6f'%(f.mean(),f.std()/N**.5,dm(p)))
# distribution of t = <u,gx> against (1.1): probabilities of intervals
from numpy.polynomial.legendre import leggauss
G,wG=leggauss(40)
def cdf_like(edges,u,lamx):
    a_,b_=u[0]-u[1],u[1]-u[2]; l=1.5*lamx[1]; R=np.sqrt(-(lamx[0]-lamx[1])*(lamx[2]-lamx[1])+l*l)
    X=(G+1)/2*a_; Y=(G+1)/2*b_; wx=wG/2*a_; wy=wG/2*b_; XX,YY=np.meshgrid(X,Y,indexing='ij'); WW=np.outer(wx,wy)*(XX*YY*(a_-XX)*(a_+YY)*(b_+XX)*(b_-YY))**3*(XX+YY)
    F=lambda v: v-v**3+3*v**5/5-v**7/7; Z=(WW*32/35).sum(); out=[]
    for e in edges:
        v=np.clip((e+2*l*u[1]+l*(XX-YY))/((XX+YY)*R),-1,1); out.append((WW*(F(v)-F(-1.0))).sum()/Z)
    return np.array(out)
edges=np.linspace(-1.2,1.2,13); c=cdf_like(edges,ud[:3],lamx); pr=np.diff(c); hi=np.histogram(tv,edges)[0]/N
print('law of t: interval probabilities, simulation / formula (1.1) / difference in standard errors')
for i in range(len(pr)): print('     [%5.2f,%5.2f] %.5f %.5f %5.1f'%(edges[i],edges[i+1],hi[i],pr[i],(hi[i]-pr[i])/np.sqrt(max(pr[i],1e-9)*(1-pr[i])/N)))
