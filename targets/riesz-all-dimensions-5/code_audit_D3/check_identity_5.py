# Curated by Paata Ivanisvili
# numerical check of the two identities behind Sections 2 and 5 of n050 D3 (n=2, d=3) on a thickened curve (radius delta, line density 1), which is NOT reflectionless:
# for a finite measure (1/2)int int K(y-z).(X(y)-X(z)) = int X.g, g = R nu, so the formulas must hold with the extra term int X.g.
# (I) Lemma 2.1:  t J'(t) = (n-1) t^(1-n) int beta^2 delta_rho - 2(n-1) t^(1-n) int X.g + O(1), X = psi(|y-x|/t)(y-x).
# (II) (5.2),(5.3): (1/2) int w D^2Phi:tau_rho = int (w grad Phi - Phi e).g + O(M+rho); and D^2Phi:tau_rho = p_rho(kappa_2rho-kappa_rho)/(n-1) - omega delta_rho.
# The error must stay bounded while the energy density A ~ 2 log(rho/delta) grows.
import numpy as np
def sm(x):   # smooth step: 0 for x<=0, 1 for x>=1
    f=lambda t: np.where(t>0,np.exp(-1/np.maximum(t,1e-12)),0.); return f(x)/(f(x)+f(1-x))
kap=lambda q: 1-sm(2*q-1)
G=np.linspace(0,2,200001); lam=np.exp(-.25*0)*sm((G-.25)/.3)*(1-sm((G-.6)/.4)); lam=np.where((G>.25)&(G<1),lam,0)     # beta^2 on (1/4,1), not normalized
dl=np.gradient(G); cum=np.concatenate([[0],np.cumsum((lam[1:]/G[1:])*dl[1:])]); psi=(cum[-1]-cum)/cum[-1]; bet2=lam/cum[-1]
def run(delta,rho=.5,eta=.15):
    ds=delta/2; s=np.arange(-3,3,ds)+ds/2; m=6; th=2*np.pi*np.arange(m)/m; S,T=np.meshgrid(s,th,indexing='ij'); S=S.ravel(); T=T.ravel()
    Y=np.stack([S,eta*np.sin(2*S)+delta*np.cos(T),eta*np.cos(1.3*S)+delta*np.sin(T)],1); w0=ds/m; i0=np.argmin(abs(S-.1)+abs(T)); x=Y[i0]; q=np.linalg.norm(Y-x,axis=1)
    I=np.where(q<2*rho+1e-9)[0]; tau=np.zeros((len(I),3,3)); g=np.zeros((len(I),3))
    for a in range(0,len(I),400):
        J=I[a:a+400]; D=Y[J][:,None,:]-Y[None,:,:]; r=np.sqrt((D**2).sum(2)); r[r==0]=np.inf; g[a:a+400]=(D/r[:,:,None]**3).sum(1)*w0; k=np.where(r<=rho,r**-3,0); tau[a:a+400]=np.einsum('abi,abj,ab->aij',D,D,k)*w0
    y=Y[I]-x; qq=q[I]; p=np.trace(tau,axis1=1,axis2=2); yh=y/np.maximum(qq,1e-12)[:,None]; yy=np.einsum('ai,aij,aj->a',yh,tau,yh); dlt=p-yy
    # (I)
    def Jf(t): return (1/t)*(np.interp(qq/t,G,psi)*p).sum()*w0
    t=1.3*rho; h=1e-3*t; lhs=t*(Jf(t+h)-Jf(t-h))/(2*h); X=np.interp(qq/t,G,psi)[:,None]*y; rhs=(1/t)*(np.interp(qq/t,G,bet2)*dlt).sum()*w0-2*(1/t)*((X*g).sum(1)).sum()*w0; e1=lhs-rhs
    # (II)
    Q=np.linspace(0,2*rho,40001); kk=lambda r,qv: kap(qv/r)/r; dQ=Q[1]; f=kk(2*rho,Q)-kk(rho,Q); Pp=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)*dQ]); Ps=np.concatenate([[0],np.cumsum((Pp[1:]+Pp[:-1])/2)*dQ]); Ps-=Ps[-1]
    P1=np.interp(qq,Q,Pp); P0=np.interp(qq,Q,Ps); P2=np.interp(qq,Q,f); c=f[0]; P1q=np.where(qq>1e-9,P1/np.maximum(qq,1e-9),c); om=P2-P1q; out=[]
    for e in (np.array([0,1.,0]),np.array([1.,0,0])):
        w=y @ e; M=abs((Y-x)[q<8*rho] @ e).max(); H=P2[:,None,None]*np.einsum('ai,aj->aij',yh,yh)+P1q[:,None,None]*(np.eye(3)-np.einsum('ai,aj->aij',yh,yh)); Ht=np.einsum('aij,aij->a',H,tau)
        XX=(w*P1)[:,None]*yh-P0[:,None]*e; err=.5*(w*Ht).sum()*w0-((XX*g).sum(1)).sum()*w0; alg=abs(Ht-(p*f_(qq,rho)-om*dlt)).max(); out.append((err/(M+rho),alg,(abs(w)*p*abs(f_(qq,rho))).sum()*w0/(M+rho)))
    return np.median(p),e1,lhs,out
f_=lambda qv,r: kap(qv/(2*r))/(2*r)-kap(qv/r)/r
print('delta, typical p (~A); (I): error, tJ\'; (II) for e normal / tangential: error/(M+rho), algebraic identity, size of int|w|p|kappa_2rho-kappa_rho|/(M+rho)')
for dd in (1/8,1/16,1/32,1/64,1/128):
    A,e1,l,o=run(dd); print('  1/%-4d %.2f;  (I) %+.3f  %+.3f;  (II) %+.4f %.1e %.3f  /  %+.4f %.1e %.3f'%(round(1/dd),A,e1,l,o[0][0],o[0][1],o[0][2],o[1][0],o[1][1],o[1][2]))
