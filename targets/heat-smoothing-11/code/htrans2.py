# Curated by Paata Ivanisvili
# Converse transfer p>2 -> q=p'<2: f in Spec[d,oo), a=||Nf||_p/||f||_p, h least majorant of |f|^p with (N+a)h>=0, u=f/h, new chain h^{-1}(N+a)h, measure h^2 pi.
# Claim: E h=<(1+p)E|f|^p and E_{h^2pi} u_q N^u <= 2a(1+p)^{2-q} E_{h^2pi}|u|^q
import numpy as np
exec(open('htrans.py').read().split("worst=0")[0])
worst=0
for trial in range(4000):
    n=rng.integers(4,16); p=rng.choice([2.5,3,4,6,10.]); q=p/(p-1)
    w=np.exp(rng.normal(size=(n,n))*rng.uniform(.3,3))*(rng.random((n,n))<rng.uniform(.3,1)); w=np.triu(w,1); w+=np.diag(np.exp(rng.normal(size=n-1)),1); w=w+w.T
    pi=np.exp(rng.normal(size=n)*rng.uniform(.3,3)); pi/=pi.sum(); N=(np.diag(w.sum(1))-w)/pi[:,None]
    s=np.sqrt(pi); ev,U=np.linalg.eigh((s[:,None]*N/s[None,:]+(s[:,None]*N/s[None,:]).T)/2); k=rng.integers(1,n)
    f=U[:,k:] @ (rng.normal(size=n-k)*np.exp(-rng.uniform(0,3)*np.arange(n-k)))/s
    a=(pi @ np.abs(N @ f)**p)**(1/p)/(pi @ np.abs(f)**p)**(1/p); A=N+a*np.eye(n); phi=np.abs(f)**p; h=lcp(A,phi)
    assert pi @ h<=(1+p)*(pi @ phi)*(1+1e-9)
    Nh=A*h[None,:]/h[:,None]; ph=h*h*pi; u=f/h
    R=(ph @ (np.sign(u)*np.abs(u)**(q-1)*(Nh @ u)))/(ph @ np.abs(u)**q); b=2*a*(1+p)**(2-q); worst=max(worst,R/b); assert R<=b*(1+1e-6)
print('converse: 4000 random chains ok, max ratio/bound',round(worst,4))
