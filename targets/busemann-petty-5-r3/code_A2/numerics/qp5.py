# Curated by Paata Ivanisvili
# only: delta>=0 (optionally zeros on the axes), 4e = D_psi+D_phi, cubic identity linearised at p*.  Minimise the slack s (unit D_psi-share of degree 6)
import numpy as np, cvxpy as cp, sys
from icobasis import *
K=int(sys.argv[1]); ng=int(sys.argv[2]); zeros=int(sys.argv[3]); rounds=int(sys.argv[4])
P,W=tri_grid(max(44,K//2+14))
G,_=tri_grid(ng)
G=np.vstack([G]+[np.array([ (1-t)*a+t*b for t in np.linspace(.03,.97,ng)]) for a,b in ((p5,p3),(p3,p2),(p2,p5))]+[np.array([p5,p3,p2])]);G/=np.linalg.norm(G,axis=1)[:,None]
ks,B,Bg=basis(K,P,W,extra=G)
F=Bg[:,0,:];N=F.shape[1]
m=np.array([mk(k) for k in ks]);L=ks*(ks+1.)
hi=ks>=10;n=hi.sum();m6=m[0]
g1=-(m[:,None]*B[:,1]);g2=-(m[:,None]*B[:,2]);h11=-m[:,None]*B[:,3];h12=-m[:,None]*B[:,4];h22=-m[:,None]*B[:,5]  # psi = -M phi
def rhsb(co):
    """R(c)=3D_psi-4E A[p,p*]+2E A[p*,p*] as (Q,l,k): c'Qc + l'c + k, p* = grad psi for the coefficients co"""
    q1=co@g1;q2=co@g2;dv=co@(h11+h22)
    wg=W*(3+2*dv)
    Q=(g1*wg)@g1.T+(g2*wg)@g2.T
    l=-4*((g1*W)@q1+(g2*W)@q2)+2*((h11*W)@(q1**2)+2*(h12*W)@(q1*q2)+(h22*W)@(q2**2))
    return Q,l,2*(W*(q1**2+q2**2)).sum()
def solve(a6,rounds,lams=(1.2,1.5,2,3,5,8)):
    pst=[np.concatenate([[a6],np.zeros(n)])*f for f in (0,.5,1)]
    out=None
    for r in range(rounds+1):
        c=cp.Variable(n);e=cp.Variable();s=cp.Variable()
        d=e-(1+m6)*a6*F[0]-(F[hi].T*(1+m[hi]))@c
        cons=[d>=0]
        if zeros: cons.append(d[N-3:]==0)
        cons.append(4*e>=cp.sum_squares(cp.multiply(np.sqrt(L[hi]*(1+m[hi]**2)),c))+(1+m6**2)*42*a6**2)
        used=0
        for co in pst:
            Q,l,k0=rhsb(co)
            for lam in lams:
                M=np.diag((lam-1)*L-m**2*L)-lam*Q      # 4e + c'Mc - lam l'c - lam k0 <= lam s x6 m6^2
                q=M[np.ix_(hi,hi)];ev=np.linalg.eigvalsh(q)
                if ev.min()<1e-9: continue
                used+=1
                U=np.linalg.cholesky(q).T
                cons.append(4*e+cp.sum_squares(U@c)+(2*M[0,hi]*a6-lam*l[hi])@c+M[0,0]*a6**2-lam*l[0]*a6-lam*k0<=lam*s*m6**2*42*a6**2)
        pr=cp.Problem(cp.Minimize(s),cons)
        try: pr.solve(solver=cp.CLARABEL)
        except Exception as ex: print('   solver',str(ex)[:60]);break
        if c.value is None: print('a6=%.4f'%a6,'round',r,pr.status);break
        cc=np.concatenate([[a6],c.value]);x=L*cc**2;Dph=x.sum();Dps=(m**2*x).sum()
        p1=cc@g1;p2_=cc@g2
        EA=(W*((1+cc@h11)*p1**2+2*(cc@h12)*p1*p2_+(1+cc@h22)*p2_**2)).sum()
        out=(s.value,e.value,Dph/Dps,-(m*x).sum()/Dps,4*e.value/(Dps+Dph),2*EA/Dps,(3*Dps-Dph)/Dps,used)
        if r in (0,rounds) : print('a6=%.4f round %d s=%.3f e=%.5f D=%.3f r1=%.3f 4e/sum=%.3f 2EA=%.3f 3-D=%.3f cons %d'%((a6,r)+out),dict((int(k),round(float(v/a6),2)) for k,v in list(zip(ks,cc))[1:6]),flush=True)
        for f in (1,.7): pst.append(cc*f)
        if len(pst)>9: pst=pst[:3]+pst[-6:]
    return out
if __name__=='__main__':
    for a6 in [float(s) for s in sys.argv[5].split(',')]: solve(a6,rounds)
