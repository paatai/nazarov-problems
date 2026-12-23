"""Audit check of Lemma C (numerical evidence only): the construction J_1, n_1, J_2, n_2, ... of the report is carried out for finite pieces of
Bessel systems with overlapping spectra; checked are (i) ||sum c_j eta_j|| <= 2|c|, (ii) sum (2a'_j/W_t)^2 <= 2, and the identity behind (iii):
(G,psi_j) = W_t (F,psi~_j) + E_j with |E_j| <= a'_j ||F||/(2R)."""
import numpy as np
rng=np.random.default_rng(7)
def V(n,k): return np.minimum(1,np.maximum(0,2-np.abs(k)/n))
def run(J,L,theta,R,kind):
    k=np.arange(-L,L+1); P=np.zeros((J,2*L+1),complex)
    for j in range(J):
        c=min(1.35**(j+1),L*0.6)
        env=np.exp(-((np.abs(k)-c)/(0.5*c+1))**2)
        if kind==1: env+=0.15*np.exp(-np.abs(k)/3)*0.5**j      # small low-frequency part
        if kind==2: env=(np.abs(np.abs(k)-c)<=2)*1.0
        g=(rng.normal(size=2*L+1)+1j*rng.normal(size=2*L+1))*env
        P[j]=(g+np.conj(g[::-1]))/2                               # real functions
    P/=np.linalg.norm(P,2)*1.0000001                              # Bessel system: operator norm <= 1
    a=2.0**(-0.5*np.arange(1,J+1)); w=lambda t:(1+theta)**(-t); W=lambda t:(1+theta)**(1-t)/theta
    eps=lambda t:0.5*4.0**(1-t)*W(t)**2
    tail=lambda n:np.array([ (np.abs(P[j:]*V(n,k))**2).sum() for j in range(J+1)])
    Js=[0]; ns=[]; tails=[]
    while Js[-1]<J:
        t=len(Js); j=Js[-1]+1
        while j<J and not ((a[j:]**2).sum()<=eps(t+1) and (2*R/theta)**2*sum(x[j] for x in tails[:t-1])<=eps(t+1)): j+=1
        Js.append(j); n=1 if not ns else 2*ns[-1]
        while True:
            err=np.sqrt((np.abs(P[:j]*(1-V(n,k)))**2).sum(1))
            if (err<=theta*a[:j]/(2*R)).all(): break
            n+=1
        ns.append(n); tails.append(tail(n))
    m=len(ns); blk=np.zeros(J,int)
    for t in range(1,m+1): blk[Js[t-1]:Js[t]]=t
    eta=np.zeros_like(P); ap=a.copy()
    for j in range(J):
        t=blk[j]
        if t>=2: eta[j]=P[j]*V(ns[t-2],k)
        ap[j]=np.sqrt(a[j]**2+(2*R/theta)**2*sum((np.abs(P[j]*V(ns[s-1],k))**2).sum() for s in range(1,t-1)))
    i_=np.linalg.norm(eta,2); ii=sum((2*ap[j]/W(blk[j]))**2 for j in range(J))
    worst=0
    for _ in range(200):
        F=rng.normal(size=2*L+1)+1j*rng.normal(size=2*L+1)
        if _%4==0: F=np.conj(P[rng.integers(J)])[::1]
        F=F/np.linalg.norm(F)*R
        # G = sum_{s>=1} w_s T_{n_s} F ; for s > m the operators act as the identity on the finite system
        G=sum(w(s)*V(ns[s-1],k)*F for s in range(1,m+1)); pair=lambda A,B:(A*B[...,::-1]).sum(-1)
        rest=W(m+1)
        lhs=np.array([pair(G,P[j])+rest*pair(F,P[j]) for j in range(J)])
        E=lhs-np.array([W(blk[j])*pair(F,P[j]+theta*eta[j]) for j in range(J)])
        worst=max(worst,(np.abs(E)/(ap/2)).max())
    return m,ns,i_,ii,worst
if __name__=='__main__':
    for kind,J,L,theta,R in [(0,16,260,1/8,2),(1,16,260,1/8,2),(2,18,400,1/8,2),(0,18,400,1/16,4),(1,18,400,1/16,1)]:
        m,ns,i_,ii,worst=run(J,L,theta,R,kind)
        print(f'kind {kind}, J={J}, theta={theta:.4f}, R={R}: blocks {m}, n_t = {ns}; (i) {i_:.4f} <= 2; (ii) {ii:.4f} <= 2; (iii) max |E_j|/(a_j/2) = {worst:.4f} <= 1')
