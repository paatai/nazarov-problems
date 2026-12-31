# Curated by Paata Ivanisvili
# optimize the parameters of H (several terms) for the lower-bound program, gradient by the envelope theorem
import qf2
from qf2 import *
from dual import *
from scipy.optimize import minimize
def setup(sm,A=[.05,.12,.2,.35,.5,.65,.8,.88,.95],De=.7,tx=-6.,oz=-7.,zt=6.,k=1.3):
    b=lambda lo,hi:[(a,De,lo,hi) for a in A]; return fine(k=k),DicS(sm,b(tx,.4),b(oz,zt),tx=tx,oz=oz)
def dec_(th,n): return [(np.exp(th[3*i]),1. if i==0 else th[3*i+1],np.exp(th[3*i+2])) for i in range(n)]
def fg(th,n,sm,Y,Dc,log):
    H=dec_(th,n); P=Par2(sm,H); t=time.time(); Ms=[Mat(P,Dc,Y)]; w,kap,E,mn,u=solve_d(Ms,0.); q=P.q; sg=Dc.B(sm) @ w; Z=Dc.Z; z=u[0]/ph(P,Y); k=z>1e-13; Yk=Y[k];zk=z[k];T=Dc.T
    F=D2(Z,Z)**-q;Fy=D2(Yk,Z)**-q; Us=F @ sg/(2*q);Uy=Fy @ sg/(2*q); J=lambda Y:((X_(Y)+T)**(1-q)-X_(Y)**(1-q))/(1-q)*w[0]/(2*q); Us+=J(Z);Uy+=J(Yk); A_=Fy.T @ zk/(2*q)
    m=6;tau=T*((np.arange(m)+.5)/m)**3; 
    def Phi(H): 
        P2=Par2(sm,H); hz=Hf(P2,Z); return zk @ (Hf(P2,Yk)*Uy)+(sg*hz) @ A_-zk @ Hstar(P2,Yk)-(sg*hz) @ Us
    g=np.zeros(len(th)); 
    for i in range(len(th)):
        if i==1: continue
        d=np.zeros(len(th));d[i]=1e-4; g[i]=(Phi(dec_(th+d,n))-Phi(dec_(th-d,n)))/2e-4
    if not log or E[0]>max(l[0] for l in log): print('  E %.5f'%E[0],[tuple(round(float(x),5) for x in h) for h in H],'%.0fs'%(time.time()-t),flush=True)
    log.append((E[0],H)); return -100*E[0],-100*g
if __name__=="__main__":
    sm=float(sys.argv[1]); n=int(sys.argv[2]); Y,Dc=setup(sm); log=[]
    th0=[np.log(.045),1.,np.log(1.4),np.log(.005),.3,np.log(.05),np.log(.003),0.,np.log(.3),np.log(.003),-.6,np.log(.3)][:3*n]
    r=minimize(fg,np.array(th0),args=(n,sm,Y,Dc,log),jac=True,method='L-BFGS-B',bounds=([(-9,1),(1,1),(-6,3)]+[(-12,1),(-6,6),(-7,3)]*(n-1)),options=dict(maxiter=25,maxfun=int(sys.argv[3])))
    b=max(log,key=lambda l:l[0]); print('best',sm,b)
