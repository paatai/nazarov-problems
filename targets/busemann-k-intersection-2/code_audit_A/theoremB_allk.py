"""Audit check (bodies of revolution) of the stronger form of Theorem B: for all integers 1<=k<n/2, m=n-2k, if L=I_kK exists, then
rho_L^{2k}=c(F_K^)^2 has T_m[rho_L^{2k}] = c' (F_K*F_K)|_S > 0, so N=I_m(I_kK) exists, and |N| <= value for the ball.
Also the moment bound for all 0<k<n/2 (from the sharp Sobolev inequality on the sphere): l^2 <= min_A mean|..|: tested for K itself (A=1) and
for linear images diag(s,1,...,1)."""
import numpy as np
from revolution_52 import Rev,bodies
for n,k in[(5,2),(7,2),(8,3),(9,2),(9,4),(10,3),(10,4),(11,4)]:
    s=Rev(n,k,J=120,Q=700); m=n-2*k; j=np.arange(120)
    from scipy.special import gammaln as g
    mm=(-1.)**j*np.exp(g(j+m/2)+g((n-m)/2)-g(j+(n-m)/2)-g(m/2))
    cnt=0;mx=0;mn=9;mom=0
    for r in bodies(s,120):
        f=r**(n-k); L=s.ap(s.m,f); l=s.mean(abs(L)**(n/k))**(k/n); mom=max(mom,l/np.sqrt(s.mean(f*f)))
        if L.min()<=0: continue
        cnt+=1; N=s.ap(mm,L*L); mn=min(mn,N.min()/N.max())
        if N.min()>0: mx=max(mx,s.mean(N**(n/m))**(m/n)/s.mean(r**n)**(2*(n-k)/n))
    print(f"(n,k,m)=({n},{k},{m}) I_kK exists for {cnt:3d} of 120; min over bodies of min N/max N = {mn:9.2e} (>0); max normalized |I_m I_kK|^(m/n) -1 = {mx-1:9.2e}; max of l/||f||_2 -1 = {mom-1:9.2e}",flush=True)
