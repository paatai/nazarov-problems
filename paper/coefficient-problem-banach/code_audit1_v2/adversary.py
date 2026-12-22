# Curated by Paata Ivanisvili
# Paper audit 1 of version 2 (evidence only): the two iterations of the paper run literally against an adversary. Own program, written from the text.
# The space X enters only through the vectors p=(x_j(f)): the adversary chooses p with |p|<=1 and (A) sum b_j|p_j|>=c0 (Section 2), or (B) sum(|p_j|-b_j)^2<=eta^2 (Section 6), then all arguments of p_j.
import numpy as np
rng=np.random.default_rng(141)
def phases(n,cplx): return np.exp(2j*np.pi*rng.random(n)) if cplx else rng.choice([-1.,1.],n).astype(complex)
def advA(b,c0,u,al,R):                                             # exactly c0 along b, the rest of the l2-budget where it hurts: indices just above the level
    n=len(b); B=b>0; q=np.zeros(n); mode=rng.integers(3)
    keep=B.copy()
    if mode==1:                                                    # put the inner product on few indices of B
        idx=np.where(B)[0]; rng.shuffle(idx); keep[:]=False; s=0
        for i in idx:
            keep[i]=True; s+=b[i]**2
            if s>=c0**2*1.0001: break
    s=(b[keep]**2).sum(); q[keep]=b[keep]*c0/s; r=np.sqrt(max(0,1-(q**2).sum()))
    w=np.where(~B)[0]
    if len(w) and r>0 and mode!=2:
        g=np.where((np.abs(u[w])<R*al[w]),al[w],0)+1e-9*rng.random(len(w)); q[w]+=r*g/np.linalg.norm(g)
    return q
def advB(b,eta,u,a,t,t1,step):                                     # spend eta^2: push indices of B below 2/3 b_j, or move indices outside B from just above t a_j to below t' a_j
    n=len(b); B=np.where(b>0)[0]; q=b.copy(); e=eta**2*.999
    if rng.random()<.5:
        for i in B[np.argsort(b[B])]:
            if (b[i]*.34)**2<=e: q[i]=.66*b[i]; e-=(b[i]*.34)**2
            else: break
    W=np.where((b==0)&(a>0))[0]; need=(np.abs(u[W])-t1*a[W])/step
    for i in np.argsort(need/np.maximum(a[W],1e-300)):
        d=max(need[i],0)+1e-12
        if d*d<=e: q[W[i]]=d; e-=d*d
        else: break
    return q/max(1,np.linalg.norm(q))
def runA(c,theta,cplx,n,stages):
    c0=.995*c; R=4/c0**2; mu=R*(R*c0**2-2); C1=R*R*c0/mu; a=np.exp(-rng.random(n)*30); a*=np.exp(-.5)/np.linalg.norm(a)*(1-1e-9)
    z=phases(n,cplx)*rng.random(n)*3*a if rng.random()<.4 else np.zeros(n,complex); U=z.copy(); rho=np.exp(-1.); worst=-np.inf
    for k in range(stages):
        assert (a[np.abs(U)<R**-k*a]**2).sum()<=rho*(1+1e-9); al=a*R**(-k-1); target=R**(-2*k-2)*rho**theta; cost=0
        D=lambda V: (np.maximum(R*al-np.abs(V),0)**2).sum()
        while (al[np.abs(U)<al]**2).sum()>target:
            B=np.abs(U)<al; w=(al[B]**2).sum(); b=np.where(B,al,0)/np.sqrt(w); p=advA(b,c0,U,al,R)*phases(n,cplx); assert (np.abs(p)**2).sum()<=1+1e-9 and (b*np.abs(p)).sum()>=c0-1e-9
            h=R*c0*np.sqrt(w)*p; d0=D(U); dp,dm=D(U+h),D(U-h); assert (dp+dm)/2<=d0-mu*w+1e-12*max(1,d0); worst=max(worst,((dp+dm)/2-d0)/(mu*w)); U=U+h if dp<=dm else U-h; cost+=R*c0*np.sqrt(w)
        assert cost<=C1*R**-k*rho**(1-theta/2)*(1+1e-9); rho=rho**theta
    return worst
