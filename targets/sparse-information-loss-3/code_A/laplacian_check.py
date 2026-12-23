# Curated by Paata Ivanisvili
# Sanity check (evidence only) for the plane (rigidity lemma, last step).
# nu = sum_k beta_k rho d rho on lines with directions v_k; m = sum_l b_l M_l, M_l = beta_l (xi.v_l)^-2 / sum_k beta_k (xi.v_k)^-2.
# Claim: Omega(v_k) = -(1/4 pi^2) * sum_{l != k} g_{kl} (b_l - b_k) with g_{kl} = int M_l (phi.v_k)^-2 dphi > 0.
# Omega is computed independently from the Fourier series: coefficient of e^{i l phi} in Omega = m_l |l| i^{|l|} / (2 pi).
import numpy as np
rng=np.random.default_rng(1)
n=4096; phi=2*np.pi*(np.arange(n)+0.5)/n
def om_at(mvals,theta):
    c=np.fft.fft(mvals)/n; l=np.fft.fftfreq(n,1/n).astype(int)
    c=c*np.exp(-1j*l*phi[0])
    L=np.abs(l); fac=L*(1j**(L%4))/(2*np.pi)
    keep=L<n//3
    return np.sum((c*fac*np.exp(1j*l*theta))[keep])
worst=0; mingap=9e9
for trial in range(200):
    r=rng.integers(2,6); th=np.sort(rng.uniform(0,np.pi,r))
    if np.min(np.diff(np.concatenate([th,[th[0]+np.pi]])))<0.25: continue
    beta=rng.uniform(0.3,3,r); b=rng.normal(size=r)
    c2=np.array([np.cos(phi-t)**2 for t in th])
    prod=np.array([beta[k]*np.prod(np.delete(c2,k,0),axis=0) for k in range(r)]); M=prod/prod.sum(0)
    m=(b[:,None]*M).sum(0)
    G=np.array([[np.sum(M[l]/c2[k])*2*np.pi/n if l!=k else 0 for l in range(r)] for k in range(r)])
    mingap=min(mingap,G[~np.eye(r,dtype=bool)].min())
    for k in range(r):
        lhs=om_at(m,th[k]); rhs=-(1/(4*np.pi**2))*sum(G[k,l]*(b[l]-b[k]) for l in range(r) if l!=k)
        worst=max(worst,abs(lhs-rhs)/(1+abs(rhs)))
print('largest relative error of the identity:',worst,'  smallest off-diagonal g:',mingap)
