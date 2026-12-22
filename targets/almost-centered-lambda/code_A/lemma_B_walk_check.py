# Curated by Paata Ivanisvili
# Evidence only (N029, constructor_A6.md, Lemma B). Radial model: one point y=z=0 (Y={0}), n=3, d=1, G=B(0,20). The walk jumps to a uniform point of B(x,rho(x)),
# rho=0.1*max(|x|,s). All densities are radial, so the kernel is a matrix in r=|x| (logarithmic grid). m_t = m_0 + t*c*(s/d)*(omega-u). We print:
# min of W_t*rho^2*d and max of W_t*rho^2*d for t=0,1 (the bounds (3.3), (3.4)), the exit mass, and (d/s)*int W_1 (A_rho f - f) for f=min(1,s/|x|) (should be c*Delta_s>0 minus boundary terms).
import numpy as np
def run(s,c,Lam=6.0,N=520):
    e=np.concatenate([np.linspace(0,s,25)[:-1],np.geomspace(s,22.2,N)]); r=(e[1:]+e[:-1])/2; vol=4*np.pi/3*(e[1:]**3-e[:-1]**3); M=len(r)
    def ballcap(x,rho,R):              # volume of B(0,R) inside B(x,rho), |x|=x
        R=np.asarray(R,float); out=np.zeros_like(R)
        full=R>=x+rho; out[full]=4*np.pi/3*rho**3
        ins=(~full)&(R<=rho-x); out[ins]=4*np.pi/3*R[ins]**3
        mid=(~full)&(~ins)&(R>abs(x-rho)); q=R[mid]
        out[mid]=np.pi*(rho+q-x)**2*(x*x+2*x*(rho+q)-3*(rho-q)**2)/(12*x)
        return out
    P=np.zeros((M,M))
    for i in range(M):
        rho=.1*max(r[i],s); v=ballcap(r[i],rho,e); P[i]=np.diff(v)/(4*np.pi/3*rho**3)
    G=r<20
    def unif(R): v=np.minimum(e,R)**3/R**3; return np.diff(v)     # masses of the uniform measure on B(0,R)
    def conv(m,R):
        out=np.zeros(M)
        for i in np.nonzero(m)[0]: out+=m[i]*np.diff(ballcap(r[i],R,e))/(4*np.pi/3*R**3)
        return out
    u=unif(s); om=conv(conv(u,Lam*s),Lam*s); m0=unif(2.0)
    A=np.eye(G.sum())-P[np.ix_(G,G)].T
    for t in (0.,1.):
        m=m0+t*c*s*(om-u); W=np.linalg.solve(A,m[G]); dens=W/vol[G]; q=dens*np.maximum(r[G],s)**2
        near=r[G]<1.5; core=r[G]<s; ex=(W@P[G])[~G].sum()
        print(f"s={s} c={c} t={t:.0f}: min W>=0? {dens.min()>=0}; d*W*max(delta,s)^2: core [{q[core].min():.2f},{q[core].max():.2f}], |x|<1.5 [{q[near].min():.2f},{q[near].max():.2f}], max on G {q.max():.2f}; exit mass {ex:.4f}")
for s in (1/60,1/300,1/2000):
    for c in (0.05,0.5): run(s,c)