def runB(eta,cplx,n,stages,start0=True):
    a=np.exp(-rng.random(n)*60); a*=np.exp(-.5)/np.linalg.norm(a)*(1-1e-9); z=phases(n,cplx)*rng.random(n)*3*a if rng.random()<.7 else np.zeros(n,complex); U=z.copy(); t=1.; rho=np.exp(-1.); worst=-9.; tot=0.
    for k in range(stages):
        t1=(1-6*eta)*t; M=lambda s,V: (a[np.abs(V)<s*a]**2).sum(); assert M(t,U)<=rho*(1+1e-9); cost=0
        Phi=lambda V: (a**2*np.minimum(1,(np.maximum(t-np.abs(V)/a,0)/(6*eta*t))**2)).sum()
        while M(t1,U)>rho**1.5:
            B=np.abs(U)<t1*a; w=(a[B]**2).sum(); b=np.where(B,a,0)/np.sqrt(w); st=3*t*np.sqrt(w); q=advB(b,eta,U,a,t,t1,st); assert ((q-b)**2).sum()<=eta**2+1e-9
            h=st*q*phases(n,cplx); d0=Phi(U); dp,dm=Phi(U+h),Phi(U-h); assert (dp+dm)/2<=d0-w/2+1e-12; worst=max(worst,((dp+dm)/2-d0)/w); U=U+h if dp<=dm else U-h; cost+=st
        assert cost<=6*t*rho**.25*(1+1e-9); tot+=cost; t=t1; rho=rho**1.5
    ok=a>np.sqrt(rho)*1.0001; L=np.log(np.e/a); assert tot<=54 and (np.abs(U[ok])>=a[ok]*L[ok]**(-16*eta)/3-1e-15).all()
    return worst,(np.abs(U[ok])/(a[ok]*L[ok]**(-16*eta))).min(),tot
def static(eta,cplx,n=400):                                        # Lemma 6.1 at its worst: indices outside B in the middle of the transition zone, the whole budget there
    a=rng.random(n)+.1; B=np.zeros(n,bool); B[:40]=True; w=(a[B]**2).sum(); t=1.; t1=1-6*eta; ph=phases(n,cplx); U=np.where(B,rng.random(n)*t1*a*.999,(t+t1)/2*a)*ph
    q=np.where(B,a/np.sqrt(w),0.); o=np.where(~B)[0]; q[o]=a[o]/np.linalg.norm(a[o])*eta*.9999; q*=1/max(1,np.linalg.norm(q)); h=3*t*np.sqrt(w)*q*np.where(B,phases(n,cplx),ph)
    Phi=lambda V: (a**2*np.minimum(1,(np.maximum(t-np.abs(V)/a,0)/(6*eta*t))**2)).sum(); return ((Phi(U+h)+Phi(U-h))/2-Phi(U))/w
def static2(c0,cplx,n=2000):                                        # Lemma 2.2 at its worst: |u_j| just below alpha_j on B, exactly c0 along b, the rest of the budget on indices in the middle of the range
    R=4/c0**2; mu=2*R; al=rng.random(n)+.1; B=np.zeros(n,bool); B[:30]=True; w=(al[B]**2).sum(); ph=phases(n,cplx); U=np.where(B,al*.9999,al*R/2)*ph
    q=np.where(B,c0*al/np.sqrt(w),0.); o=np.where(~B)[0]; q[o]=al[o]/np.linalg.norm(al[o])*np.sqrt(1-c0**2); h=R*c0*np.sqrt(w)*q*ph
    D=lambda V: (np.maximum(R*al-np.abs(V),0)**2).sum(); return ((D(U+h)+D(U-h))/2-D(U))/(mu*w)
if __name__=="__main__":
    print("Lemma 2.2, worst static configuration: (mean of D - D)/(mu w) = %.4f (claim: at most -1)"%max(static2(c,x) for c in (.2,.4,.6) for x in (False,True) for _ in range(30)))
    print("Lemma 6.1, worst static configuration: (mean of Phi - Phi)/w = %.4f (proof: at most -1/2; the error budget is shared, so -3/4 is what one expects)"%max(static(e,c) for e in (1/144,1/1000) for c in (False,True) for _ in range(50)))
    for c in (1.,.7,.3):
        for cplx in (False,True): print("Section 2, c=%.1f, %s: largest (mean of D - D)/(mu w) = %.4f (claim: at most -1); all inequalities of 2.2-2.4 hold in 12 runs"%(c,"complex" if cplx else "real",max(runA(c,1.6,cplx,3000,6) for _ in range(12))))
    for eta in (1/144,1/500,1/3000):
        for cplx in (False,True):
            r=[runB(eta,cplx,3000,14) for _ in range(12)]; print("Section 6, eta=1/%d, %s: largest (mean of Phi - Phi)/w = %.4f (claim: at most -1/2); smallest |u_j|/(a_j ln(e/a_j)^(-16 eta)) = %.3f (claim: at least 1/3); largest cost %.2f (claim: at most 54)"%(round(1/eta),"complex" if cplx else "real",max(x[0] for x in r),min(x[1] for x in r),max(x[2] for x in r)))
