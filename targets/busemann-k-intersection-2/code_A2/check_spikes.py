# Curated by Paata Ivanisvili
"""Local theorem in L^p, p=n/(n-k): R(f)=||Lambda_k f||_{n/k}/||f||_p for zonal f=1+h with h small in L^p but not in L^infty
(tall thin caps at the poles or thin bands).  Prediction: R<1, and (1-R)/D bounded below, D=int_{|h|<=1/2}h^2+int_{|h|>1/2}|h|^p."""
import numpy as np
from scipy.special import roots_jacobi, eval_gegenbauer
def P_all(n,J,t):
    lam=(n-2)/2; P=np.zeros((J,len(t))); a=np.ones(len(t)); b=2*lam*t; C=[a,b]
    for m in range(1,2*J): C.append((2*(m+lam)*t*C[m]-(m+2*lam-1)*C[m-1])/(m+1))
    g1=[1.0,2*lam]
    for m in range(1,2*J): g1.append((2*(m+lam)*g1[m]-(m+2*lam-1)*g1[m-1])/(m+1))
    for j in range(J): P[j]=C[2*j]/g1[2*j]
    return P
def main():
    for n,k in ((5,2),(7,3),(8,3)):
        J=500; t,w=roots_jacobi(4000,(n-3)/2,(n-3)/2); w=w/w.sum(); P=P_all(n,J,t); N=(P**2*w).sum(1)
        m=np.ones(J)
        for j in range(1,J): m[j]=-m[j-1]*(2*(j-1)+k)/(2*(j-1)+n-k)
        p,q=n/(n-k),n/k
        for (name,prof) in (('cap',lambda c0:np.abs(t)>c0),('band',lambda c0:np.abs(t)<c0)):
            for c0 in ((.99,.999,.9999) if name=='cap' else (.02,.005,.001)):
                for M in (3.,30.,300.):
                    h=M*prof(c0)*1.0; f=1+h
                    Lf=((P*(f*w)).sum(1)/N*m)@P
                    R=((np.abs(Lf)**q)@w)**(1/q)/((np.abs(f)**p)@w)**(1/p)
                    g=f/((f**p)@w)**(1/p)-1; D=((g**2)*(np.abs(g)<=.5))@w+((np.abs(g)**p)*(np.abs(g)>.5))@w
                    print('n=%d k=%d %4s c0=%.4f M=%5.0f |h|_p^p=%.2e  R=%.6f  (1-R)/D=%.3f'%(n,k,name,c0,M,(np.abs(h)**p)@w,R,(1-R)/max(D,1e-300)),flush=True)
main()
