# Curated by Paata Ivanisvili
# Two independent checks of the normal form of Q=2F.
# (i) Constant non-commuting plateau B_i=(-1)^i y, A_i=(I-y^2/4)^{1/2}-(-1)^i z/2: M=0 exactly and density of 2F = (1/8) tr(psi* psi)^3 + O(8), psi=y+iz,
#     tr(psi* psi)^3 = tr S^3+3 tr S C C^T, C=[y,z]  (hand computation of the auditor; so >= (1/8) tr S^3).
# (ii) m=1, B_i=(-1)^i y(i)+c(i), A_i=1+a(i)-(-1)^i z(i)/2, psi=y+iz=e f(e i), smooth parts a, c optimized (c=0 leaves the extra term int y'^2 z^2 in M;
#     by hand c=-z y'/4 removes it): 2F/e^5 -> int |f''|^2+(1/4)(|f|^2)'^2+(3/2)|f|^2|f'|^2+(1/8)|f|^6,
#     which is 4 E_5(q), f=2q, E_5=int |q''|^2+6|q|^2|q'|^2+(|q|^2)'^2+2|q|^6, the fifth integral of defocusing NLS.
import numpy as np, jax, jax.numpy as jnp
from aud2_ratio import MSF
from scipy.optimize import minimize
from aud_blocks import sqrtm_sym
rng=np.random.default_rng(11)
for m in (2,3):
    y,z=[(lambda Q:(Q+Q.T)/2)(rng.normal(size=(m,m))) for _ in range(2)]
    for a in (.1,.05,.025):
        Y,Zm=a*y,a*z; c=sqrtm_sym(np.eye(m)-Y@Y/4); vals=[]
        for n in (60,120):                       # difference of two lengths removes the ends
            e=(-1.)**np.arange(n)[:,None,None] if False else ((-1.)**np.arange(n))[:,None,None]; M,Sg,F=[float(v) for v in MSF(jnp.asarray(c-e*Zm/2),jnp.asarray(e*Y))]; vals.append((M,Sg,F))
        d=(np.array(vals[1])-np.array(vals[0]))/60; psi=Y+1j*Zm; P=psi.conj().T@psi; S=Y@Y+Zm@Zm
        print(f"m={m} amplitude {a}: density M {d[0]:.1e}; 2F/((1/8)tr(psi*psi)^3) = {2*d[2]/(np.trace(P@P@P).real/8):.5f};  2F/((1/8)tr S^3) = {2*d[2]/(np.trace(S@S@S)/8):.4f}")
f=lambda t:(np.exp(-t**2/2)*(1.3+.7j*t)*np.exp(.8j*t)*1.6)
t=np.linspace(-9,9,20001); h=t[1]-t[0]; ff=f(t); d1=np.gradient(ff,h); d2=np.gradient(d1,h); r=abs(ff)**2
E=np.trapezoid(abs(d2)**2+.25*np.gradient(r,h)**2+1.5*r*abs(d1)**2+r**3/8,t)
for e in (.1,.05,.025):
    n=int(18/e)//2*2; i=np.arange(n); x=(i-n/2)*e; g=e*f(x); sg=(-1.)**i; K=40; bas=np.array([np.cos(np.pi*k*(i+.5)/n) for k in range(K)])
    yy,zz=g.real,(e*f(x+e/2)).imag
    def obj(c,on=1.):
        al=-(jnp.asarray(yy)**2)/8+e**2*(c[:K]@bas); bb=on*e**3*(c[K:]@bas); A=1+al-sg*jnp.asarray(zz)/2; return 2*MSF(A[:,None,None],(jnp.asarray(sg*yy)+bb)[:,None,None])[2]/e**5
    res=[]
    for on in (0.,1.):
        vg=jax.jit(jax.value_and_grad(lambda c:obj(c,on))); r_=minimize(lambda c:tuple(np.asarray(q,dtype=float) for q in vg(c)),np.zeros(2*K),jac=True,method='L-BFGS-B',options=dict(maxiter=3000,maxfun=6000,maxcor=40,ftol=1e-15,gtol=1e-12)); res.append(r_.fun)
    ex=np.trapezoid(np.gradient(ff.real,h)**2*ff.imag**2,t)
    print(f"continuum limit e={e}: 2F/e^5 / integral = {res[1]/E:.5f}   (with c=0: {res[0]/E:.5f}; predicted for c=0: {1+ex/E:.5f})")
