# Curated by Paata Ivanisvili
# Paper audit v3_1: spectrum of the linearization at Theta_e = -(5/4) sin(ax) sin(y), a = 3/4, in the symmetry class K, against the
# bound 0.179a of Lemma 5.2 (evidence only).  Linear equation: th_t = -(u_e.grad th + u'.grad Theta_e), u_e = -grad^perp e, u' = grad^perp Lambda^{-1} th.
import numpy as np, sys
a=0.75; lam=1.25
def run(J,K):                                     # x-frequencies j*a, 0<=j<=J; y-frequencies n/2, 1<=n<=2K
    basis=[('s',j,n) for j in range(1,J+1) for n in range(2,2*K+1,2)]+[('c',j,n) for j in range(0,J+1) for n in range(1,2*K+1,2)]
    ix={b:i for i,b in enumerate(basis)}; M=np.zeros((len(basis),)*2)
    # exact products by complex exponentials: f = sum c(p,q) exp(i(p a x + q y/2))
    def expo(b):
        t,j,n=b; d={}
        for sx in (1,-1):
            for sy in (1,-1):
                cx=(1/(2j) if sx>0 else -1/(2j)) if t=='s' else 0.5
                if False: pass
                cx=(0.5/1j*sx) if t=='s' else 0.5
                cy=0.5/1j*sy; key=(sx*j,sy*n); d[key]=d.get(key,0)+cx*cy
        return d
    e=expo(('s',1,2))
    for b in basis:
        d=expo(b); r=np.hypot(b[1]*a,b[2]/2); L=1-lam/r
        out={}
        # th_t = J(e,L th):  -(u_e.grad th) = J(e,th) and -(u'.grad Theta_e) = -lam*J(e,Lambda^{-1}th)
        for (p1,q1),c1 in e.items():
            for (p2,q2),c2 in d.items():
                jac=(1j*p1*a)*(1j*q2/2)-(1j*q1/2)*(1j*p2*a); k=(p1+p2,q1+q2); out[k]=out.get(k,0)+L*c1*c2*jac
        for t in basis:
            pass
        done=set()
        for (p,q),c in out.items():
            j,n=abs(p),abs(q); t='s' if n%2==0 else 'c'; key=(t,j,n)
            if key in done or key not in ix: continue
            done.add(key); te=expo(key); k0=(j,n); M[ix[key],ix[b]]+=(out.get(k0,0)/te[k0]).real
    w=np.linalg.eigvals(M); return w.real.max()/a,len(basis),M,ix
for J,K in ((8,8),(12,12),(16,16),(20,20),(24,24)):
    g,n,M,ix=run(J,K); print('modes %4d (J=%d,K=%d): largest growth rate / a = %.4f   (bound of Lemma 5.2: 0.179)'%(n,J,K,g))
# consistency with the ODE of the paper: rows of S1=('c',0,1), N1=('c',1,1)
nu=5/np.sqrt(13)-1; lN=1-np.sqrt(5)/3; l1=1-np.sqrt(10)/4; l3=1-5*np.sqrt(2)/12
r=lambda t,b:M[ix[t],ix[b]]/a; S1,N1,S3,N3,C1,C3=('c',0,1),('c',1,1),('c',0,3),('c',1,3),('c',2,1),('c',2,3)
print("alpha_1' :",[round(r(S1,b),6) for b in (N1,N3)],' paper',[round(nu/8,6),round(-lN/8,6)])
print("beta_1'  :",[round(r(N1,b),6) for b in (S3,S1,C3,C1)],' paper',[round(-1/8,6),round(-3/8,6),round(l3/8,6),round(-3*l1/8,6)])
