# Theorems 4 and 5 (period N) and Theorem 3 (A=x^4, q=0): explicit families.
import numpy as np
from common import *
from periodic_energy import spectrum, energy_local
np.set_printoptions(linewidth=170,precision=5)

def comp(mult,p,q):
    N=len(p); Em,Ep,gaps=spectrum(p,q); s=abs(Ep-2)**(mult[0]+2)+abs(Em+2)**(mult[N]+2)
    for l in range(1,N):
        a_,b_=gaps[N-1-l]; x=2*np.cos(pi*l/N); g=b_-a_; d=max(a_-x,x-b_,0.0); s+=g*g*(g+d)**mult[l]
    return s

print('Theorem 4: block sums B_k = sum of local densities in block k, versus N*E_A(J_k) and versus the comparison quantity')
def run(name,A,mult,N,fp,fq,ks,nmax=60000):
    n=np.arange(0,nmax*N+60,dtype=float)
    p=1+fp(n); q=fq(n); S=H_partial(A,p,q); 
    rat=[];rat2=[]
    for k in ks:
        pk=p[k*N+1:(k+1)*N+1]; qk=q[k*N+1:(k+1)*N+1]
        B=S[(k+1)*N]-S[k*N]; E=N*energy_local(A,pk,qk); rat.append(B/E); rat2.append(E/comp(mult,pk,qk))
    print(f'  {name:38s} B_k/(N E): {np.array(rat)}   N E/comparison: {np.array(rat2)}')
ks=[30,100,300,1000,3000,10000]
W3=pmul([-2,1],[-2,1],[2,1],[2,1],[-1,1],[-1,1],[1,1],[1,1],[1,1],[1,1])   # zeros at 2,1,-1,-2: mult 2,2,4,2 (order x_0=2,x_1=1,x_2=-1,x_3=-2)
g=.2
run('N=3 mult(2,2,4,2) p=.2n^-g cos(2pi n/3+1)',W3,[2,2,4,2],3,lambda n:.2*np.maximum(n,1)**-g*np.cos(2*pi*np.floor(n)/3+1),lambda n:0*n,ks)
run('N=3 same + q = .1 n^-g cos(2pi n/3)',W3,[2,2,4,2],3,lambda n:.2*np.maximum(n,1)**-g*np.cos(2*pi*np.floor(n)/3+1),lambda n:.1*np.maximum(n,1)**-g*np.cos(2*pi*np.floor(n)/3),ks)
run('N=3 constant shift q = .2 n^-g',W3,[2,2,4,2],3,lambda n:0*n,lambda n:.2*np.maximum(n,1)**-g,ks)
run('N=2 x^4(4-x^2)^2 gap+shift',pmul([0,0,0,0,1.0],[4,0,-1],[4,0,-1]),[2,4,2],2,lambda n:.2*np.maximum(n,1)**-g*(-1)**n,lambda n:.1*np.maximum(n,1)**-.1,ks)

print('Theorem 5(a), one open gap: coordinates Psi, Newton solution X(t) with only one non-zero component (N=3)')
from scipy.optimize import fsolve
def Psi(X):
    N=len(X)//2; p=X[:N]; q=X[N:]; Em,Ep,gaps=spectrum(p,q); out=[Ep-2,Em+2]
    # complex gap parameter from the 2x2 effective matrix (projection onto the spectral subspace, isometry from polar decomposition)
    for l in range(1,N):
        s=(-1)**l; M=np.zeros((N,N))
        for i in range(N):
            M[i,i]+=q[i]; j=(i-1)%N; w=p[i]*(s if i==0 else 1); M[i,j]+=w; M[j,i]+=w
        x=2*np.cos(pi*l/N); ev,U=np.linalg.eigh(M); idx=np.argsort(abs(ev-x))[:2]; Pl=U[:,idx]@U[:,idx].T
        m=np.arange(1,N+1); B=np.stack([np.cos(pi*l*m/N),np.sin(pi*l*m/N)],1); B/=np.linalg.norm(B,axis=0)
        Y=Pl@B; u,sv,vt=np.linalg.svd(Y,full_matrices=False); Wm=u@vt; R=Wm.T@M@Wm
        out+=[(R[0,0]-R[1,1])/2,R[0,1]]
    return np.array(out)
for comp_i,lab in ((0,'E_+'),(1,'E_-'),(2,'gap 1'),(4,'gap 2')):
    row=[]
    for t in (.1,.05,.025):
        target=np.zeros(6); target[comp_i]=t
        X=fsolve(lambda X:Psi(X)-target,np.array([1.,1,1,0,0,0]),xtol=1e-13)
        Em,Ep,gaps=spectrum(X[:3],X[3:]); row.append((t,np.abs(X-np.array([1.,1,1,0,0,0])).max()/t,Ep-2,Em+2,gaps[1][1]-gaps[1][0],gaps[0][1]-gaps[0][0]))
    print(' ',lab,'  (t, |X-X_0|/t, E_+-2, E_-+2, gap_1, gap_2):'); 
    for r in row: print('     ',np.array(r))
