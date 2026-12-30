# Curated by Paata Ivanisvili
# One Gaussian variable, H-valued polynomials psi of degree <= D:  S(D) = sup E cos(r y)|psi|^2 / || |psi|^2 ||_{L^{s/2}(gamma)}  (s > 2).
# Prediction for r -> infinity: S(D) ~ 0 for D < (s/2) r^2/4, of order one above.
# Bracket: lower bound from an explicit PSD Gram matrix, upper bound S <= lambda_max(E cos psi psi^T, E om psi psi^T) * ||om||_{(s/2)'} for every weight om > 0.
import numpy as np, scipy.linalg as sl
y=np.linspace(-32,32,12801); dy=y[1]-y[0]; g=np.exp(-y*y/2)/np.sqrt(2*np.pi)
def hermite_functions(D):
    P=[np.sqrt(g),y*np.sqrt(g)]
    for j in range(1,D): P.append((y*P[j]-np.sqrt(j)*P[j-1])/np.sqrt(j+1))
    P=np.array(P[:D+1]); err=abs(P @ P.T*dy-np.eye(D+1)).max(); assert err<1e-9,err; return P
def run(s,r,Ds,it=300):
    PP=hermite_functions(max(Ds)); q=s/2; qd=q/(q-1); out=[]; c=np.cos(r*y)
    for D in Ds:
        P=PP[:D+1]; M=(P*c) @ P.T*dy; om=np.ones_like(y); best=np.inf; G=np.zeros((D+1,D+1)); nq=lambda Wg:(np.sum((Wg/g)**q*g)*dy)**(1/q)      # Wg = |psi|^2 * density
        for i in range(it):
            B=(P*om) @ P.T*dy; lam,V=sl.eigh(M,B); best=min(best,lam[-1]*(np.sum(om**qd*g)*dy)**(1/qd)); v=V[:,-1]; u=v @ P; G+= (np.outer(v,v)/nq(u*u)-G)*2/(i+2)
            Wg=np.einsum('ij,ij->j',P,G @ P); om=(np.maximum(Wg,0)/g)**(q-1)+1e-6
        out.append((D,np.sum(c*Wg)*dy/nq(np.maximum(Wg,0)),best))
    return out
if __name__=="__main__":
    for r2 in (60.,120.):
        for s in (2.2,3.,4.):
            c=(s/2)*r2/4; Ds=[int(round(c*f)) for f in (.5,.7,.85,1.,1.15,1.4)]
            print("r^2=%g s=%.1f predicted threshold D=%.1f :"%(r2,s,c),"  ".join("D=%d:[%.3f,%.3f]"%t for t in run(s,np.sqrt(r2),Ds)),flush=True)
