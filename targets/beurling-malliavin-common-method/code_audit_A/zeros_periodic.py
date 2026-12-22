# Curated by Paata Ivanisvili
# Independent check (evidence only) of Theorem 4 with prescribed zeros and of the zero-counting mechanism, in a periodic model of period T.
# H acts by -i sgn(k).  U_p = -log|2 sin(pi(x-p)/T)| satisfies |D|U_p = pi(delta_p - 1/T).
# Lambda has clusters and multiple points (total number N_L).  Besides the unit masses pi*delta_lambda the phase carries a random positive measure of mass pi*A.
# Requirement (hu)' >= -eta with eta = pi (N_L+A)/T < pi sigma.  Output: energy of f outside the band [0,sigma]; order of vanishing at multiple zeros;
# sup of F + P_eps u.
import numpy as np
rng=np.random.default_rng(11); T=64.0
def run(n,sigma,mult,A_pos,A_mass):
    x=(np.arange(n)+0.5)*T/n; k=np.fft.fftfreq(n,1.0/n)
    H=lambda g:np.real(np.fft.ifft(-1j*np.sign(k)*np.fft.fft(g)))
    P=lambda g,e:np.real(np.fft.ifft(np.exp(-2*np.pi*abs(k)/T*e)*np.fft.fft(g)))
    pts=[(m*1.0,p) for p,m in mult]+list(zip(A_mass,A_pos))
    u=sum(-a*np.log(abs(2*np.sin(np.pi*(x-p)/T))) for a,p in pts)
    saw=lambda y:np.pi*(np.floor(y/T)-y/T)+np.pi/2
    nL=sum(m*(np.floor((x-p)/T)+1) for p,m in mult)
    phi1=np.pi*sigma*x+sum(a*saw(x-p) for a,p in pts)-np.pi*nL      # phase minus pi n_Lambda: must be nondecreasing
    assert np.diff(phi1).min()>-1e-9, np.diff(phi1).min()
    n2=np.floor(phi1/np.pi); s=phi1-np.pi*n2-np.pi/2; N=nL+n2
    F=-u-H(s); f=np.exp(F)*np.exp(1j*np.pi*sigma*x)*np.where(N%2==0,1,-1)
    c=np.fft.fft(f)/n; e=abs(c)**2; K=int(round(sigma*T)); out=e[(k<0)|(k>K)].sum()/e.sum()
    # order of vanishing: slope of log|f| = F against log|x-p| on the grid (the projected function is below the discretization noise there)
    orders=[]
    for p,m in mult:
        if m>=2:
            o=[]
            for t0 in (64*T/n,16*T/n,4*T/n):
                t=t0*np.array([.5,1,2]); i=np.searchsorted(x,p+t); j=np.searchsorted(x,p-t)-1
                o.append(round(float((np.polyfit(np.log(x[i]-p),F[i],1)[0]+np.polyfit(np.log(p-x[j]),F[j],1)[0])/2),3))
            orders.append((m,o))
    return out,orders,[round(float((F+P(u,ep)).max()),2) for ep in (1.0,.1,.03)]
mult=[(5.0,1),(5.02,1),(5.021,1),(17.3,3),(30.0,2),(30.2,2),(44.4,5)]; NL=sum(m for _,m in mult)
for n in (2**17,2**20,2**22):
    r2=np.random.default_rng(3); pos=r2.uniform(0,T,30); mass=r2.exponential(1.0,30); mass*=(0.9*64-NL)/mass.sum()
    print("grid",n,"N_L",NL,"energy outside band %.1e, (multiplicity, orders fitted at 64,16,4 grid steps from the zero, mean of both sides) %s, max(F+P_eps u) %s"%run(n,1.0,mult,pos,mass))
