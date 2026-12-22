# Curated by Paata Ivanisvili
# Hostile audit A, evidence only: Lemmas 22, 23, 24 of constructor_A4.md in finite dimension (n Taylor coefficients).
# nu ~ exp(-|zeta|^2 - beta int_D psi_eps(F^) dA), D=D(0,rho).  Weighted samples from the Gaussian law.
# Lemma 22: Var_nu f <= E_nu S, S = a^* A^{-1} a, a_j = df/dzeta_j, A_jk = delta_jk + beta int_D rho_eps e^_j conj(e^_k) dA.
# Lemma 23(a): S <= (2 beta)^{-1} int |psi|^2 dm, w = -dbar psi, dm = 2 rho_eps |D F^|^2 dA = (Lap psi_eps(F^)/2 + theta_eps) dA.
import numpy as np, math
rng=np.random.default_rng(2212)
# exact cases, V=|zeta|^2, n=1: x=|zeta|^2 is exponential; f=x^m: Var = (2m)!-(m!)^2, E S = m^2 (2m-1)!
for m in (1,2,3): print(f'V=|z|^2, f=|z|^{2*m}: Var={math.factorial(2*m)-math.factorial(m)**2}  E S={m*m*math.factorial(2*m-1)}')
n=12; dx=.16; g=(np.arange(-20,20)+.5)*dx; X,Y=np.meshgrid(g,g); z=(X+1j*Y).ravel(); R=2.6; z=z[np.abs(z)<R+.4]; da=dx*dx
E=np.array([z**k/math.sqrt(math.factorial(k)) for k in range(n)])*np.exp(-np.abs(z)**2/2)
dE=np.array([(k*z**(k-1) if k else 0*z)/math.sqrt(math.factorial(k)) for k in range(n)])*np.exp(-np.abs(z)**2/2)-np.conj(z)*E   # D F^ = (F'-conj(z)F)e^{-|z|^2/2}
x=np.abs(z); r1,r2=1.2,2.4
bump=lambda r: (4/(np.pi*r*r))*np.clip(1-x*x/r/r,0,None)**3; w=bump(r1)-bump(r2); w-=0*w
M=np.clip(1-x*x/r2**2,0,None)**4-np.clip(1-x*x/r1**2,0,None)**4; psi2=(M/(np.pi*x))**2
def run(beta,eps,rho,T=60000,B=3000):
    D=(x<rho)*da; acc=[]
    for _ in range(T//B):
        ze=(rng.standard_normal((B,n))+1j*rng.standard_normal((B,n)))/math.sqrt(2); F=ze@E; a2=np.abs(F)**2+eps**2; L=.5*np.log(a2)
        W=np.exp(-beta*(L@D)); rh=eps**2/(2*a2*a2); G=np.conj(F)/a2
        f1=(L*w).sum(1)*da; a=.5*(G*w)@E.T*da; A=np.eye(n)+beta*np.einsum('bz,jz,kz->bjk',rh*D,E,np.conj(E),optimize=True)
        S1=np.einsum('bj,bj->b',np.conj(a),np.linalg.solve(A,a[...,None])[...,0]).real; m=2*rh*np.abs(ze@dE)**2; up=(m*psi2).sum(1)*da/(2*beta)
        N=(np.abs(F)**2*(x<R)).sum(1)*da/np.pi; f2=np.log1p(N); b=np.conj(((F*(x<R))@np.conj(E).T)*da/np.pi)/(1+N)[:,None]; S2=np.einsum('bj,bj->b',np.conj(b),np.linalg.solve(A,b[...,None])[...,0]).real
        acc.append(np.stack([W,W*f1,W*f1**2,W*S1,W*up,W*f2,W*f2**2,W*S2,W*(np.abs(F[:,np.argmin(x)])**2),W*L[:,np.argmin(x)],W*W]))
    q=np.concatenate(acc,1); s=q.mean(1); s,ess=s[:10]/s[0],s[0]**2/s[10]
    print(f'beta={beta} eps={eps} rho={rho} (effective share of the sample {ess:.2f}): f=int w psi: Var={s[2]-s[1]**2:.4f} <= E S={s[3]:.4f} <= {s[4]:.4f};  f=log(1+N): Var={s[6]-s[5]**2:.4f} <= E S={s[7]:.4f};  E|F^(0)|^2={s[8]:.4f}  E psi_eps(F^(0))={s[9]:.4f}',flush=True)
for beta,eps in ((.32,.3),(.45,.3),(.45,.1),(.6,.1)):
    for rho in ((2.41,2.8) if beta==.45 and eps==.3 else (2.41,)): run(beta,eps,rho)
for rho in (.6,1.2,1.8,2.4): run(.5,.1,rho,30000)      # Lemma 24(i),(ii): the last two columns must decrease in rho
