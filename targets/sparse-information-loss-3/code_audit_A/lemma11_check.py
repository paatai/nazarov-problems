# Curated by Paata Ivanisvili
# Hostile audit A: independent check of Lemma 11, Steps 4-5 (n=2): sign and form of the identity
#   4 pi^2 Omega(v_k) = - sum_{l != k} (b_l - b_k) g_{kl},  g_{kl} = int M_l (phi.v_k)^{-2} > 0,
# for m = sum b_k M_k - mean, M_k = beta_k (xi.v_k)^{-2} / sum_l beta_l (xi.v_l)^{-2}.
# Omega is computed from m by Fourier series, where the factor of e^{il phi} is computed here from the Bochner formula for harmonics of degree l in the plane:
#   K = Omega(x/|x|)|x|^{-2}, Omega = e^{il phi}  has the multiplier (-i)^{|l|} 2 pi/|l| e^{il phi}   (transform with e^{-i x xi}).
import numpy as np
rng=np.random.default_rng(5); L=4096; ph=2*np.pi*(np.arange(L)+.5)/L; worst=0
for trial in range(20):
    r=rng.integers(2,6); a=np.sort(rng.uniform(0,np.pi,r)); be=rng.uniform(.2,3,r); b=rng.normal(size=r)+1j*rng.normal(size=r)
    if np.min(np.diff(np.concatenate([a,[a[0]+np.pi]])))<.25: continue
    c2=lambda t,k: np.cos(t-a[k])**2
    prod=lambda t: [be[k]*np.prod([c2(t,l) for l in range(r) if l!=k],axis=0) for k in range(r)]   # M_k without singularities
    P=np.array(prod(ph)); M=P/P.sum(0); m=(b[:,None]*M).sum(0); mh=np.fft.fft(m)/L; l=np.fft.fftfreq(L,1/L); mh=mh*np.exp(-1j*l*ph[0]); mh[0]=0
    fac=np.zeros(L,complex); nz=l!=0; fac[nz]=np.abs(l[nz])/(2*np.pi)*(1j)**(np.abs(l[nz]).astype(int)%4)
    for k in range(r):
        Om=(mh*fac*np.exp(1j*l*a[k])).sum()
        g=[]
        for j in range(r):
            if j==k: g.append(0); continue
            q=be[j]*np.prod([c2(ph,s) for s in range(r) if s not in (j,k)],axis=0)/P.sum(0) if r>2 else be[j]/P.sum(0)    # M_j/(phi.v_k)^2
            g.append(q.sum()*2*np.pi/L)
        rhs=-sum((b[j]-b[k])*g[j] for j in range(r) if j!=k)
        worst=max(worst,abs(4*np.pi**2*Om-rhs)/max(1,abs(rhs))); assert all(x>0 for j,x in enumerate(g) if j!=k)
print("largest relative error of the identity: %.2e; all g_{kl} > 0"%worst)
# Consequence used in the proof: if Omega(v_k)=0 for all k then all b_k are equal. Check that the matrix of the graph Laplacian has corank 1.
r=4; a=np.array([.1,.8,1.7,2.6]); be=np.ones(4); G=np.zeros((4,4))
P=np.array([be[k]*np.prod([np.cos(ph-a[l])**2 for l in range(4) if l!=k],axis=0) for k in range(4)])
for k in range(4):
    for j in range(4):
        if j!=k: G[k,j]=(be[j]*np.prod([np.cos(ph-a[s])**2 for s in range(4) if s not in (j,k)],axis=0)/P.sum(0)).sum()*2*np.pi/L
Lap=np.diag(G.sum(1))-G; print("singular values of the Laplacian:",np.round(np.linalg.svd(Lap)[1],4))
