# Curated by Paata Ivanisvili
# maximum condition for "all coordinate j-planes of R^k": per coordinate (u,al)=(e^{-z^2/2t},P_t1_I(z)) lies in {u<=1, al<=S(t), al<=G(t)+K(t)(1-u)}; Theta_1 is affine in every pair (u_i,al_i)
# => sup_z Theta_1(z,t) <= max_m Phi_m(t), m coordinates at the vertex (u*,S), k-m at (1,G).   float exploration
from overlap_float import *
def SKG(a,b,t,nz=4001):
    r=sqrt(t); z=np.linspace(1e-3,b+8*r,nz); P=Pd((a-z)/r,(b-z)/r)+Pd((a+z)/r,(b+z)/r); G=2*Pd(a/r,b/r); u=np.exp(-z*z/2/t); return max(P.max(),G),max(0,((P-G)/(1-u)).max()),G
def Phi(j,k,th,S,K,G):
    us=1-(S-G)/K if S>G+1e-15 else 1.; us=max(us,0); return [th*sum(comb(m,l)*comb(k-m,j-l)*S**l*us**(m-l)*G**(j-l) for l in range(max(0,j-k+m),min(m,j)+1)) for m in range(k+1)]
if __name__=="__main__":
    for j,k in ((2,3),(4,5)):
        q=brentq(lambda q:comb(k,j)*par(q)[2]**j-1,1.5,30); a,b,g0=par(q); print((j,k),'a=%.5f b=%.5f g0=%.5f'%(a,b,g0)); w=0
        for t in (1e-4,.003,.01,.02,.04,.07,.1,.15,.2,.25,.3,.35,.4,.5,.6,.7,.8,.9,.95,.98,.99,.999,1.):
            S,K,G=SKG(a,b,t); F=Phi(j,k,1.,S,K,G); print('t=%.4f S=%.4f K=%.4f G=%.4f'%(t,S,K,G),'Phi_m:',np.round(F,4),'max %.5f'%max(F))
        T=np.exp(np.linspace(log(1e-5),0,3000)); M=[max(Phi(j,k,1.,*SKG(a,b,t))) for t in T]; i=int(np.argmax(M)); print('sup over t<=1: %.6f at t=%.4f; sup over t<=.97: %.6f'%(max(M),T[i],max(m for m,t in zip(M,T) if t<=.97)))
