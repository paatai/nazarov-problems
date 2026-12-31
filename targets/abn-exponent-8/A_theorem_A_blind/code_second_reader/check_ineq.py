# Curated by Paata Ivanisvili
# Sanity check (floating point, not a proof) of the inequalities (2) and (3) of the report on (I1):
# extremal functions for small pairs (S,Sigma), vector function G over the cuts, circles of radius r off Sigma.
import numpy as np
rng = np.random.default_rng(1)
def gl(a,b,n):
    x,w = np.polynomial.legendre.leggauss(n); return (a+b)/2+(b-a)/2*x,(b-a)/2*w
def run(blocks,Sig,nn=36,X=400.0,dx=0.004,trials=400,m=0.0):
    h=min(blocks[i+1][0]-blocks[i][1] for i in range(len(blocks)-1))
    t=[];wt=[];lab=[]
    for q,(a,b) in enumerate(blocks):
        x,w=gl(a,b,nn); t.append(x); wt.append(w); lab+= [q]*nn
    t=np.concatenate(t); wt=np.concatenate(wt); lab=np.array(lab)
    D=t[:,None]-t[None,:]
    K=np.zeros_like(D,dtype=complex)
    for a,b in Sig:
        K+= np.exp(1j*np.pi*(a+b)*D)*(b-a)*np.sinc((b-a)*D)
    s=np.sqrt(wt); A=s[:,None]*K*s[None,:]
    lam,V=np.linalg.eigh((A+A.conj().T)/2)
    f=V[:,-1]/s; delta=1-lam[-1]; f=f/np.sqrt(delta)
    cuts=[(blocks[i][1]+blocks[i+1][0])/2 for i in range(len(blocks)-1)]
    fw=f*wt
    def fhat(z,mask):   # integral over the blocks in mask
        z=np.atleast_1d(z); return np.exp(-2j*np.pi*np.outer(z,t[mask])) @ fw[mask]
    def G(z):           # Im z>0 : e^{2 pi i c z} L_c, Im z<0 : -e^{2 pi i c z} R_c
        z=np.atleast_1d(z).astype(complex); out=np.zeros((len(cuts),len(z)),complex)
        up=z.imag>=0
        for j,c in enumerate(cuts):
            L=t<c
            if up.any(): out[j,up]=np.exp(2j*np.pi*np.outer(z[up],c-t[L])) @ fw[L]
            if (~up).any(): out[j,~up]=-np.exp(2j*np.pi*np.outer(z[~up],c-t[~L])) @ fw[~L]
        return out
    xs=np.arange(-X,X,dx); 
    def bdry(x):
        Lp=np.zeros(len(x)); Lm=np.zeros(len(x))
        for c in cuts:
            L=t<c; Lp+=abs(fhat(x,L))**2; Lm+=abs(fhat(x,~L))**2
        return Lp,Lm
    vals=[bdry(ch) for ch in np.array_split(xs,60)]
    Lp=np.concatenate([v[0] for v in vals]); Lm=np.concatenate([v[1] for v in vals])
    w=np.maximum(m,0.5*np.log(np.maximum(np.maximum(Lp,Lm),1e-300)))
    nq=len(blocks); us=np.zeros((nq,len(xs)))
    for q in range(nq):
        us[q]=np.concatenate([abs(fhat(ch,lab==q))**2 for ch in np.array_split(xs,60)])
    M=np.maximum(m,0.5*np.log(us.sum(0))); Vmax=max(b-a for a,b in blocks)
    # Cauchy integral over Sigma
    qx=[];qw=[]
    for a,b in Sig:
        x,ww=gl(a,b,200); qx.append(x); qw.append(ww)
    qx=np.concatenate(qx); qw=np.concatenate(qw); fq=fhat(qx,np.ones(len(t),bool))
    def Aint(z):
        z=np.atleast_1d(z); return np.array([ (np.exp(2j*np.pi*c*qx)*fq*qw)[None,:] @ (1/(qx[:,None]-z[None,:])) for c in cuts])[:,0,:]/(2j*np.pi)
    def P(eta,x,g,g0):
        k=eta/np.pi/((xs-x)**2+eta**2)*dx; return (k @ (g-g0))+g0
    worst2=-9;worst3=-9;cnt=0;tight=9
    ph=(np.arange(48)+0.5)/48*2*np.pi
    for _ in range(trials):
        x=rng.uniform(-6,10); d=min(max(a-x,x-b,0) for a,b in Sig)
        r3=rng.uniform(0.05,1.0)
        ix=int(round((x+X)/dx)); x=xs[ix]
        z=x+r3*np.exp(1j*ph); mM=np.mean([P(max(abs(zz.imag),dx*2),zz.real,M,m) for zz in z])
        worst3=max(worst3,M[ix]-mM-2*Vmax*r3)
        d=min(max(a-x,x-b,0) for a,b in Sig)
        if d<0.12: continue
        r=rng.uniform(0.1,0.95)*d; z=x+r*np.exp(1j*ph)
        Bz=np.sqrt((abs(G(z)-Aint(z))**2).sum(0)); 
        Ax=Aint(np.array([x+0j]))[:,0]
        gp=G(np.array([x+0j]))[:,0]
        gm=np.array([-np.exp(2j*np.pi*c*x)*fhat(np.array([x]),t>c)[0] for c in cuts])
        Er=np.exp(-m)*(np.linalg.norm(gp-Ax)+np.linalg.norm(gm-Ax)+Bz.mean())
        rhs=np.mean([max(P(max(abs(zz.imag),dx*2),zz.real,w,m)-np.pi*h*abs(zz.imag),m) for zz in z])+Er
        worst2=max(worst2,w[ix]-rhs); tight=min(tight,rhs-w[ix]); cnt+=1
    print("blocks",len(blocks),"Sigma",Sig,"E=%.2f"%(-np.log(delta)),"tests(2):",cnt,"max(w-rhs)=%.4f"%worst2,"| (3) max(M-rhs)=%.4f"%worst3, "max w=%.2f"%w.max(), flush=True)
run([(0,1),(1.5,2),(2.6,3)],[(0,1.5),(3,4)])
run([(0,2),(2.3,2.6),(3.0,3.2),(3.6,3.9)],[(0,1.2),(4,5)])
run([(0,0.4),(0.9,1.3),(2.0,2.2),(5,6)],[(0,2.5)])
print("larger E, floor m = 3 (so the B-terms are small)")
run([(0,3),(3.4,3.8),(4.3,4.7),(5.3,5.6)],[(0,2.2),(3.4,4.2)],nn=48,m=3.0,trials=300)
run([(0,1),(1.3,2.3),(4,5),(5.3,5.5)],[(0,2),(2.8,4.5)],nn=48,m=3.0,trials=300)
