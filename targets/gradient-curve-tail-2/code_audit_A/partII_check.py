# Curated by Paata Ivanisvili
# Hostile audit C of N064 (second proof of the exponent 3/2): numerical tests (evidence only).
#  (1) Lemma 6: Lebesgue measure of U({|grad U|<=delta} in D0) <= 126 rho delta, for discs D0 on which F=(f'/f)' is nearly constant
#  (2) (10.1): smallest eigenvalue of the covariance matrix of (zeta_l^{(x_i)}), l<k_i, at the minimal allowed distances (must be >= 3/4)
#  (3) constants of Lemma 8: v <= 2.71 on E, v >= 0.57 on D(0,1/2)
#  (4) constant of the Blaschke factor, q0=3e
import numpy as np, math
rng=np.random.default_rng(23); worst=0; cnt=0
for it in range(4000):
    n=rng.integers(1,12); a=6*(rng.uniform(-1,1,n)+1j*rng.uniform(-1,1,n)); al=rng.normal()+1j*rng.normal(); be=rng.normal()+1j*rng.normal()
    z0=rng.uniform(-1,1)+1j*rng.uniform(-1,1); r=10**rng.uniform(-2.5,0)
    if np.abs(z0-a).min()<=1.5*r: continue
    t=np.linspace(-1,1,161); X,Y=np.meshgrid(t,t); ins=X**2+Y**2<1; z=(z0+r*(X+1j*Y))[ins]
    d=z[:,None]-a[None,:]; F=-(1/d**2).sum(1)+al; F0=-(1/(z0-a)**2).sum()+al
    if np.abs(F-F0).max()>0.25*(1+abs(F0)): continue
    g=np.conj((1/d).sum(1)+al*z+be)-z; U=np.log(np.abs(d)).sum(1)+(al*z*z/2+be*z).real-0.5*np.abs(z)**2; ga=np.abs(g)
    for q in (0.02,0.1,0.5,1):
        de=np.quantile(ga,q); u=np.sort(U[ga<=de])
        if len(u)<5: continue
        # measure of U(W): union of values, gaps larger than the grid oscillation are removed
        step=2*de*(2*r/160)*1.5; m=np.minimum(np.diff(u),step).sum(); worst=max(worst,m/(126*r*de)); cnt+=1
print("(1) cases",cnt,"max |U(W)|/(126 rho delta) = %.4f"%worst)
def cov(x,k):
    idx=[(i,l) for i in range(len(x)) for l in range(k[i])]; M=np.eye(len(idx),dtype=complex)
    for p,(i,l) in enumerate(idx):
        for q,(j,m) in enumerate(idx):
            if i==j: continue
            d=x[i]-x[j]; s=0
            # coefficient of z^l wbar^m in exp(z wbar - z dbar + wbar d), times sqrt(l! m!) e^{-|d|^2/2}
            for e in range(min(l,m)+1): s+=(-np.conj(d))**(l-e)*d**(m-e)/(math.factorial(e)*math.factorial(l-e)*math.factorial(m-e))
            M[p,q]=s*math.sqrt(math.factorial(l)*math.factorial(m))*math.exp(-abs(d)**2/2)
    return M
for k in ([1,1,1],[4,4],[9,1]):
    x=[0]; 
    for i in range(1,len(k)): x.append(x[-1]+12*(math.sqrt(k[i])+math.sqrt(k[i-1])))
    print("(2)",k,"smallest eigenvalue %.6f"%np.linalg.eigvalsh(cov(x,k)).min())
print("(2') the same at one quarter of the distance, k=[4,4]: %.4f"%np.linalg.eigvalsh(cov([0,12],[4,4])).min())
# (3) E = segment [1,3], equilibrium measure = arcsine law
th=(np.arange(4000)+0.5)/4000*np.pi; e=2+np.cos(th); G=lambda z:np.log(np.abs(36-z*e)/(6*np.abs(z-e))).mean()
print("(3) segment [1,3]: v on E about %.3f (<=2.71), min of v on D(0,1/2) = %.3f (>=0.57)"%(max(G(x+1e-9j) for x in np.linspace(1.01,2.99,37)),min(G(0.5*np.exp(1j*t)) for t in np.linspace(0,2*np.pi,73))))
q=3*math.e; print("(4) 2q/(q^2-1) = %.4f <= 1/e = %.4f, q^2 = %.3f <= 67"%(2*q/(q*q-1),1/math.e,q*q))
