# Curated by Paata Ivanisvili
# Second-order part of constructor_A.md (evidence only): random odd invariant phi = sum a_j H_j(F), j = 1,3,5,7 (and a second test with even terms).
# Psi(u) = mean over C_u of (d_u phi)^2 and m_phi(u) are computed by direct quadrature on C_u with d_u F(w) = 3 sqrt6 tr(w^2 u); no multiplier is used.
#   (1) Proposition 3: l_m(Psi) = 0;  (2) m_phi = sum a_j lambda_{3j} H_j;  (3) int V = sum c_j a_j^2 (2.3);  (4) -l_m(m_phi^2) / int V  (must be < Theta_m; its maximum over a is the best constant)
import numpy as np
from bodies import Sphere, dirs, ell_geg
from scipy.special import eval_gegenbauer, roots_jacobi, gamma
from lemma6_f import lamf
rng=np.random.default_rng(11)
for m,cf in ((1,(40,30,30,2)),(2,(26,20,20,20)),(4,(26,20,20,20)),(8,(26,22,22,20))):
    n=3*m+1; SP=Sphere(m,*cf); L=m/2; N=16; sv=np.cos(np.pi*(np.arange(N)+.5)/(2*N)); xs,ws=roots_jacobi(40,(m-1)/2,(m-1)/2); ws/=ws.sum()
    nr=lambda j:np.sqrt((ws*eval_gegenbauer(j,L,xs)**2).sum()); B=np.array([eval_gegenbauer(2*i,L,sv)/nr(2*i) for i in range(N)]).T; el=np.array([float(ell_geg(m,i))/nr(2*i) for i in range(N)])
    out=[0,0,0,0]
    for trial in range(6):
        js=[1,3,5,7] if trial<4 else [1,2,3,4,5]; a=rng.normal(size=len(js))/np.array(js)**(1.5 if trial%2 else 0.5)
        def dP(F): h=1e-6; return sum(x*2*L*eval_gegenbauer(j-1,L+1,F)/nr(j) for x,j in zip(a,js))
        Psi=[];Mu=[]
        for s in sv:
            tau=np.arccos(s)/3; u=dirs(tau); e=dirs(tau+np.pi/2); F=SP.F(tau,np.pi/2)
            dF=3*np.sqrt(6)*(SP.y**2*(u*e*e).sum()+(u[0]+u[1])*SP.q[0]+(u[0]+u[2])*SP.q[1]+(u[1]+u[2])*SP.q[2]); g=dP(F)*dF; Psi.append((SP.w*g*g).sum()); Mu.append((SP.w*g).sum())
        Psi=np.array(Psi);Mu=np.array(Mu); co=np.linalg.solve(B,Psi); cm=np.linalg.solve(B,Mu**2); V=co-cm
        out[0]=max(out[0],abs((el*co).sum())/abs(el*co).sum()); out[1]=max(out[1],abs(Mu-sum(x*lamf(m,3*j)*eval_gegenbauer(j,L,sv)/nr(j) for x,j in zip(a,js) if j%2)).max()/abs(Mu).max())
        exact=sum(x*x*(9*j*(j+m)/n-(lamf(m,3*j)**2 if j%2 else 0)) for x,j in zip(a,js)); out[2]=max(out[2],abs(V[0]/exact-1)); out[3]=max(out[3],-(el*cm).sum()/V[0])
    print('m=%d: relative size of l_m(Psi) %.1e; multipliers of m_phi %.1e; (2.3) %.1e; largest -l_m(m_phi^2)/int V in 6 samples %.4f'%(m,*out),flush=True)
