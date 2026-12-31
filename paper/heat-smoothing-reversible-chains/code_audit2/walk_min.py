# Curated by Paata Ivanisvili
# Remark 2.2(b), own program: minimum of I_4(f)/d over the odd functions in T_d on the cycle walk, beta = 9
# f(x) = beta^{-x/4} F(x); constraints sum_x beta^{x/4} sin(x theta_j) F(x) = 0 for the low modes, solved with 400 digits
import numpy as np, sys
from flint import arb_mat, arb, ctx
from scipy.optimize import minimize
ctx.dps=400
def basis(M,beta,d):
    pi=arb.pi(); th=[pi*j/(M+1) for j in range(1,M+1)]
    lam=[float(1+beta-2*arb(beta).sqrt()*t.cos()) for t in th]
    J=sum(l<d for l in lam); q=arb(beta)**(arb(1)/4)
    A=arb_mat([[ (th[j]*x).sin()*q**x for x in range(1,M+1)] for j in range(J)])
    H=arb_mat([[A[j,x] for x in range(M-J)] for j in range(J)]); T=arb_mat([[A[j,x] for x in range(M-J,M)] for j in range(J)])
    S=T.solve(H)
    m=M-J
    rows=[[arb(1) if k==i else arb(0) for k in range(m)] for i in range(m)]+[[-S[i,k] for k in range(m)] for i in range(J)]
    # orthonormal basis of the null space, Gram-Schmidt in high precision (the entries of S are huge, double precision QR loses the space)
    cols=[arb_mat(M,1,[rows[i][k].mid() for i in range(M)]) for k in range(m)]; big=max(abs(float(S[i,k])) for i in range(J) for k in range(m)); done=[]
    for k in range(m-1,-1,-1):
        v=cols[k]
        for _ in range(2):
            for q_ in done: c=(q_.transpose()*v)[0,0]; v=v-q_*c; v=arb_mat(M,1,[t.mid() for t in v.entries()])
        nn=(v.transpose()*v)[0,0].sqrt(); v=v*(1/nn); done.append(arb_mat(M,1,[t.mid() for t in v.entries()]))
    Q=np.array([[float(t) for t in q_.entries()] for q_ in done]).T
    # check: residual of the constraints for the exact basis
    res=max(abs(float((A*q_)[j,0]))/max(1e-300,float(sum(abs(A[j,x]*q_[x,0]) for x in range(M)))) for q_ in done[:3] for j in range(J)); print('   largest entry of S %.1e, relative residual %.1e, orthonormality %.1e'%(big,res,abs(Q.T @ Q-np.eye(m)).max()))
    return Q,J,min(l for l in lam if l>=d)
def run(M,beta=9.0,d=7.83,starts=40,seed=0):
    Q,J,l1=basis(M,beta,d); rng=np.random.default_rng(seed); b=beta**.25
    def fg(c):
        F=Q @ c; Fp=np.append(F[1:],0); Fm=np.append(0,F[:-1])
        # beta^{x/4} (N f)(x) = (1+beta)F(x) - beta*b^{-1} F(x+1) - b F(x-1)
        G=(1+beta)*F-beta/b*Fp-b*Fm
        D=(F**4).sum(); E=(F**3*G).sum()
        dE=3*F**2*G+(1+beta)*F**3-beta/b*np.append(0,(F**3)[:-1])-b*np.append((F**3)[1:],0)
        g=(dE/D-E/D**2*4*F**3); return E/D,Q.T @ g
    best=9e9; x=np.arange(1,M+1)
    for s in range(starts):
        if s%2: c=rng.normal(size=Q.shape[1])
        else:
            a,w=rng.integers(1,M),rng.uniform(1,M/2); c=Q.T @ (np.exp(-((x-a)/w)**2)*(1 if s%4 else np.cos(rng.uniform(0,3)*x)))
        c/=np.linalg.norm(Q @ c,4)
        r=minimize(fg,c,jac=True,method='L-BFGS-B',options=dict(maxiter=5000,maxfun=20000,ftol=1e-13,gtol=1e-10)); best=min(best,r.fun)
    return best/d,J,l1
for M in (24,48,96,160): print('M',M,'min I_4/d = %.4f, low modes %d, least admitted eigenvalue %.4f'%run(M)); sys.stdout.flush()
print('limit: (1+b-b^{3/4}-b^{1/4})/7.83 = %.4f'%((10-9**.75-9**.25)/7.83))
