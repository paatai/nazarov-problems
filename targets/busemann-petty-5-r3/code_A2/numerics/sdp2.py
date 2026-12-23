# Curated by Paata Ivanisvili
# flat-linear class I (or O): Shor/RLT relaxation of  max D_psi - r*e  with products (delta>=0)x(curvature>=0), curvature x curvature, delta x delta, zeros x everything
import numpy as np, cvxpy as cp, sys, time
cls,K,ng,r=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]);MU=float(sys.argv[5]);ND=int(sys.argv[6])
if cls=='I': from icobasis import *
else: from octbasis import *
P,W=tri_grid(max(40,K//2+14));G,_=tri_grid(ng)
G=np.vstack([G]+[np.array([ (1-t)*a+t*b for t in np.linspace(.08,.92,ng)]) for a,b in ((p5,p3),(p3,p2),(p2,p5))]+[np.array([p5,p3,p2])]);G/=np.linalg.norm(G,axis=1)[:,None]
ks,B,Bg=basis(K,P,W,extra=G)
m=np.array([mk(k) for k in ks]);n=len(ks);L=ks*(ks+1.);F=Bg[:,0,:];N=F.shape[1]
# homogeneous vector y=(1,e,c_1..c_n) ; linear forms as rows of length n+2 ; scale the coefficients
sc=1/np.sqrt(L)*.05
def form(c0,ce,cc): return np.concatenate([[c0,ce*.01],cc*sc])
DEL=np.array([form(0,1,-(1+m)*F[:,i]) for i in range(N)])
CUR=[]
for i in range(N):
    for th in np.arange(ND)*np.pi/ND:
        u=np.array([np.cos(th),np.sin(th)])
        CUR.append(form(MU,0,-(Bg[:,3,i]*u[0]**2+2*Bg[:,4,i]*u[0]*u[1]+Bg[:,5,i]*u[1]**2)))
CUR=np.array(CUR)
Z=DEL[N-3:];DEL=DEL[:N-3]
print('modes',n,'delta',len(DEL),'curv',len(CUR),flush=True)
Y=cp.Variable((n+2,n+2),PSD=True)
cons=[Y[0,0]==1,DEL@Y[:,0]>=0,CUR@Y[:,0]>=0,Z@Y==0]
cons.append(DEL@Y@CUR.T>=0)
cons.append(DEL@Y@DEL.T>=0)
cons.append(CUR[::2]@Y@CUR[::2].T>=0)
q=np.zeros((n+2,n+2));q[2:,2:]=np.diag(L*m**2*sc**2)
obj=cp.trace(q@Y)-r*.01*Y[0,1]
t0=time.time();pr=cp.Problem(cp.Maximize(obj),cons)
pr.solve(solver=cp.SCS,eps=1e-6,max_iters=20000,verbose=False)
y=Y.value[0]
print(pr.status,'max(D_psi - r e)=%.6f'%pr.value,'e=%.5f'%(y[1]*.01),'c',np.round(y[2:6]*sc[:4],4),'eigs',np.round(np.linalg.eigvalsh(Y.value)[-4:],4),'time %.0f'%(time.time()-t0))
