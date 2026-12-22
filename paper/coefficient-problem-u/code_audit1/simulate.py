# Independent simulation of the construction of Sections 3 and 4 on finite probability spaces (real scalars).
# L(G)=max over signs, so the maximum of Phi_k is found exactly by enumerating the signs. Evidence only.
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def system(J,M,peak):
    w=np.exp(-peak*np.arange(M)); w/=w.sum()                     # weights of the points
    A=rng.normal(size=(J,M))*np.exp(rng.uniform(0,peak)*np.arange(M)/2*rng.uniform(0,1.0,size=(J,1)))
    B=A*np.sqrt(w)                                               # rows in l2
    s=np.linalg.norm(B,2); B/=s                                  # Bessel bound 1
    return w,B/np.sqrt(w)
def run(scheme,J=8,M=60,peak=0.3,K=9):
    w,psi=system(J,M,peak); beta=(np.abs(psi)*w).sum(1).min()
    a=np.exp(rng.uniform(-12,0,size=J)); a/=np.sqrt((a**2).sum())
    if scheme=='S3':
        lam=lambda k:64/beta*2.0**-k; kap=lambda k:2.0**-(k+1); eps=lambda k:2.0**(-5*k-2); r=lambda k:4.0**-k; low=1/20
    else:
        tau=0.5; z=lambda s:sum(k**-s for k in range(1,4000))+4000**(1-s)/(s-1); c1=1/(2*z(1+tau)); c2=z(1+2*tau)**-.5
        r=lambda k:2.0**-k; lam=lambda k:160*r(k)/(beta*c2*(k+1)**(-.5-tau)); kap=lambda k:c1*k**(-1-tau); eps=lambda k:beta**2*kap(k)*r(k)/160; low=1/20
    ip=lambda f:(psi*w)@f; nrm=lambda f:np.sqrt((w*f*f).sum())
    signs=np.array(list(itertools.product((-1,1),repeat=J)))
    Hs=[np.zeros(M)]; S=np.zeros(M); active=0; worst=9; viol=0; ratio=0
    for k in range(K):
        lo=np.max([Hs[i]-lam(i) for i in range(k+1)],0); hi=np.min([Hs[i]+lam(i) for i in range(k+1)],0)
        q=1+2*sum(kap(i) for i in range(1,k+1)); c=2*sum((kap(i)*Hs[i-0] if False else kap(i)*Hs[i]) for i in range(1,k+1)) if k else 0
        # Hs[i] is H_{i-1}
        b=(signs*a)@psi; H=np.clip((b+c)/q,lo,hi)
        val=(signs*a)@ip(S)+(b*w*H).sum(1)-.5*(w*H*H).sum(1)-sum(kap(i)*(w*(H-Hs[i])**2).sum(1) for i in range(1,k+1))
        m=int(np.argmax(val)); Hk=H[m]; active+=int(((Hk<=lo+1e-12)|(Hk>=hi-1e-12)).any())
        h=Hk-Hs[-1]; ratio=max(ratio,nrm(h)/r(k)); x=ip(S+Hk)
        worst=min(worst,(np.abs(x)/(beta**2*a)).min())
        if nrm(h)>r(k)*(1+1e-9) or (np.abs(x)<low*beta**2*a*(1-1e-9)).any(): viol+=1
        # adversarial error: push the relatively smallest coefficient towards 0, or a random direction
        j=int(np.argmin(np.abs(x)/a)) if rng.random()<.6 else int(rng.integers(J))
        d=-np.sign(x[j])*psi[j] if rng.random()<.8 else rng.normal(size=M); E=d/nrm(d)*eps(k+1)
        S=S+E; Hs.append(Hk)
    return beta,active,worst,ratio,viol
for sch in ('S3','S4'):
    tot=dict(viol=0,act=0,worst=9,ratio=0,bmin=9,bmax=0); n=250
    for t in range(n):
        b,ac,wo,ra,vi=run(sch,peak=rng.choice([0.02,0.1,0.3,0.6]))
        tot['viol']+=vi; tot['act']+=ac>0; tot['worst']=min(tot['worst'],wo); tot['ratio']=max(tot['ratio'],ra); tot['bmin']=min(tot['bmin'],b); tot['bmax']=max(tot['bmax'],b)
    print(sch,'systems',n,'violations',tot['viol'],'systems with an active constraint',tot['act'],'min |x_j|/(beta^2 a_j) = %.4f'%tot['worst'],'max ||h_k||/r_k = %.4f'%tot['ratio'],'beta in [%.4f,%.3f]'%(tot['bmin'],tot['bmax']))
