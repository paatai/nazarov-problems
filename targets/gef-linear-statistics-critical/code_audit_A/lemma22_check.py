# Curated by Paata Ivanisvili
# Hostile audit A, evidence only: formulas (3.1), (3.2) and Lemmas 22, 23, 24 of constructor_A4.md in finite dimension (n Taylor coefficients).
# nu ~ exp(-|zeta|^2 - beta int_D psi_eps(F^) dA), D=D(0,rho).  Importance sampling from a Gaussian law fitted to nu in two steps; errors from 20 batches.
# Lemma 22: Var_nu f <= E_nu S, S = a^* A^{-1} a, a_j = df/dzeta_j, A_jk = delta_jk + beta int_D rho_eps e^_j conj(e^_k) dA.
# Lemma 23(a): S <= (2 beta)^{-1} int |psi|^2 dm, w = -dbar psi, dm = 2 rho_eps |D F^|^2 dA = (Lap psi_eps(F^)/2 + theta_eps) dA.
import numpy as np, math
rng=np.random.default_rng(2212)
# (3.1) by finite differences at random points for random polynomials F, v of degree 7
worst=[0,0]
for _ in range(200):
    c=(rng.standard_normal(8)+1j*rng.standard_normal(8)); d=(rng.standard_normal(8)+1j*rng.standard_normal(8)); fk=np.array([math.sqrt(math.factorial(k)) for k in range(8)])
    f=lambda z: np.polyval((c/fk)[::-1],z); fp=lambda z: np.polyval(np.polyder((c/fk)[::-1]),z); v=lambda z: np.polyval((d/fk)[::-1],z); e2=rng.uniform(.1,1)**2
    h=lambda z: f(z)*np.exp(-abs(z)**2/2); vh=lambda z: v(z)*np.exp(-abs(z)**2/2); r=lambda z: np.conj(h(z))*vh(z)/(abs(h(z))**2+e2); L=lambda z: .5*np.log(abs(h(z))**2+e2)
    z0=1.5*(rng.uniform(-1,1)+1j*rng.uniform(-1,1)); s=1e-4; dbar=.5*((r(z0+s)-r(z0-s))/(2*s)+1j*(r(z0+1j*s)-r(z0-1j*s))/(2*s)); lap=(L(z0+s)+L(z0-s)+L(z0+1j*s)+L(z0-1j*s)-4*L(z0))/s**2
    ro=e2/(2*(abs(h(z0))**2+e2)**2); D=(fp(z0)-np.conj(z0)*f(z0))*np.exp(-abs(z0)**2/2); th=abs(h(z0))**2/(abs(h(z0))**2+e2)
    worst=[max(worst[0],abs(dbar-2*ro*vh(z0)*np.conj(D))/(1+abs(dbar))),max(worst[1],abs(.5*lap+th-2*ro*abs(D)**2)/(1+abs(lap)))]
print('(3.1) largest relative errors of the two identities: %.1e %.1e'%tuple(worst))
# exact cases, V=|zeta|^2, n=1: x=|zeta|^2 is exponential; f=x^m: Var = (2m)!-(m!)^2, E S = m^2 (2m-1)!
for m in (1,2,3): print(f'V=|z|^2, f=|z|^{2*m}: Var={math.factorial(2*m)-math.factorial(m)**2}  E S={m*m*math.factorial(2*m-1)}')
n=12; dx=.16; g=(np.arange(-20,20)+.5)*dx; X,Y=np.meshgrid(g,g); z=(X+1j*Y).ravel(); R=2.6; z=z[np.abs(z)<R+.4]; da=dx*dx
E=np.array([z**k/math.sqrt(math.factorial(k)) for k in range(n)])*np.exp(-np.abs(z)**2/2)
dE=np.array([(k*z**(k-1) if k else 0*z)/math.sqrt(math.factorial(k)) for k in range(n)])*np.exp(-np.abs(z)**2/2)-np.conj(z)*E   # D F^ = (F'-conj(z)F)e^{-|z|^2/2}
x=np.abs(z); r1,r2=1.2,2.4; c0=np.argmin(x)
bump=lambda r: (4/(np.pi*r*r))*np.clip(1-x*x/r/r,0,None)**3; w=bump(r1)-bump(r2)
M=np.clip(1-x*x/r2**2,0,None)**4-np.clip(1-x*x/r1**2,0,None)**4; psi2=(M/(np.pi*x))**2
def run(beta,eps,rho,T=80000,nb=20):
    D=(x<rho)*da; var=np.ones(n)
    def draw(B):
        ze=(rng.standard_normal((B,n))+1j*rng.standard_normal((B,n)))/math.sqrt(2)*np.sqrt(var); F=ze@E; a2=np.abs(F)**2+eps**2; L=.5*np.log(a2)
        return ze,F,a2,L,-beta*(L@D)+(np.abs(ze)**2*(1/var-1)).sum(1)
    for _ in range(2):
        q=[draw(4000) for _ in range(3)]; l=np.concatenate([t[4] for t in q]); p=np.exp(l-l.max()); p/=p.sum(); var=1.08*(p[:,None]*np.concatenate([np.abs(t[0])**2 for t in q])).sum(0)
    acc=[]; l0=None
    for _ in range(nb):
        out=np.zeros(9); s0=s2=0
        for _ in range(2):
            ze,F,a2,L,l=draw(T//nb//2); l0=l.max() if l0 is None else l0; W=np.exp(l-l0)
            rh=eps**2/(2*a2*a2); G=np.conj(F)/a2; f1=(L*w).sum(1)*da; a=.5*(G*w)@E.T*da; A=np.eye(n)+beta*np.einsum('bz,jz,kz->bjk',rh*D,E,np.conj(E),optimize=True)
            S1=np.einsum('bj,bj->b',np.conj(a),np.linalg.solve(A,a[...,None])[...,0]).real; m=2*rh*np.abs(ze@dE)**2; up=(m*psi2).sum(1)*da/(2*beta)
            N=(np.abs(F)**2*(x<R)).sum(1)*da/np.pi; f2=np.log1p(N); b=np.conj(((F*(x<R))@np.conj(E).T)*da/np.pi)/(1+N)[:,None]; S2=np.einsum('bj,bj->b',np.conj(b),np.linalg.solve(A,b[...,None])[...,0]).real
            out+=np.array([(W*t).sum() for t in (f1,f1**2,S1,up,f2,f2**2,S2,np.abs(F[:,c0])**2,L[:,c0])]); s0+=W.sum(); s2+=(W*W).sum()
        acc.append(np.concatenate([[s0,s2],out]))
    acc=np.array(acc); full=acc.sum(0); est=lambda t: np.array([t[3]/t[0]-(t[2]/t[0])**2,t[4]/t[0],t[5]/t[0],t[7]/t[0]-(t[6]/t[0])**2,t[8]/t[0],t[9]/t[0],t[10]/t[0]])
    e=est(full); jk=np.array([est(full-t) for t in acc]); er=np.sqrt((nb-1)/nb*((jk-jk.mean(0))**2).sum(0)); u=lambda i: f'{e[i]:.4f}({er[i]:.4f})'
    print(f'beta={beta} eps={eps} rho={rho} [effective share {full[0]**2/full[1]/T:.2f}]  f=int w psi: Var {u(0)} <= E S {u(1)} <= {u(2)};  f=log(1+N): Var {u(3)} <= E S {u(4)};  E|F^(0)|^2 {u(5)}  E psi_eps(F^(0)) {u(6)}',flush=True)
for beta,eps in ((.32,.3),(.45,.3),(.45,.1),(.6,.1)): run(beta,eps,2.41)
for rho in (.6,1.2,1.8,2.4,2.9): run(.5,.1,rho,40000)      # Lemma 24(i),(ii): the last two columns must decrease in rho
